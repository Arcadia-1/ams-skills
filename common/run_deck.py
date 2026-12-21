#!/usr/bin/env python3
"""Run one bundled Spectre deck, by default with its example circuit.

    python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs
    python3 common/run_deck.py DECK --dut my_ldo.scs --models my_corner.scs

The skill's ``assets`` folder is copied to a run folder, where the deck finds
``dut_subckt.scs`` (default: ``dut_example.scs`` next to the deck) and
``models_corner.scs`` (default: ``common/models_generic_bsim4.scs``). Results are
PSF ASCII, ready for the suite's ``analyze_*.py``. Needs only Python 3.6 or newer.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def find_common(deck: Path) -> Path:
    for parent in deck.parents:
        if (parent / "common/models_generic_bsim4.scs").exists():
            return parent / "common"
    raise SystemExit("common/ not found above the deck; use a full checkout or install with --copy")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck", type=Path, help="path of a tb_*.scs file")
    ap.add_argument("--dut", type=Path, help="netlist that defines the subcircuit the deck needs")
    ap.add_argument("--models", type=Path, help="device model file or corner wrapper")
    ap.add_argument("--out", type=Path, help="run folder (default: WORK/decks/<deck name>)")
    ap.add_argument("--preset", default="cx", help="Spectre X preset (default: cx)")
    ap.add_argument("--spectre", default="spectre", help="Spectre executable")
    ap.add_argument("--stage-only", action="store_true", help="prepare the run folder without simulating")
    ap.add_argument("extra", nargs="*", help="further Spectre options, after --")
    args = ap.parse_args()

    deck = args.deck.resolve()
    if not deck.exists():
        raise SystemExit(f"deck not found: {deck}")
    common = find_common(deck)
    assets = next((p for p in deck.parents if p.name == "assets"), None)
    if assets is None:  # common/tb decks
        assets = deck.parent
    out = (args.out or common.parent / "WORK/decks" / deck.stem).resolve()
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(assets, out / "assets", ignore=shutil.ignore_patterns("ngspice", "__pycache__"))
    suite = out / "assets" / deck.parent.relative_to(assets)

    text = deck.read_text(encoding="utf-8")
    if '"dut_subckt.scs"' in text:
        dut = args.dut or deck.parent / "dut_example.scs"
        if not dut.exists():
            raise SystemExit(f"no circuit: pass --dut (looked for {dut})")
        shutil.copyfile(dut, suite / "dut_subckt.scs")
    if '"models_corner.scs"' in text:
        shutil.copyfile(args.models or common / "models_generic_bsim4.scs", suite / "models_corner.scs")
    if args.stage_only:
        print(suite)
        return 0

    raw = suite / "raw"
    # Without -preset_override, Spectre X ignores the deck's maxstep, errpreset and tolerances
    cmd = [args.spectre, f"+preset={args.preset}", "-preset_override", "-format", "psfascii", "-raw", str(raw), "+log", "spectre.log", *args.extra, deck.name]
    rc = subprocess.run(cmd, cwd=suite, stdout=subprocess.DEVNULL).returncode
    log = suite / "spectre.log"
    if log.exists():
        print("\n".join(log.read_text(encoding="utf-8", errors="replace").splitlines()[-3:]))
    print(f"exit {rc}  results: {raw}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
