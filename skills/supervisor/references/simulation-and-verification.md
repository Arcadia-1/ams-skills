# Supervisor verification

Decks, metrics and circuit interfaces are listed in the [suite READMEs](../assets/tb/README.md).

## POR and BOR

1. Detect release and assertion where `RSTB` crosses half of the supply at that moment. `RSTB` only rises to the present supply, so a fixed 0.9 V
   level misses the low BOR codes.
2. Take the last rising edge as the threshold and scan everything before it for glitches. A 380 mV bump at 0.45 V of supply also crosses half the supply and
   would be reported as the threshold.
3. During a dip a healthy output follows the supply down. Judge `RSTB/VDD`, not `RSTB`: near 1 means rejected, near 0 means asserted.
4. The release delay shifts the apparent threshold by slew rate times delay. Keep it below 5 mV when measuring thresholds: a 10 ms ramp for a 20 us delay.
5. Measure the supply current on the flat part of the waveform.

## Temperature sensor and thermal shutdown

1. The hysteresis deck sweeps temperature up and then down with `prevoppoint=yes`, so each sweep starts from the previous solution and stays on its branch.
   The trip points are resolved to the 0.25 degree step.
2. `CHOP` in the decks is a static level. The behavioral model returns the chopped average for `CHOP = 1`. In a transistor circuit a static level only selects one chopper phase and
   the offset changes sign instead of vanishing. Run both phases and average them for the residual offset, and use PSS with
   PNOISE for noise.
3. Noise is integrated from 1 Hz to 100 kHz. Change the band to that of the readout.

## Simulator setting

Spectre X with `+preset=cx` ignores `maxstep`, `errpreset` and the tolerances in a deck unless `-preset_override` is given. `common/run_deck.py` adds it.

## Checking the testbench itself

| Fault | Must report |
|---|---|
| `va_por_bor` with `fault_low_vdd_glitch=1` | `low_vdd_clamp_pass` false |
| `va_por_bor` with `tau_glitch=10n` | `immune_short` false |
| `va_temp_sensor_tsd` with `t_hys_c=0` | `hys_pass` false |
