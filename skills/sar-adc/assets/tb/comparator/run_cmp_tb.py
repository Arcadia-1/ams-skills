#!/usr/bin/env python3
"""Dynamic comparator testbench runner and PSF ASCII analyzer.

Analyze one finished run (made with common/run_deck.py):
  python run_cmp_tb.py --analyze pss_pnoise <raw_dir> [--set vidin=1m tclk=1n]
  tests: pss_pnoise, delay, trannoise, offset, kickback

Or stage, run and analyze many circuits, corners and sweeps from a JSON file:
  python run_cmp_tb.py --config runs.json --work-dir WORK/cmp

``--set`` and the JSON parameters must repeat every deck parameter that differs
from the deck default (vdd, vidin, tclk, v_observe, vrange, n_warmup, n_cycles).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from statistics import NormalDist
from typing import Any

import numpy as np

TB_DIR = Path(__file__).resolve().parent
TESTS = {
    "pss_pnoise": "tb_cmp_pss_pnoise.scs",
    "delay": "tb_cmp_delay.scs",
    "trannoise": "tb_cmp_trannoise.scs",
    "offset": "tb_cmp_offset.scs",
    "kickback": "tb_cmp_kickback.scs",
}
_TRAPZ = getattr(np, "trapezoid", None) or getattr(np, "trapz", None)


def _trapz(y: np.ndarray, x: np.ndarray) -> float:
    return float(_TRAPZ(y, x))


def parse_psf_ascii(path: Path) -> dict[str, np.ndarray]:
    """Parse a Spectre PSF ASCII file into {signal: np.ndarray}."""
    try:
        from virtuoso_bridge.spectre.parsers import parse_spectre_psf_ascii

        res = parse_spectre_psf_ascii(path)
        if not res.data:
            raise RuntimeError(f"Empty or unreadable PSF file: {path}")
        return {k: np.asarray(v, dtype=float) for k, v in res.data.items()}
    except ImportError:
        common_dir = next(
            (p / "common" for p in TB_DIR.parents if (p / "common" / "psf_utils.py").exists()),
            TB_DIR.parent / "common",
        )
        if str(common_dir) not in sys.path:
            sys.path.insert(0, str(common_dir))
        from psf_utils import parse_psf_ascii as _fallback_parse

        return _fallback_parse(path)


def crossings(
    t: np.ndarray, y: np.ndarray, level: float, direction: str = "rising"
) -> list[float]:
    """Linearly interpolated threshold crossing times."""
    out: list[float] = []
    for i in range(len(y) - 1):
        a, b = float(y[i]), float(y[i + 1])
        if direction == "rising" and a < level <= b and b != a:
            out.append(float(t[i] + (level - a) / (b - a) * (t[i + 1] - t[i])))
        elif direction == "falling" and a > level >= b and b != a:
            out.append(float(t[i] + (a - level) / (a - b) * (t[i + 1] - t[i])))
    return out


def clip_xy(t: np.ndarray, y: np.ndarray, t0: float, t1: float) -> tuple[np.ndarray, np.ndarray]:
    """Clip (t, y) to [t0, t1] with linearly interpolated endpoints."""
    if t1 <= t0:
        raise ValueError(f"Invalid clip window [{t0}, {t1}]")
    mask = (t > t0) & (t < t1)
    y0 = float(np.interp(t0, t, y))
    y1 = float(np.interp(t1, t, y))
    tc = np.concatenate(([t0], t[mask], [t1]))
    yc = np.concatenate(([y0], y[mask], [y1]))
    return tc, yc


def patch_deck(
    text: str,
    params: dict[str, str],
    *,
    latch_p: str = "I0.LP",
    latch_n: str = "I0.LM",
) -> str:
    """Update parameter assignments and latch node names in a staged TB copy."""
    for key, val in params.items():
        pattern = rf"(?<![A-Za-z0-9_]){re.escape(key)}=[^\s\\]+"
        text, n = re.subn(pattern, f"{key}={val}", text)
        if n == 0:
            raise ValueError(f"Parameter '{key}' not found in deck")
    if latch_p != "I0.LP":
        text = text.replace("I0.LP", latch_p)
    if latch_n != "I0.LM":
        text = text.replace("I0.LM", latch_n)
    return text


def run_spectre(
    spectre_cmd: str,
    deck_path: Path,
    *,
    extra_args: list[str] | None = None,
    timeout: int = 1800,
) -> Path:
    """Execute Spectre in deck_path.parent with PSF ASCII output."""
    run_dir = deck_path.parent
    raw_dir = run_dir / "psf"
    log_path = run_dir / "spectre.out"
    cmd = [
        *shlex.split(spectre_cmd),
        "-format",
        "psfascii",
        "-raw",
        str(raw_dir),
        "+log",
        str(log_path),
        *(extra_args or []),
        deck_path.name,
    ]
    proc = subprocess.run(
        cmd,
        cwd=run_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=timeout,
    )
    if proc.returncode != 0:
        if log_path.exists():
            tail = log_path.read_text(errors="replace")[-1500:]
        else:
            tail = (proc.stderr + "\n" + proc.stdout)[-1500:]
        raise RuntimeError(f"Spectre exited {proc.returncode} in {run_dir}:\n{tail}")
    if log_path.exists():
        log_txt = log_path.read_text(errors="replace")
        if re.search(r"^\s*FATAL\b", log_txt, re.M) or "completes with 0 errors" not in log_txt:
            err_lines = [ln for ln in log_txt.splitlines() if "ERROR" in ln or "FATAL" in ln][:10]
            raise RuntimeError(f"Spectre errors in {run_dir}:\n" + "\n".join(err_lines))
    return raw_dir


def find_single(raw_dir: Path, patterns: list[str]) -> Path:
    for pat in patterns:
        matches = sorted(raw_dir.glob(pat))
        if matches:
            return matches[0]
    raise FileNotFoundError(
        f"None of {patterns} found in {raw_dir}; available: {[p.name for p in sorted(raw_dir.iterdir())]}"
    )


def analyze_pss_pnoise(
    raw_dir: Path,
    *,
    vdd: float,
    vidin: float,
    tclk: float,
    v_observe: float,
    latch_p: str,
    latch_n: str,
) -> dict[str, Any]:
    """Extract noise, power, energy, t_cmp, t_rst, regeneration_tau, FoM1, FoM2."""
    pss_file = find_single(raw_dir, ["pss.td.pss", "*.td.pss"])
    pn_file = find_single(
        raw_dir,
        ["pnoise*pm0*sample*.pnoise", "pnoise_sample_pm0*.pnoise", "*pm0*.pnoise", "*.pnoise"],
    )
    pss = parse_psf_ascii(pss_file)
    pn = parse_psf_ascii(pn_file)

    t = pss["time"]
    ck = pss["CMPCK"]
    dp = pss["DCMPP"]
    dn = pss["DCMPN"]
    lp = pss[latch_p]
    lm = pss[latch_n]
    isup = pss["VSUP:p"]

    # Power & energy over one PSS period
    period = float(t[-1] - t[0])
    avg_i = _trapz(isup, t) / period
    power_w = abs(avg_i) * vdd
    energy_j = power_w * tclk

    # Decision delay: CMPCK rising VDD/2 -> (DCMPP - DCMPN) rising VDD/2
    diff_out = dp - dn
    t_ck_r = crossings(t, ck, vdd / 2.0, "rising")
    t_out_r = crossings(t, diff_out, vdd / 2.0, "rising")
    t_cmp = (t_out_r[0] - t_ck_r[0]) if (t_ck_r and t_out_r) else math.nan

    # Reset delay (handle periodic wrap if CMPCK falls near period boundary)
    t_ck_f = crossings(t, ck, vdd / 2.0, "falling")
    t_out_f = crossings(t, diff_out, vdd / 2.0, "falling")
    t_rst = math.nan
    if t_ck_f and t_out_f:
        dt = t_out_f[0] - t_ck_f[0]
        if dt < 0:
            dt += period
        t_rst = dt

    # Regeneration time constant tau: 0.1 V -> 0.2718 V (e^1 ratio) on LP - LM
    diff_latch = lp - lm
    t_01 = crossings(t, diff_latch, 0.1, "rising")
    t_027 = crossings(t, diff_latch, 0.2718, "rising")
    tau = (t_027[0] - t_01[0]) if (t_01 and t_027) else math.nan

    # Input-referred RMS noise: integrate the squared spectrum up to fclk/2
    freq = pn["freq"]
    out_psd_sqrt = pn["out"]  # V / sqrt(Hz)
    noise_bw = 0.5 / tclk
    fc, sc = clip_xy(freq, out_psd_sqrt, 0.0, min(noise_bw, float(freq[-1])))
    out_power = _trapz(sc**2, fc)
    out_rms = math.sqrt(out_power)
    eff_gain = v_observe / vidin
    noise_v = out_rms / eff_gain

    fom1 = (noise_v**2) * energy_j * 1e21         # mV^2 * fJ
    fom2 = (noise_v**2) * energy_j * t_cmp * 1e30 # mV^2 * fJ * ns

    return {
        "noise_mV": noise_v * 1e3,
        "energy_fJ": energy_j * 1e15,
        "power_uW": power_w * 1e6,
        "t_cmp_ps": t_cmp * 1e12,
        "t_rst_ps": t_rst * 1e12,
        "tau_ps": tau * 1e12,
        "FoM1": fom1,
        "FoM2": fom2,
        "pnoise_file": pn_file.name,
    }


def analyze_delay(raw_dir: Path, *, vdd: float, tclk: float) -> dict[str, Any]:
    """Extract delay (both Maestro product-cross and diff-cross) and E_cmp."""
    tran_file = find_single(raw_dir, ["tran.tran.tran", "tran.tran", "*.tran"])
    tr = parse_psf_ascii(tran_file)
    t = tr["time"]
    ck = tr["CMPCK"]
    dp = tr["DCMPP"]
    dn = tr["DCMPN"]
    isup = tr["VSUP:p"]

    ck_r = crossings(t, ck, vdd / 2.0, "rising")
    prod_f = crossings(t, dp * dn, (vdd * vdd) / 2.0, "falling")
    diff_r = crossings(t, dp - dn, vdd / 2.0, "rising")

    # 3rd cycle matches Maestro's cross(..., 3, ...)
    delay_prod = (prod_f[2] - ck_r[2]) if (len(prod_f) >= 3 and len(ck_r) >= 3) else math.nan
    delay_diff = (diff_r[2] - ck_r[2]) if (len(diff_r) >= 3 and len(ck_r) >= 3) else math.nan

    tc, ic = clip_xy(t, isup, tclk, 5.0 * tclk)
    e_cmp_j = (-_trapz(ic, tc) * vdd) / 4.0
    p_w = e_cmp_j / tclk

    return {
        "delay_ps": delay_prod * 1e12,
        "delay_diff_ps": delay_diff * 1e12,
        "E_cmp_fJ": e_cmp_j * 1e15,
        "P_at_fclk_uW": p_w * 1e6,
    }


def analyze_trannoise(
    raw_dir: Path, *, vdd: float, vidin: float, tclk: float, n_warmup: int = 2, n_cycles: int = 300
) -> dict[str, Any]:
    """Fit sigma and offset from decision counts at +vidin and -vidin.

    P(+) = Phi((vid - offset) / sigma) at two inputs gives both unknowns, so a
    comparator offset no longer corrupts sigma. Decisions are read just before
    CMPCK falls, so outputs that reset high and outputs that reset low both work.
    """
    nd = NormalDist()
    z: list[float] = []
    var_z: list[float] = []
    out: dict[str, Any] = {}
    for label in ("pos", "neg"):
        tr = parse_psf_ascii(find_single(raw_dir, [f"tran_{label}.tran.tran", f"tran_{label}.tran", f"*tran_{label}*.tran*"]))
        # CMPCK rises at (k + 0.5) * tclk and falls at (k + 1) * tclk
        t_read = (n_warmup + np.arange(n_cycles) + 0.98) * tclk
        diff = np.interp(t_read, tr["time"], tr["DCMPP"] - tr["DCMPN"])
        n_pos = int(np.sum(diff > 0.5 * vdd))
        n_neg = int(np.sum(diff < -0.5 * vdd))
        out[f"n_high_{label}"] = n_pos
        out[f"n_low_{label}"] = n_neg
        out[f"n_undecided_{label}"] = n_cycles - n_pos - n_neg
        n = n_pos + n_neg
        if 0 < n_pos < n:
            p = n_pos / n
            z.append(nd.inv_cdf(p))
            var_z.append(p * (1.0 - p) / n / nd.pdf(z[-1]) ** 2)
    out.update(sigma_mV=math.nan, sigma_rel_err_1s=math.nan, offset_mV=math.nan)
    if len(z) == 2 and z[0] > z[1]:
        sigma = 2.0 * vidin / (z[0] - z[1])
        out["sigma_mV"] = sigma * 1e3
        out["sigma_rel_err_1s"] = math.sqrt(sum(var_z)) / (z[0] - z[1])
        out["offset_mV"] = -0.5 * sigma * (z[0] + z[1]) * 1e3
    else:
        out["note"] = "all decisions equal at one input: the offset exceeds vidin, or vidin is far above sigma"
    return out


def analyze_offset(raw_dir: Path, *, vrange: float) -> dict[str, Any]:
    """Read the bisected input-referred offset from VMON; flag a search that hit its range limit."""
    tran_file = find_single(raw_dir, ["tran.tran.tran", "tran.tran", "*.tran"])
    vmon = parse_psf_ascii(tran_file)["VMON"]
    vos = float(vmon[-1])
    return {"offset_mV": vos * 1e3, "in_range": bool(abs(vos) < 0.99 * vrange)}


def _eng_to_float(val: str) -> float:
    suffixes = {
        "f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3,
        "k": 1e3, "K": 1e3, "M": 1e6, "G": 1e9, "T": 1e12,
    }
    s = val.strip()
    if s and s[-1] in suffixes:
        return float(s[:-1]) * suffixes[s[-1]]
    return float(s)


def analyze_case(test: str, raw_dir: Path, params: dict[str, str], *, latch_p: str, latch_n: str) -> dict[str, Any]:
    """Analyze one raw folder; ``params`` holds the deck parameters that differ from the defaults."""
    vdd = _eng_to_float(params.get("vdd", "0.8"))
    tclk = _eng_to_float(params.get("tclk", "1n"))
    if test == "pss_pnoise":
        return analyze_pss_pnoise(
            raw_dir,
            vdd=vdd,
            vidin=_eng_to_float(params.get("vidin", "1m")),
            tclk=tclk,
            v_observe=_eng_to_float(params.get("v_observe", "200m")),
            latch_p=latch_p,
            latch_n=latch_n,
        )
    if test == "delay":
        return analyze_delay(raw_dir, vdd=vdd, tclk=tclk)
    if test == "trannoise":
        return analyze_trannoise(
            raw_dir,
            vdd=vdd,
            vidin=_eng_to_float(params.get("vidin", "400u")),
            tclk=tclk,
            n_warmup=int(params.get("n_warmup", "2")),
            n_cycles=int(params.get("n_cycles", "300")),
        )
    if test == "kickback":
        if str(TB_DIR) not in sys.path:
            sys.path.insert(0, str(TB_DIR))
        from analyze_cmp_kickback import analyze_kickback

        return analyze_kickback(
            raw_dir,
            vdd=vdd,
            vref=_eng_to_float(params.get("vref", params.get("vdd", "0.8"))),
            n_bits=int(params.get("n_bits", "10")),
            vidin=_eng_to_float(params.get("vidin", "1m")),
        )
    return analyze_offset(raw_dir, vrange=_eng_to_float(params.get("vrange", "50m")))


def stage_and_run_case(
    *,
    test: str,
    run_dir: Path,
    models_text: str,
    dut_text: str,
    params: dict[str, str],
    latch_p: str,
    latch_n: str,
    spectre_cmd: str,
    spectre_args: list[str],
) -> dict[str, Any]:
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "models_corner.scs").write_text(models_text)
    (run_dir / "dut_subckt.scs").write_text(dut_text)

    src_tb = TB_DIR / TESTS[test]
    deck_txt = patch_deck(src_tb.read_text(), params, latch_p=latch_p, latch_n=latch_n)
    deck_path = run_dir / src_tb.name
    deck_path.write_text(deck_txt)
    if test == "offset":
        shutil.copy2(TB_DIR / "cmp_bisect.va", run_dir / "cmp_bisect.va")

    raw_dir = run_spectre(spectre_cmd, deck_path, extra_args=spectre_args)
    return analyze_case(test, raw_dir, params, latch_p=latch_p, latch_n=latch_n)


def main() -> int:
    ap = argparse.ArgumentParser(description="Run process-independent comparator Spectre TBs.")
    ap.add_argument("--analyze", nargs=2, metavar=("TEST", "RAW_DIR"), help="Analyze one finished run")
    ap.add_argument("--set", nargs="*", default=[], metavar="NAME=VALUE", help="Deck parameters changed from the defaults")
    ap.add_argument("--latch-p", default="I0.LP", help="Latch node that ends high for VIP > VIN")
    ap.add_argument("--latch-n", default="I0.LM", help="Latch node that ends low for VIP > VIN")
    ap.add_argument("--config", help="JSON run config specifying models, DUT, corners, tests")
    ap.add_argument("--work-dir", help="Output directory for staged runs and summary.json")
    ap.add_argument("--spectre", default=os.environ.get("SPECTRE_BIN", "spectre"), help="Spectre binary")
    ap.add_argument("--max-workers", type=int, default=6, help="Parallel Spectre jobs")
    args = ap.parse_args()

    if args.analyze:
        test, raw = args.analyze
        if test not in TESTS:
            ap.error(f"unknown test {test}; choose from {', '.join(TESTS)}")
        params = dict(item.split("=", 1) for item in args.set)
        res = analyze_case(test, Path(raw), params, latch_p=args.latch_p, latch_n=args.latch_n)
        print(json.dumps(res, indent=2))
        return 0
    if not (args.config and args.work_dir):
        ap.error("give --analyze TEST RAW_DIR, or both --config and --work-dir")

    cfg = json.loads(Path(args.config).read_text())
    work_dir = Path(args.work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    spectre_args = cfg.get("spectre_args", [])

    jobs: list[tuple[str, dict[str, Any]]] = []
    for dut_entry in cfg["duts"]:
        dut_name = dut_entry["name"]
        dut_text = Path(dut_entry["dut_subckt"]).read_text()
        latch_p = dut_entry.get("latch_p", "I0.LP")
        latch_n = dut_entry.get("latch_n", "I0.LM")
        for corner in cfg["corners"]:
            cname = corner["name"]
            models_text = corner["models_scs"]
            base_params = {k: str(v) for k, v in corner.get("params", {}).items()}
            for tspec in cfg["tests"]:
                tname = tspec["test"]
                sweeps = tspec.get("sweeps", [{}])
                for idx, sw in enumerate(sweeps):
                    params = dict(base_params)
                    params.update({k: str(v) for k, v in tspec.get("params", {}).items()})
                    params.update({k: str(v) for k, v in sw.items()})
                    label = f"{dut_name}__{cname}__{tname}" + (f"__{idx}" if len(sweeps) > 1 else "")
                    jobs.append(
                        (
                            label,
                            dict(
                                test=tname,
                                run_dir=work_dir / label,
                                models_text=models_text,
                                dut_text=dut_text,
                                params=params,
                                latch_p=latch_p,
                                latch_n=latch_n,
                                spectre_cmd=args.spectre,
                                spectre_args=spectre_args,
                            ),
                        )
                    )

    results: dict[str, Any] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        fut_map = {pool.submit(stage_and_run_case, **kw): (lbl, kw) for lbl, kw in jobs}
        for fut in concurrent.futures.as_completed(fut_map):
            lbl, kw = fut_map[fut]
            metrics = fut.result()
            results[lbl] = {"test": kw["test"], "params": kw["params"], "metrics": metrics}
            print(f"[OK] {lbl}: {metrics}", flush=True)

    summary_path = work_dir / "summary.json"
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True))
    print(f"\nSaved summary -> {summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
