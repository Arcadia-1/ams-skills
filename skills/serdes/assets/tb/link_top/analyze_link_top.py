#!/usr/bin/env python3
"""Analyze Spectre PSF ASCII outputs from End-to-End SerDes Link Top-Level TB.

Usage:
  python analyze_link_top.py <psf_dir> [--ui 100e-12] [--t-skip 8e-9]
"""

from __future__ import annotations

import argparse
import json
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


def analyze_link(psf_dir: Path, *, ui: float, t_skip: float, vdd: float) -> dict[str, object]:
    d = parse_psf_ascii(find_single(psf_dir, ["*.tran", "tran.tran*"]))
    t = d["time"]
    sym = sent_symbols(t, d["BIT_TX"], ui_s=ui)
    edges = np.asarray(crossings(t, d["CLK_RX"], 0.5 * vdd, direction="rising"))
    clk_ph = float(np.median(edges / ui % 1.0))

    def eye(node: str, clk: float | None = None) -> dict[str, object]:
        v = d[node + "P"] - d[node + "N"]
        return symbol_eye(t, v, sym, ui_s=ui, t_skip=t_skip, clk_phase_ui=clk)

    # Decisions are read half a UI after each sampling edge
    ks = np.arange(int(np.ceil(t_skip / ui)), int(t[-1] / ui) - 2)
    rx = (np.interp((ks + clk_ph + 0.5) * ui, t, d["DOUTP"] - d["DOUTN"]) >= 0.0).astype(int)
    lag, bits, errors = count_errors(sym[ks], rx, max_lag=80)
    return {
        "tx_eye": eye("TX"),
        "after_channel_eye": eye("RX"),
        "after_ctle_eye": eye("EQ"),
        "after_dfe_eye": eye("SUM", clk_ph),
        "link_latency_ui": lag,
        "bits_checked": bits,
        "bit_errors": errors,
        "ber_upper_95pct": ber_upper_bound(errors, bits),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Analyze End-to-End SerDes Link Top-Level outputs.")
    ap.add_argument("psf_dir", type=Path)
    ap.add_argument("--ui", type=float, default=100e-12)
    ap.add_argument("--t-skip", type=float, default=8.0e-9)
    ap.add_argument("--vdd", type=float, default=1.0)
    args = ap.parse_args(argv)
    print(json.dumps(analyze_link(args.psf_dir, ui=args.ui, t_skip=args.t_skip, vdd=args.vdd), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
