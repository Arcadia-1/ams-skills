# ams-skills

Agent skills for analog and mixed-signal IC design, with testbenches that run as shipped. No foundry data.

| Skill | For |
|---|---|
| [`sar-adc`](skills/sar-adc/SKILL.md) | SAR ADCs and their blocks |
| [`dac`](skills/dac/SKILL.md) | Current-steering and R-2R DACs |
| [`pll`](skills/pll/SKILL.md) | Integer-N, fractional-N and digital PLLs |
| [`oscillator`](skills/oscillator/SKILL.md) | Crystal and RC oscillators |
| [`serdes`](skills/serdes/SKILL.md) | NRZ and PAM4 links |
| [`opamp-ota`](skills/opamp-ota/SKILL.md) | Op amps and OTAs |
| [`ldo`](skills/ldo/SKILL.md) | Linear regulators |
| [`dcdc-buck`](skills/dcdc-buck/SKILL.md) | Buck converters |
| [`bandgap`](skills/bandgap/SKILL.md) | Bandgap references |
| [`supervisor`](skills/supervisor/SKILL.md) | Reset circuits and temperature sensors |
| [`veriloga`](skills/veriloga/SKILL.md) | Writing Verilog-A |
| [`evas-sim`](skills/evas-sim/SKILL.md) | Running event-driven Verilog-A, no license |
| [`openvaf`](skills/openvaf/SKILL.md) | Compiling device models for ngspice |

```bash
./scripts/install_skills.sh                   # link all skills into .claude/skills
./scripts/install_skills.sh --copy ldo        # one self-contained copy
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs                      # example circuit
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs --dut my_ldo.scs     # yours
```

Decks need Spectre. `sar-adc`, `opamp-ota` and `ldo` also have ngspice suites under `assets/ngspice/`.
[Skill layout](skills/README.md) · [Related projects](docs/ecosystem.md)
