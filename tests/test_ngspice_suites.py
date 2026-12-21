"""Checks for the ngspice suites; the simulation test needs ngspice on PATH."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SUITES = sorted(p.parent for p in ROOT.glob("skills/*/assets/ngspice/**/ngspice_common.py"))
MODELS = sorted((ROOT / "common/ngspice/models").glob("*.lib"))


def test_all_five_suites_are_present() -> None:
    assert len(SUITES) == 5


@pytest.mark.parametrize("suite", SUITES, ids=lambda p: p.relative_to(ROOT / "skills").as_posix())
def test_referenced_templates_exist(suite: Path) -> None:
    names = {
        name
        for script in suite.glob("*.py")
        for name in re.findall(r"[\w]+\.cir\.tmpl", script.read_text(encoding="utf-8"))
    }
    assert names
    assert not [n for n in names if not (suite / "netlist" / n).exists()]


@pytest.mark.parametrize("script", sorted(s for d in SUITES for s in d.glob("*.py")), ids=lambda p: p.name)
def test_scripts_have_no_machine_specific_paths(script: Path) -> None:
    assert not re.search(r"[\"'][A-Za-z]:[/\\]", script.read_text(encoding="utf-8"))


@pytest.mark.parametrize("model", MODELS, ids=lambda p: p.name)
def test_bsim3_cards_use_default_flicker_noise(model: Path) -> None:
    """The public PTM BSIM3 cards publish no 1/f data, so none may be added."""
    text = model.read_text(encoding="utf-8")
    if re.search(r"level\s*=\s*49", text, re.IGNORECASE):
        assert not re.search(r"\bnoi[abc]\s*=", text, re.IGNORECASE)


@pytest.mark.skipif(not (shutil.which("ngspice") or shutil.which("ngspice_con")), reason="needs ngspice")
@pytest.mark.parametrize(
    ("script", "report", "label", "low", "high"),
    [
        ("opamp-ota/assets/ngspice/five_transistor/run_ota.py", "ota_report.txt", "DC gain", 30, 60),
        ("opamp-ota/assets/ngspice/two_stage/run_opamp.py", "opamp_report.txt", "Est. PM", 55, 90),
        ("ldo/assets/ngspice/run_ldo.py", "ldo_report.txt", "Phase margin", 45, 90),
    ],
)
def test_suite_simulates(tmp_path, script, report, label, low, high) -> None:
    env = dict(os.environ, ANALOG_WORK_DIR=str(tmp_path), MPLBACKEND="Agg")
    subprocess.run([sys.executable, "-B", str(ROOT / "skills" / script)], env=env, check=True, timeout=120)
    text = (tmp_path / "logs" / report).read_text(encoding="utf-8")
    value = float(re.search(re.escape(label) + r"\s*:\s*([-\d.]+)", text).group(1))
    assert low < value < high
