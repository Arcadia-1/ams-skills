---
name: sar-adc
description: >
  SAR ADC design and verification: noise budgets, CDAC switching and redundancy, StrongARM and two-stage (Miyahara,
  double-tail) comparators, bootstrapped switches, asynchronous SAR logic, reference and input drive, time interleaving.
  Bundles Spectre decks with example circuits and analyzers (PSS and PNOISE noise, offset, kickback, Ron, DNL/INL,
  ENOB/SFDR FFT, two-tone, VREF droop, PSRR/CMRR, jitter), Verilog-A models and license-free ngspice suites. Use when
  sizing, simulating, reviewing or debugging a SAR ADC or one of its blocks, including low ENOB, missing codes,
  metastability or settling errors. For regulators use the ldo skill.
---

# SAR ADC

Measurement recipes, decision rules and runnable decks for SAR ADCs and their blocks. Everything is independent of the
process. Not covered: BER measurement, layout, other ADC types, and regulator design (`ldo` skill).

| Task | Read or run |
|---|---|
| Noise budget, reference, input drive, corners, metastability | `references/design-and-tradeoffs.md` |
| Capacitor array: switching, redundancy, size, extraction | `references/cdac.md`, `assets/tb/cdac/` |
| Comparator: polarity, noise, offset, kickback | `references/comparator.md`, `assets/tb/comparator/` |
| Sampling switch | `references/bootstrap_switch.md`, `assets/tb/bootstrap/` |
| Asynchronous logic, races, clock ring | `references/sar-logic.md`, `assets/tb/sar_logic/` |
| Connecting blocks; ADC returns wrong or only two codes | `references/integration.md` |
| Simulator settings, FFT setup, pass criteria, Maestro | `references/simulation-and-verification.md` |
| ENOB, DNL/INL, noise, jitter, interleaving of a full ADC | `assets/tb/adc_top/` |
| Behavioral models for a first loop | `assets/va/README.md` |
| No Spectre license | `assets/ngspice/README.md` |

## Pitfalls

1. Full scale is `2 Vref` peak-to-peak, so a full-scale differential sine has a peak of `Vref`, not `2 Vref`.
2. The P-side DAC switch follows the N-side comparator output. Check the loop sign before any FFT.
3. The PNOISE output is in V/sqrt(Hz). Square it before integrating.
4. Too low a `noisefmax` hides noise and makes a bad ADC look good.
5. An FFT does not show a conversion that finishes one sample late. Check the conversion time and undecided bits.
6. A DC sweep of a bootstrapped switch never charges its capacitor.

## Run a deck

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/adc_top/tb_sar_adc_fft.scs
python3 skills/sar-adc/assets/tb/adc_top/analyze_adc_top.py fft WORK/decks/tb_sar_adc_fft/assets/tb/adc_top/raw --m-bin 19
```

Each suite README gives the pin contract. Add `--dut my_block.scs --models my_corner.scs` for your own circuit.
