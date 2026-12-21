# Bandgap verification

Decks, metrics and circuit interfaces are listed in the [suite README](../assets/tb/README.md).

## Setup

- DC, AC, noise and `stb` runs can converge to the zero-current state and then report a clean but meaningless result. Check `VREF`
  first (`vref_dc_v` in the PSRR and `stb` results), and give the solver a `nodeset` on `VREF` or the mirror gate if it lands there.
- Decks default to a supply of 1.0 V (three-pin and `stb` decks) or 1.2 V (eight-pin decks), which suits a sub-1 V
  output. For a 1.22 V Kuijk or Brokaw core raise the supply parameters and the line-sweep limit.
- Spectre X with `+preset=cx` ignores `maxstep`, `errpreset` and the tolerances in a deck unless `-preset_override` is
  given. `common/run_deck.py` adds it.

## Checks

1. Temperature and line: box drift over -40 to 125 degrees. `vdd_min_1pct_v` is the lowest supply above which `VREF` stays within
   1 %. Look at `vref_max_over_line_sweep_v` too: near dropout the output can peak well above nominal.
2. Startup: `ss` at -40, `tt` at 27 and `ff` at 125 degrees. Require recovery from the dip to 0.35 V and a start on the 500 us ramp.
   `started_cleanly` compares the final value with `--vref-nom`.
3. Startup branch: below 10 nA in steady state, over an off-on-off-on cycle of `EN`.
4. Loop: insert the `iprobe` between amplifier output and mirror gate. Require `net_negative_feedback`, a DC gain of 45 to 60 dB, a phase margin of
   60 degrees and a gain margin of 10 dB in all corners.
5. Trim: all 32 codes, DNL and INL below 0.5 LSB, `trim_centers_3sigma`. Get sigma from mismatch Monte Carlo
   ([template](../../../common/tb/tb_mc_offset_template.scs)).
6. Load: source and sink 100 uA at DC, then a fast current pulse into the real capacitance. Settling to 0.5 % must fit the sampling budget of the load.
7. Bias currents: `IPTAT` slope near +3300 ppm per degree, `IZTC` below 100 ppm, compliance at or below 0.25 V, output resistance above 1 MOhm, supply rejection
   above 50 dB.
8. PSRR of at least 60 dB at low frequency, and noise integrated over the bandwidth of the circuit that uses the reference.

## Checking the testbench itself

`va_bgr_signoff.va` can inject faults. `startup_en=0` must give `recovered_after_dip` and `slow_ramp_started` false.
`fault_startup_leak=1` must give `startup_turnoff_pass` false. In `va_bgr_core.va`, `swap_pol=1` must give `net_negative_feedback` false.
