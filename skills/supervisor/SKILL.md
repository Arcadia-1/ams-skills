---
name: supervisor
description: >
  Design and verify power-on reset, brown-out reset, on-chip temperature sensors and thermal shutdown. Spectre X
  decks, analyzers and fault-injection models for thresholds, hysteresis, ramp rates, glitch immunity, sensor
  trim, chopping and trip points. Use for reset chatter, false trips, sensor accuracy or thermal shutdown work.
---

# Reset supervisors, temperature sensors and thermal shutdown

Rules and process-independent decks for POR, programmable BOR, ratiometric temperature sensors and thermal shutdown.
The voltage reference itself is in [`bandgap`](../bandgap/SKILL.md).

| Task | Read or run |
|---|---|
| Thresholds, hysteresis, low-supply glitches, deglitching, release delay | `references/por-bor-design.md` |
| Sensor accuracy, trim, offset, noise, shutdown trip point | `references/temperature-sensor-and-tsd.md` |
| How to measure, and how to check the testbench | `references/simulation-and-verification.md` |
| POR and BOR decks and circuit interface | `assets/tb/por_bor/README.md` |
| Temperature sensor and shutdown decks | `assets/tb/temp_sensor/README.md` |
| Behavioral POR/BOR with fault switches | `assets/va/va_por_bor.va` |
| Behavioral sensor and shutdown | `assets/va/va_temp_sensor_tsd.va` |

## Pitfalls that cost the most time

1. Hysteresis smaller than the supply drop at reset release makes the system chatter.
2. Compare `RSTB` with half of the present supply, not with a fixed level.
3. Look for a reset glitch below 0.5 V of supply, where no pull-down conducts.
4. A gain trim at one temperature does not remove process spread from a ratiometric sensor. Trim the `VBE` bias current.
5. A static `CHOP` level tests the behavioral model only. A real chopper needs both phases, and PSS with PNOISE for noise.
6. Measure nanoampere supply current on a flat supply, never on a ramp.

## Run a deck

```bash
python3 common/run_deck.py skills/supervisor/assets/tb/por_bor/tb_por_thresholds_hys.scs
python3 skills/supervisor/assets/tb/por_bor/analyze_por_bor.py thresholds WORK/decks/tb_por_thresholds_hys/assets/tb/por_bor/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
