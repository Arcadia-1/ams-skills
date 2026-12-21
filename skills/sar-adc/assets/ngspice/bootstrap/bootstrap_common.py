#!/usr/bin/env python3
"""
bootstrap_common.py
===================
Shared circuit parameters, DUT rendering, and helpers for bootstrap switch skill.

Paths, the ngspice runner and the parsers come from ngspice_common.py.
"""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ngspice_common import (
    LOG_DIR, MODEL_DIR, NETLIST_SAVE_DIR, PLOT_DIR,
    check_ngspice, find_ngspice, parse_print_table, parse_wrdata,
    render_template, run_ngspice, spath, strip_ansi,
)

MODEL_PATH = spath(MODEL_DIR / "ptm180.lib")

# ─────────────────────────────────────────────────────────────────────────────
# Circuit / technology parameters — 180nm PTM, VDD=1.8V
# ─────────────────────────────────────────────────────────────────────────────
VDD  = 1.8       # V  (180nm nominal supply)
L_NM = 180       # nm

# Clock: 50 MHz (T=20ns) — slow enough for bootstrap to settle
FCLK = 50e6      # Hz
TCLK = 1 / FCLK  # s  = 20 ns

# Transistor widths (µm)
W = dict(
    sw    = 10.0,  # sampling switch MS — wider = lower Ron
    m1    = 3.0,   # PMOS reset (charges CB top)
    m2    = 1.0,   # NMOS reset (discharges CB bottom)
    m3    = 1.0,   # NMOS VIN→CB bottom
    m4    = 3.0,   # PMOS top-plate conduction
    m4a   = 1.0,   # NMOS M4 gate driver
    m4b   = 3.0,   # PMOS M4 gate pre-charge
    m4c   = 1.0,   # NMOS startup
    m5    = 1.0,   # NMOS gate pull-down
    m5a   = 1.0,   # NMOS cascode
    inv_p = 3.0,   # inverter PMOS
    inv_n = 1.0,   # inverter NMOS
)

CB = 1e-12   # F  bootstrap capacitor (1 pF)
CS = 400e-15 # F  sampling capacitor (400 fF)


# ─────────────────────────────────────────────────────────────────────────────
# DUT rendering
# ─────────────────────────────────────────────────────────────────────────────
def render_dut(l_nm=None, tag=None):
    """
    Render bootstrap_switch.cir.tmpl → netlists/bootstrap_switch_dut[_tag].cir.

    Parameters
    ----------
    l_nm : int or None
        Channel length in nm. Defaults to L_NM (180nm).
    tag : str or None
        Optional suffix for the output filename, e.g. "45nm" → dut_45nm.cir.
        Use this when running multiple nodes in parallel to avoid file conflicts.

    Returns (include_line_str, None).
    """
    l_nm = l_nm or L_NM
    fname = f"bootstrap_switch_dut{'_' + tag if tag else ''}.cir"
    text = render_template(
        "bootstrap_switch.cir.tmpl",
        L       = f"{l_nm}n",
        W_sw    = W["sw"],
        W_m1    = W["m1"],
        W_m2    = W["m2"],
        W_m3    = W["m3"],
        W_m4    = W["m4"],
        W_m4a   = W["m4a"],
        W_m4b   = W["m4b"],
        W_m4c   = W["m4c"],
        W_m5    = W["m5"],
        W_m5a   = W["m5a"],
        W_inv_p = W["inv_p"],
        W_inv_n = W["inv_n"],
        CB      = f"{CB:.4e}",
    )
    dut_path = NETLIST_SAVE_DIR / fname
    dut_path.write_text(text, encoding="utf-8")
    return f".include {spath(dut_path)}", None


def common_kw(dut_include):
    """Keyword args shared by all testbench templates."""
    return dict(
        VDD        = VDD,
        model_path = MODEL_PATH,
        dut_include = dut_include,
        L          = f"{L_NM}n",
        W_sw       = W["sw"],
        CS         = f"{CS:.4e}",
        fclk_mhz   = FCLK / 1e6,
        tclk       = f"{TCLK:.4e}",
        t_high     = f"{TCLK/2:.4e}",
    )


def run_netlist(tmpl_name, kw, log_path, timeout=120):
    """Render template, write temp file, run ngspice, return exit code."""
    text = render_template(tmpl_name, **kw)
    save_path = NETLIST_SAVE_DIR / (Path(log_path).stem + ".cir")
    save_path.write_text(text, encoding="utf-8")
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".cir", delete=False, encoding="utf-8"
    ) as f:
        f.write(text)
        tmp = f.name
    try:
        return run_ngspice(tmp, log=log_path, timeout=timeout)
    finally:
        os.unlink(tmp)


def circuit_params(extra=None):
    """Return base circuit parameter dict."""
    p = dict(VDD=VDD, L_NM=L_NM, FCLK=FCLK, CB=CB, CS=CS, W=W)
    if extra:
        p.update(extra)
    return p
