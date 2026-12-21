#!/usr/bin/env python3
"""Analyze Spectre PSF ASCII outputs from SerDes PAM4 testbenches.

Usage:
  python analyze_pam4.py tx_rlm <psf_dir> [--ui 100e-12] [--t-skip 2.5e-9]
  python analyze_pam4.py dfe_ber <psf_dir> [--ui 100e-12] [--t-skip 5.0e-9] [--vdd 1.0]
  python analyze_pam4.py link_top <psf_dir> [--ui 100e-12] [--t-skip 6.0e-9] [--vdd 1.0]
"""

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
sys.path.insert(1, str(Path(__file__).resolve().parents[1]))


from link_checks import ber_upper_bound, count_errors, sent_symbols, symbol_eye
from psf_utils import crossings, find_single, parse_psf_ascii

# Gray code: symbol index 0..3 -> MSB, LSB
_GRAY = np.array([[0, 0], [0, 1], [1, 1], [1, 0]])


def pam4_eye_and_rlm(
    t: np.ndarray, v: np.ndarray, sym: np.ndarray, *, ui: float, t_skip: float, clk_ph: float | None = None
) -> dict[str, object]:
    """Three eye openings, sorted by the sent symbols, plus the IEEE 802.3 RLM of the levels."""
    eye = symbol_eye(t, v, sym, ui_s=ui, t_skip=t_skip, clk_phase_ui=clk_ph)
    v0, v1, v2, v3 = eye["levels_mv"]
    v_mid = 0.5 * (v0 + v3)
    es1 = (v1 - v_mid) / (v0 - v_mid)
    es2 = (v2 - v_mid) / (v3 - v_mid)
    rlm = min(3.0 * es1, 3.0 * es2, 2.0 - 3.0 * es1, 2.0 - 3.0 * es2)
    return {**eye, "outer_swing_pp_mv": v3 - v0, "rlm": rlm, "rlm_pass": bool(rlm >= 0.95)}


def pam4_errors(
    d: dict[str, np.ndarray], sym: np.ndarray, *, ui: float, t_skip: float, vdd: float, clk_ph: float
) -> dict[str, object]:
    """Symbol and Gray-bit errors; decisions are read half a UI after each sampling edge."""
    t = d["time"]
    ks = np.arange(int(math.ceil(t_skip / ui)), int(t[-1] / ui) - 2)
    ts = (ks + clk_ph + 0.5) * ui
    rx_sym = np.clip(np.rint(np.interp(ts, t, d["SYM_RX"])).astype(int), 0, 3)
    lag, n_sym, sym_errors = count_errors(sym[ks], rx_sym, max_lag=80)
    tx_bits = _GRAY[sym[ks][:n_sym]]
    rx_bits = np.column_stack([np.interp(ts, t, d[b]) >= 0.5 * vdd for b in ("MSB_RX", "LSB_RX")])[lag:][:n_sym]
    bit_errors = int(np.sum(tx_bits != rx_bits))
    return {
        "symbol_latency_ui": lag,
        "symbols_checked": n_sym,
        "symbol_errors": sym_errors,
        "bits_checked": 2 * n_sym,
        "bit_errors": bit_errors,
        "ber_upper_95pct": ber_upper_bound(bit_errors, 2 * n_sym),
    }


def analyze(psf_dir: Path, *, mode: str, ui: float, t_skip: float, vdd: float) -> dict[str, object]:
    d = parse_psf_ascii(find_single(psf_dir, ["*.tran", "tran.tran*"]))
    t = d["time"]
    sym = sent_symbols(t, d["SYM_TX"], ui_s=ui, threshold=None)

    def eye(node: str, clk: float | None = None) -> dict[str, object]:
        v = d[node + "P"] - d[node + "N"]
        return pam4_eye_and_rlm(t, v, sym, ui=ui, t_skip=t_skip, clk_ph=clk)

    if mode == "tx_rlm":
        return eye("OUT")

    edges = np.asarray(crossings(t, d["CLK_RX"], 0.5 * vdd, direction="rising"))
    clk_ph = float(np.median(edges / ui % 1.0))
    errors = pam4_errors(d, sym, ui=ui, t_skip=t_skip, vdd=vdd, clk_ph=clk_ph)
    if mode == "dfe_ber":
        return {"before_dfe_pam4": eye("RX"), "after_dfe_pam4": eye("SUM", clk_ph), **errors}

    tx, dfe = eye("TX"), eye("SUM", clk_ph)
    return {
        "tx_pam4": tx,
        "ch_pam4": eye("RX"),
        "ctle_pam4": eye("EQ"),
        "dfe_pam4": dfe,
        **errors,
        # A short run cannot prove a BER: this only rules out a broken link
        "link_screen_pass": bool(errors["bit_errors"] == 0 and dfe["eye_height_at_clk_mv"] > 0.0 and tx["rlm_pass"]),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Analyze SerDes PAM4 Spectre outputs.")
    sub = ap.add_subparsers(dest="mode", required=True)
    for mode, t_skip in (("tx_rlm", 2.5e-9), ("dfe_ber", 5.0e-9), ("link_top", 10.0e-9)):
        p = sub.add_parser(mode)
        p.add_argument("psf_dir", type=Path)
        p.add_argument("--ui", type=float, default=100e-12)
        p.add_argument("--t-skip", type=float, default=t_skip)
        p.add_argument("--vdd", type=float, default=1.0)
    args = ap.parse_args(argv)
    res = analyze(args.psf_dir, mode=args.mode, ui=args.ui, t_skip=args.t_skip, vdd=args.vdd)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
