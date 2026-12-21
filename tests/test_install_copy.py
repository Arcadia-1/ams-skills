"""A copied skill must work without the rest of the repository."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_copied_skill_is_self_contained(tmp_path: Path) -> None:
    subprocess.run(["bash", str(ROOT / "scripts/install_skills.sh"), "--target", str(tmp_path), "--copy", "ldo"], check=True)
    skill = tmp_path / "ldo"
    for script in ("assets/tb/analyze_ldo.py", "assets/ngspice/run_ldo.py"):
        subprocess.run([sys.executable, "-B", str(skill / script), "--help"], check=True, stdout=subprocess.DEVNULL)
    deck = skill / "assets/tb/tb_ldo_stb.scs"
    done = subprocess.run(
        [sys.executable, "-B", str(skill / "common/run_deck.py"), str(deck), "--stage-only"],
        check=True, capture_output=True, text=True,
    )
    staged = Path(done.stdout.strip())
    assert (staged / "dut_subckt.scs").exists() and (staged / "models_corner.scs").exists()
