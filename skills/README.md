# Skill Layout

Each folder here is one skill, and its name is the skill's name.

- Circuit skills: `sar-adc/`, `dac/`, `pll/`, `oscillator/`, `serdes/`, `opamp-ota/`, `ldo/`, `dcdc-buck/`, `bandgap/`, `supervisor/`
- Tool skills: `veriloga/`, `evas-sim/`, `openvaf/`

```text
<skill>/
├── SKILL.md             # scope, routing table, main pitfalls
├── agents/openai.yaml   # display name and invocation policy
├── references/          # measurement recipes, pitfalls, pass criteria
├── assets/
│   ├── tb/              # Spectre decks, one folder per suite, each with README.md,
│   │                    # dut_example.scs and an analyzer
│   ├── va/              # Verilog-A models
│   └── ngspice/         # optional license-free suites
└── evals/evals.json     # sample prompts with expected answers
```

Tool skills have no `assets/tb`. Shared parsers, models and runners are in [`common/`](../common/README.md).

## Rules checked by `scripts/validate_repo.py`

- The skill name equals the folder name, and the description has at most 1024 characters.
- `SKILL.md` mentions every file in `references/`, and every path it names exists.
- Every suite whose decks need a circuit ships a `dut_example.scs` that defines it.
- No foundry names, PDK paths, host names or private project names appear anywhere.

## What belongs in a skill

Write what a strong model would get wrong or could not know: simulator settings, measurement setups, traps, limits with
numbers. Leave out textbook theory. List the decks only in the README of `assets/tb`.
