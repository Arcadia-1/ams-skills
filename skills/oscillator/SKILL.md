---
name: oscillator
description: >
  Design and verify Pierce crystal oscillators and on-chip RC relaxation oscillators. Spectre decks, analyzers and
  Verilog-A models for negative resistance and startup margin, crystal drive level, load-capacitance pulling and
  high-Q phase noise, and for RC oscillator drift over temperature and supply, trim, enable startup, jitter and duty
  cycle. Use for choosing gm, load capacitors or a trim bank, and when a crystal oscillator does not start, decays or
  blows up in simulation, or an RC clock drifts. For LC or ring VCOs and DCOs use pll.
---

# Crystal and RC oscillators

Rules and process-independent decks for fundamental-mode Pierce oscillators and dual-capacitor RC oscillators.
Voltage- and digitally-controlled oscillators are in [`pll`](../pll/SKILL.md).

| Task | Read or run |
|---|---|
| Crystal startup margin, drive level, trim, phase noise | `references/crystal-oscillator-xo.md`, `assets/tb/xo/` |
| RC oscillator drift, comparator delay, trim, jitter | `references/rc-relaxation-oscillator.md`, `assets/tb/rc_osc/` |
| Simulator settings, pitfalls and targets | `references/simulation-and-verification.md` |
| Behavioral Pierce amplifier, usable in `pss` and `pnoise` | `assets/va/va_xo_amp.va` |
| Behavioral RC oscillator | `assets/va/va_rc_osc.va` |

## Pitfalls that cost the most time

1. Without `-preset_override`, Spectre X ignores the time step and method of the deck, and a good crystal oscillator dies.
2. An initial condition on the motional inductor creates hundreds of volts. Start with a current pulse.
3. Check the margin at the highest load capacitance. More gm is not always better, because of the shunt capacitance.
4. Drive level depends on C1 + 2 C0, not C1 + C0.
5. The small-signal frequency overstates the trim range, in the example by a factor of two. Use `pss`.
6. Without transient noise a transistor RC oscillator shows no jitter and passes.

## Run a deck

```bash
python3 common/run_deck.py skills/oscillator/assets/tb/xo/tb_xo_startup_drive.scs
python3 skills/oscillator/assets/tb/xo/analyze_xo.py startup WORK/decks/tb_xo_startup_drive/assets/tb/xo/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
