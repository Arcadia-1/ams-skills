"""Paths of the five_transistor suite plus the shared ngspice helpers.

The helpers live in ``common/ngspice/ngspice_core.py``. A symlinked skill still
finds them; a skill folder copied on its own also needs ``common/ngspice``.
"""

import sys
from pathlib import Path

_SUITE_DIR = Path(__file__).resolve().parent
_CORE_DIR = next(
    (p / "common/ngspice" for p in _SUITE_DIR.parents if (p / "common/ngspice/ngspice_core.py").exists()),
    None,
)
if _CORE_DIR is None:
    raise ImportError("common/ngspice/ngspice_core.py not found; use a full ams-skills checkout")
if str(_CORE_DIR) not in sys.path:
    sys.path.insert(0, str(_CORE_DIR))

from ngspice_core import (  # noqa: E402,F401
    check_ngspice,
    find_ngspice,
    parse_print_table,
    parse_wrdata,
    render_from,
    run_ngspice,
    spath,
    strip_ansi,
    suite_paths,
)

_PATHS = suite_paths(_SUITE_DIR, "five_transistor")
NETLIST_DIR = _PATHS["NETLIST_DIR"]
MODEL_DIR = _PATHS["MODEL_DIR"]
LOG_DIR = _PATHS["LOG_DIR"]
PLOT_DIR = _PATHS["PLOT_DIR"]
NETLIST_SAVE_DIR = _PATHS["NETLIST_SAVE_DIR"]
NETLIST_DUT_DIR = _PATHS["NETLIST_DUT_DIR"]
NETLIST_TB_DIR = _PATHS["NETLIST_TB_DIR"]


def render_template(tmpl_name, **kwargs):
    return render_from(NETLIST_DIR, tmpl_name, **kwargs)


def run_rendered_netlist(tmpl_name, kwargs, log_path, timeout=180):
    """Render a testbench, keep it with the outputs, and run it."""
    netlist = NETLIST_TB_DIR / (Path(log_path).stem + ".cir")
    netlist.write_text(render_template(tmpl_name, **kwargs), encoding="utf-8")
    return run_ngspice(netlist, log=log_path, timeout=timeout)
