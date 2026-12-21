#!/usr/bin/env python3
"""Shared ngspice runner, template renderer and output parsers.

Every ngspice suite under ``skills/*/assets/ngspice`` has a small
``ngspice_common.py`` that loads this module and calls :func:`suite_paths`.
Generated files go to ``WORK/<suite>/`` at the repository root; set
``ANALOG_WORK_DIR`` to write them somewhere else.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = Path(__file__).resolve().parent / "models"


def suite_paths(suite_dir, name: str) -> dict[str, Path]:
    """Return the path constants of one suite and create its output folders."""
    root = os.environ.get("ANALOG_WORK_DIR")
    work = Path(root) if root else REPO_ROOT / "WORK" / name
    saved = work / "netlists"
    paths = {
        "NETLIST_DIR": Path(suite_dir) / "netlist",
        "MODEL_DIR": MODEL_DIR,
        "LOG_DIR": work / "logs",
        "PLOT_DIR": work / "plots",
        "NETLIST_SAVE_DIR": saved,
        "NETLIST_DUT_DIR": saved / "dut",
        "NETLIST_TB_DIR": saved / "testbench",
    }
    for key in ("LOG_DIR", "PLOT_DIR", "NETLIST_DUT_DIR", "NETLIST_TB_DIR"):
        paths[key].mkdir(parents=True, exist_ok=True)
    return paths


def strip_ansi(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def spath(path) -> str:
    """Forward-slash path string for SPICE ``.include`` lines."""
    return str(path).replace("\\", "/")


def find_ngspice() -> str:
    """Return the ngspice executable, preferring the console build on Windows."""
    for exe in ("ngspice_con", "ngspice"):
        if shutil.which(exe):
            return exe
    program_files = Path(os.environ.get("ProgramFiles", "C:/Program Files"))
    for folder in sorted(program_files.glob("ngspice*/Spice64/bin")) + [program_files / "Spice64/bin"]:
        for exe in ("ngspice_con.exe", "ngspice.exe"):
            if (folder / exe).exists():
                return str(folder / exe)
    return "ngspice"  # let subprocess raise a clear error


def check_ngspice() -> str:
    exe = find_ngspice()
    proc = subprocess.run([exe, "-v"], capture_output=True, text=True, check=False)
    lines = [
        line.strip("* ")
        for line in strip_ansi(proc.stdout or proc.stderr or "").splitlines()
        if line.strip("* ")
    ]
    if lines:
        print(f"  {lines[0]}")
    return exe


def render_from(netlist_dir, tmpl_name: str, **kwargs) -> str:
    """Fill the ``str.format`` placeholders of one ``.cir.tmpl`` file."""
    return (Path(netlist_dir) / tmpl_name).read_text(encoding="utf-8").format(**kwargs)


def run_ngspice(netlist, log=None, timeout: float = 180) -> int:
    """Run ngspice in batch mode and return its exit code.

    It runs in a temporary folder, because the BSIM3 model writes a
    ``b3v3_1check.log`` into the current one.
    """
    args = [find_ngspice(), "-b"]
    if log:
        args += ["-o", str(Path(log).resolve())]
    args.append(str(Path(netlist).resolve()))
    kwargs = {}
    if sys.platform == "win32":
        kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
    with tempfile.TemporaryDirectory() as cwd:
        return subprocess.run(
            args,
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            timeout=timeout,
            check=False,
            cwd=cwd,
            **kwargs,
        ).returncode


def parse_wrdata(path):
    """Parse ``wrdata`` output into an array with one row per point.

    ngspice repeats the scale before every vector: ``x y1 x y2 ...``.
    """
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return None
    rows = []
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            values = [float(token) for token in line.split()]
        except ValueError:
            continue
        if len(values) >= 2:
            rows.append(values)
    return np.array(rows, dtype=float) if rows else None


def parse_print_table(log_path):
    """Parse the tab-separated ``.print`` table of an ngspice log."""
    rows = {}
    for line in Path(log_path).read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.strip().split("\t")
        if len(parts) >= 2 and parts[0].isdigit():
            try:
                values = [float(p.rstrip(",")) for p in parts[1:] if p.strip(" ,")]
            except ValueError:
                continue
            if values:
                rows[int(parts[0])] = values
    return np.array([rows[k] for k in sorted(rows)]) if rows else None
