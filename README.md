# ams-skills

Agent skills for analog and mixed-signal IC design. Each skill gives an agent the measurement recipes, pitfalls and
pass criteria for one kind of circuit, with testbenches that run as shipped. No foundry data is included.

| Skill | Use it for | Runs in |
|---|---|---|
| [`sar-adc`](skills/sar-adc/SKILL.md) | SAR ADC: CDAC, comparator, bootstrapped switch, SAR logic, full converter | Spectre, ngspice |
| [`dac`](skills/dac/SKILL.md) | Current-steering and R-2R DACs | Spectre |
| [`pll`](skills/pll/SKILL.md) | Integer-N, fractional-N and all-digital PLLs and their blocks | Spectre |
| [`oscillator`](skills/oscillator/SKILL.md) | Crystal and RC relaxation oscillators | Spectre |
| [`serdes`](skills/serdes/SKILL.md) | NRZ and PAM4 links: channel, equalizers, slicers, CDR | Spectre |
| [`opamp-ota`](skills/opamp-ota/SKILL.md) | Op amps and OTAs, single-ended and fully differential | Spectre, ngspice |
| [`ldo`](skills/ldo/SKILL.md) | Linear regulators | Spectre, ngspice |
| [`dcdc-buck`](skills/dcdc-buck/SKILL.md) | Synchronous buck converters | Spectre |
| [`bandgap`](skills/bandgap/SKILL.md) | Bandgap references | Spectre |
| [`supervisor`](skills/supervisor/SKILL.md) | Power-on and brown-out reset, temperature sensor, thermal shutdown | Spectre |
| [`veriloga`](skills/veriloga/SKILL.md) | Writing and repairing Verilog-A | any |
| [`evas-sim`](skills/evas-sim/SKILL.md) | Simulating event-driven Verilog-A without a commercial license | EVAS |
| [`openvaf`](skills/openvaf/SKILL.md) | Compiling Verilog-A device models for ngspice | OpenVAF, ngspice |

## Install

```bash
git clone https://github.com/Arcadia-1/ams-skills.git && cd ams-skills
./scripts/install_skills.sh                                        # link all skills into .claude/skills
./scripts/install_skills.sh --target ~/.codex/skills sar-adc pll   # some skills, another agent
./scripts/install_skills.sh --copy ldo                             # one self-contained copy
```

## Run a testbench

With Spectre on the path, every deck runs with its example circuit:

```bash
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs --dut my_ldo.scs --models my_corner.scs
```

The example circuits are mostly behavioral and use generic models. They show that the testbench works and what its
output looks like; they are not designs to copy. The README next to each deck gives the pin contract and the analyzer
command.

Without a Spectre license, start with the ngspice suites:
[comparator and sampling switch](skills/sar-adc/assets/ngspice/README.md),
[OTA and op amp](skills/opamp-ota/assets/ngspice/README.md), [LDO](skills/ldo/assets/ngspice/README.md).

## Contribute

[`skills/README.md`](skills/README.md) describes the layout of a skill. Before a pull request:

```bash
python3 -B scripts/validate_repo.py
python3 -B -m pytest -q tests
```

Related projects are listed in [docs/ecosystem.md](docs/ecosystem.md).
