---
name: dcdc-buck
description: >
  Design and verify synchronous step-down (buck) converters with peak current-mode control. Spectre X decks and
  analyzers for efficiency in continuous and discontinuous conduction, ripple, soft start, load and line steps,
  averaged loop stability, short-circuit protection, supply rejection, switching spurs and dead time, with
  behavioral models that run as shipped. Use for buck compensation, slope compensation, efficiency, dead-time or
  protection work, and when a converter oscillates or overshoots.
---

# Synchronous buck converters

Rules and decks for integrated buck converters with peak current-mode control and Type II compensation.
Voltage-mode control and other topologies are not covered. Linear regulators are in [`ldo`](../ldo/SKILL.md).

| Task | Read or run |
|---|---|
| Duty cycle, ripple and loss cross-checks, dead time | `references/buck-fundamentals-and-losses.md` |
| Slope compensation, averaged model, compensation, protection | `references/control-loop-and-compensation.md` |
| Test pitfalls, targets and corners | `references/simulation-and-verification.md` |
| Spectre decks and transistor plug-in interfaces | `assets/tb/README.md` |
| Behavioral power stage and controller | `assets/va/va_buck_power_stage.va`, `assets/va/va_buck_controller.va` |
| Averaged model for `stb` and `ac` | `assets/va/va_buck_avg_model.va` |

## Pitfalls that cost the most time

1. `stb` and `ac` do not work on a switching netlist. Use the averaged model, or PSS with PAC.
2. Add slope of at least half the inductor down-slope, or the current loop oscillates above 50 % duty cycle.
3. Average power over whole switching cycles after full settling, or efficiency is off by several percent.
4. Power switches without drain and source areas have no body diode, so dead-time results are wrong.
5. Leading-edge blanking can let the current run away in a hard short.
6. Spectre X with `+preset=cx` ignores the accuracy settings of a deck unless `-preset_override` is given.

## Run a deck

```bash
python3 common/run_deck.py skills/dcdc-buck/assets/tb/tb_buck_loop_stb.scs
python3 skills/dcdc-buck/assets/tb/analyze_buck.py stb WORK/decks/tb_buck_loop_stb/assets/tb/raw
```

The decks contain their own behavioral converter. To test your circuit, replace the blocks named in the deck README.
