---
name: pll
description: >
  Design and verify phase-locked loops: integer-N charge-pump, fractional-N with a MASH 1-1-1 modulator, and
  all-digital with a TDC or bang-bang detector. Spectre decks, analyzers and Verilog-A models for loop stability,
  lock, band calibration, reference and fractional spurs, noise folding, supply rejection and jitter budget, and
  for the VCO, DCO, PFD, charge pump, divider and TDC alone. Use for loop-filter sizing, bandwidth or phase-noise
  questions, and when a PLL is slow to lock, noisy in band or spurious. For crystal or RC oscillators use oscillator.
---

# Phase-locked loops

Rules and process-independent decks for PLLs and their blocks. Device sizing for a given process is not covered.
Crystal and RC oscillators are in [`oscillator`](../oscillator/SKILL.md).

| Task | Read or run |
|---|---|
| Bandwidth, loop filter, reference spurs, settling | `references/integer-n-pll.md`, `assets/tb/int_n_pll/` |
| MASH noise, noise folding, integer-boundary spurs | `references/fractional-n-pll.md`, `assets/tb/frac_n_pll/` |
| Digital loop gains, TDC and DCO quantization, bang-bang loops | `references/adpll.md`, `assets/tb/adpll/`, `assets/tb/tdc_dco/` |
| Oscillator startup, tuning, band overlap, phase noise | `references/vco-and-dco.md`, `assets/tb/vco/` |
| PFD dead zone, pump matching and compliance, dividers | `references/pfd-cp-divider.md`, `assets/tb/pfd_cp/`, `assets/tb/divider/` |
| PSS and PNOISE setup, jitter integration, targets | `references/simulation-and-verification.md` |
| Behavioral blocks to build or replace a loop | `assets/va/` (pins and parameters are in each header) |

## Pitfalls that cost the most time

1. Folded fractional-N noise is invisible in period jitter and VCTRL ripple. Read the in-band spectrum.
2. The MASH phase swing is ±2 VCO periods. The −3 to +4 range is the divider modulus.
3. At 60 degrees phase margin, settling to 0.1% of a step takes about 17 to 19 divided by 2π times the bandwidth.
4. A dead zone or a non-monotonic code hides between coarse sweep points. Use 5 ps and single-LSB steps.
5. Phase noise in this skill is single-sideband. Integrating it to jitter needs the factor 2.
6. Spectre X with `+preset=cx` ignores the time step and accuracy settings of a deck unless `-preset_override` is given.

## Run a deck

```bash
python3 common/run_deck.py skills/pll/assets/tb/int_n_pll/tb_int_n_pll_lock.scs
python3 skills/pll/assets/tb/int_n_pll/analyze_int_n_pll.py lock WORK/decks/tb_int_n_pll_lock/assets/tb/int_n_pll/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
