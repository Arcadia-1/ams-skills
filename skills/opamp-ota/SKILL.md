---
name: opamp-ota
description: >
  Size, simulate and sign off op amps and OTAs: 5T, cascode, two-stage Miller, and fully differential with CMFB.
  Spectre X decks and analyzers for stability (DM and CM), CMRR/PSRR, noise, offset, ICMR, swing, Zout, gm,
  settling, THD, supply ramps and switched-capacitor stages, plus ngspice suites that need no license. Use for
  amplifier sizing, compensation, CMFB or amplifier testbench work.
---

# Op amps and OTAs

Sizing rules, measurement recipes and process-independent decks for single-ended and fully differential amplifiers.
Comparators are in [`sar-adc`](../sar-adc/SKILL.md) and LDO loops in [`ldo`](../ldo/SKILL.md).

| Task | Read or run |
|---|---|
| Compensation, slew, settling, noise budget | `references/ota-topologies-and-sizing.md` |
| CMFB design, both loops of a differential OTA | `references/fully-diff-and-cmfb.md` |
| How to measure something, or a result looks wrong | `references/simulation-and-verification.md` |
| Single-ended decks and circuit interface | `assets/tb/single_ended/README.md` |
| Fully differential and switched-capacitor decks | `assets/tb/fully_diff/README.md` |
| Transistor-level 5T OTA or Miller op amp without a license | `assets/ngspice/README.md` |
| Behavioral amplifiers | `assets/va/va_ota_2stage.va`, `assets/va/va_ota_fd_cmfb.va` |

## Pitfalls that cost the most time

1. Measure loop gain with `stb`, not by breaking the loop with a large inductor and capacitor.
2. A 1 GOhm servo is fine for CMRR and PSRR but wrong for noise with thin-oxide inputs. Use a noiseless 10 MOhm path.
3. A four-resistor CMRR bridge reads about `gm*R` on a high-impedance OTA, not the CMRR.
4. A symmetric differential netlist has no offset, no HD2 and unlimited CMRR. Add skew or Monte Carlo.
5. Check the CMFB loop as well as the differential loop.
6. Spectre X with `+preset=cx` ignores the accuracy settings of a deck unless `-preset_override` is given.

## Run a deck

```bash
python3 common/run_deck.py skills/opamp-ota/assets/tb/single_ended/tb_ota_stb_ac.scs
python3 skills/opamp-ota/assets/tb/single_ended/analyze_ota.py stb WORK/decks/tb_ota_stb_ac/assets/tb/single_ended/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
