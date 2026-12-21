#!/usr/bin/env python3
"""Analyze Spectre PSF ASCII output from tb_frac_n_pll_lock.scs."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

COMMON_DIR = next(
    p / "common"
    for p in Path(__file__).resolve().parents
    if (p / "common" / "psf_utils.py").exists()
)
if str(COMMON_DIR) not in sys.path:
    sys.path.insert(0, str(COMMON_DIR))

from psf_utils import crossings, find_single, parse_psf_ascii


def _inband_spectrum(edges: np.ndarray, f_lo: float, f_hi: float) -> dict[str, float]:
    """Integrated edge-time error and largest discrete tone inside [f_lo, f_hi]."""
    n = len(edges)
    k = np.arange(n, dtype=float)
    slope, icpt = np.polyfit(k, edges, 1)
    tie = edges - (slope * k + icpt)
    f_out = 1.0 / slope
    win = np.hanning(n)
    spec = np.abs(np.fft.rfft(tie * win))
    freq = np.fft.rfftfreq(n, d=slope)
    band = (freq >= f_lo) & (freq <= f_hi)
    if np.sum(band) < 3:
        raise RuntimeError("Steady-state window too short to resolve the in-band spectrum")
    var = 2.0 * np.sum(spec[band] ** 2) / (n * np.sum(win**2))
    idx = int(np.argmax(np.where(band, spec, 0.0)))
    amp_s = 2.0 * float(spec[idx]) / float(np.sum(win))  # peak edge-time deviation
    return {
        "inband_f_lo_khz": f_lo * 1e-3,
        "inband_f_hi_khz": f_hi * 1e-3,
        "inband_det_jitter_fs": math.sqrt(var) * 1e15,
        "inband_max_tone_dbc": 20.0 * math.log10(max(math.pi * f_out * amp_s, 1e-15)),
        "inband_max_tone_khz": float(freq[idx]) * 1e-3,
    }


def analyze_frac_n_lock(
    psf_dir: Path,
    *,
    f_ref: float,
    n_eff: float,
    vdd: float = 0.9,
    t_window: float = 10.24e-6,
    f_lo: float = 150e3,
    f_hi: float = 1.0e6,
) -> dict[str, float]:
    f = find_single(psf_dir, ["*.tran", "tran.tran*"])
    d = parse_psf_ascii(f)
    t = d["time"]
    vctrl = d["VCTRL"]

    f_target = f_ref * n_eff
    ss = t >= float(t[-1]) - t_window
    vctrl_ss = vctrl[ss]

    edges = np.asarray(crossings(t[ss], d["OUTP"][ss], 0.5 * vdd, "rising"), dtype=float)
    if len(edges) < 10:
        raise RuntimeError(f"Expected >= 10 steady-state VCO edges, got {len(edges)}")
    f_locked = float((len(edges) - 1) / (edges[-1] - edges[0]))

    return {
        "n_eff_target": float(n_eff),
        "f_target_mhz": f_target * 1e-6,
        "f_locked_mhz": f_locked * 1e-6,
        "freq_err_ppm": (f_locked - f_target) / f_target * 1e6,
        "ss_vco_cycles": float(len(edges) - 1),
        "vctrl_mean_v": float(np.mean(vctrl_ss)),
        "vctrl_dsm_ripple_pp_mv": float(np.max(vctrl_ss) - np.min(vctrl_ss)) * 1e3,
        "vctrl_dsm_ripple_rms_mv": float(np.std(vctrl_ss)) * 1e3,
        **_inband_spectrum(edges, f_lo, f_hi),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Analyze Fractional-N PLL Spectre output.")
    ap.add_argument("psf_dir", type=Path)
    ap.add_argument("--f-ref", type=float, default=50.0e6)
    ap.add_argument("--n-eff", type=float, default=20.0 + 13.0 / 128.0)
    ap.add_argument("--vdd", type=float, default=0.9)
    ap.add_argument("--t-window", type=float, default=10.24e-6, help="steady-state window [s]")
    ap.add_argument("--f-lo", type=float, default=150e3, help="lower edge of the in-band spectrum [Hz]")
    ap.add_argument("--f-hi", type=float, default=1.0e6, help="upper edge, about the loop bandwidth [Hz]")
    args = ap.parse_args(argv)
    print(
        json.dumps(
            analyze_frac_n_lock(
                args.psf_dir,
                f_ref=args.f_ref,
                n_eff=args.n_eff,
                vdd=args.vdd,
                t_window=args.t_window,
                f_lo=args.f_lo,
                f_hi=args.f_hi,
            ),
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
