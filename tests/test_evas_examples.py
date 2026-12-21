"""Run every EVAS example and its waveform check (needs the evas-sim package)."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("evas")
SKILL = Path(__file__).resolve().parents[1] / "skills/evas-sim"
# The full analysis runs four 5.5 ms simulations at once, too much for a CI machine; run its short deck
LONG = {"gain_extraction": "tb_gain_extraction.scs"}
GROUPS = sorted(p.parent.relative_to(SKILL).as_posix() for p in SKILL.glob("examples/*/*/tb_*.scs"))


@pytest.mark.parametrize("group", sorted(set(GROUPS)))
def test_example(tmp_path: Path, group: str) -> None:
    skill = tmp_path / "evas-sim"
    shutil.copytree(SKILL / group, skill / group)
    folder = skill / group
    env = dict(os.environ, MPLBACKEND="Agg")
    runs = [[sys.executable, s.name] for s in sorted(folder.glob("analyze_*.py"))]
    if not runs or folder.name in LONG:
        deck = folder / LONG[folder.name] if folder.name in LONG else next(folder.glob("tb_*.scs"))
        runs = [[sys.executable, "-m", "evas", "simulate", deck.name, "-o", str(skill / "output" / folder.name)]]
    runs += [[sys.executable, s.name] for s in sorted(folder.glob("validate_*.py"))]
    for command in runs:
        done = subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True, timeout=120)
        assert done.returncode == 0, f"{command[1:]}\n{done.stdout[-1500:]}\n{done.stderr[-1500:]}"
