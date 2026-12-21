---
name: bandgap
description: >
  Design and verify bandgap voltage references and their PTAT and zero-TC bias currents, for 1.2 V and sub-1 V
  outputs. Spectre decks and analyzers for temperature drift, line regulation, startup, brown-out recovery, core
  loop stability, trim range, PSRR, noise and load steps, with a transistor-level example and fault-injection
  models. Use for bandgap accuracy, offset or trim budgets, and when a reference does not start or drifts.
---

# Bandgap references

Rules and process-independent decks for Kuijk and Banba cores and their companion bias currents.
Temperature sensors are in [`supervisor`](../supervisor/SKILL.md) and amplifier design in [`opamp-ota`](../opamp-ota/SKILL.md).

| Task | Read or run |
|---|---|
| Offset, trim, input polarity, startup and bias-current rules | `references/bandgap-fundamentals.md` |
| Test setup, checks, corners and fault injection | `references/simulation-and-verification.md` |
| Spectre decks and circuit interfaces | `assets/tb/README.md` |
| Transistor-level sub-1 V core that runs as shipped | `assets/tb/dut_example.scs` |
| Simple three-pin reference | `assets/va/va_bandgap.va` |
| Core with a breakable loop | `assets/va/va_bgr_core.va` |
| Full reference with trim, enable and fault switches | `assets/va/va_bgr_signoff.va` |

## Pitfalls that cost the most time

1. DC, AC and `stb` runs can converge to the zero-current state. Check VREF before reading any other result.
2. With a PMOS mirror the `R1 + Q2` branch goes to the non-inverting input. The reverse applies when the amplifier drives the resistors directly.
3. A fast supply ramp starts even a core without a startup circuit. Test a slow ramp and a brown-out dip.
4. Amplifier offset is multiplied by about 11 and dominates the error.
5. A PTAT trim that corrects a constant offset adds temperature drift.
6. The decks run at 1.0 to 1.2 V. Raise the supply for a 1.22 V core.

## Run a deck

```bash
python3 common/run_deck.py skills/bandgap/assets/tb/tb_bgr_temp_line.scs
python3 skills/bandgap/assets/tb/analyze_bandgap.py temp_line WORK/decks/tb_bgr_temp_line/assets/tb/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
