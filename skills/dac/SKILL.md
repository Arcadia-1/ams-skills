---
name: dac
description: >
  Design and verify current-steering and R-2R DACs: segmentation, mismatch yield, output impedance, switch
  drivers, DEM. Spectre decks and analyzers for DNL/INL, SFDR, IMD3, glitch, settling, supply and jitter
  sensitivity, and compliance. Use for DAC sizing, linearity, spectral or glitch problems. For capacitive DACs in
  SAR ADCs use sar-adc.
---

# Current-steering and R-2R DACs

Rules and process-independent decks for 10-bit current-steering and 8-bit R-2R converters.
Capacitive DACs are in [`sar-adc`](../sar-adc/SKILL.md). Delta-sigma DACs are not covered.

| Task | Read or run |
|---|---|
| Segmentation, unit-cell area, INL yield, R-2R switches, jitter | `references/dac-architectures-and-sizing.md` |
| Output impedance and distortion, switch drivers, glitch, layout | `references/current-steering-and-dynamic.md` |
| FFT and strobe setup, pitfalls | `references/simulation-and-verification.md` |
| Current-steering decks and circuit interfaces | `assets/tb/current_steering/README.md` |
| R-2R decks, with a transistor-level example | `assets/tb/r2r/README.md` |
| Behavioral DACs | `assets/va/va_dac_cs_10b.va`, `assets/va/va_dac_cs_dem_10b.va`, `assets/va/va_dac_r2r_8b.va` |
| Code generators and clock jitter | `assets/va/va_dac_ramp_gen_10b.va`, `assets/va/va_dac_sine_gen_10b.va`, `assets/va/va_dac_clk_jitter.va` |

## Pitfalls that cost the most time

1. Segmentation improves DNL and glitch, not INL.
2. The cell-area formula needs a factor of 0.5 when the mismatch coefficients describe a device pair, as they usually do.
3. Glitches of 50 to 150 ps need a `maxstep` of 5 ps, and Spectre X honors it only with `-preset_override`.
4. Remove the extra points at the start and stop time before any FFT or DNL calculation.
5. One sample per clock hides cell capacitance, glitches and jitter. Eight samples need an anti-aliasing filter.
6. 200 Monte Carlo runs cannot prove a yield of 99.7 %.

## Run a deck

```bash
python3 common/run_deck.py skills/dac/assets/tb/current_steering/tb_dac_static_dnl_inl.scs
python3 skills/dac/assets/tb/current_steering/analyze_cs_dac.py static WORK/decks/tb_dac_static_dnl_inl/assets/tb/current_steering/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
