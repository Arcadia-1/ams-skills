# Skill layout

```text
<skill>/                 # folder name = skill name
├── SKILL.md             # scope, routing table, main pitfalls
├── references/          # measurement recipes, pitfalls, pass criteria
├── assets/tb/           # Spectre suites: decks, dut_example.scs, analyzer, README
├── assets/va/           # Verilog-A models
├── assets/ngspice/      # optional license-free suites
├── agents/openai.yaml
└── evals/evals.json
```

Circuit skills: `sar-adc/` `dac/` `pll/` `oscillator/` `serdes/` `opamp-ota/` `ldo/` `dcdc-buck/` `bandgap/` `supervisor/`.
Tool skills, without `assets/tb`: `veriloga/` `evas-sim/` `openvaf/`.

Write only what a strong model would get wrong or could not know. Check with `python3 -B scripts/validate_repo.py` and
`python3 -m pytest -q tests`.
