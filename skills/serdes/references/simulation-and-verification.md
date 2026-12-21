# Simulation and Verification

`python3 common/run_deck.py DECK` stages the example circuit and runs Spectre X with `+preset=cx -preset_override`.
The [testbench index](../assets/tb/README.md) lists the suites; each suite README gives the pins and the analyzer command.

## Preset choice

| Preset | Use |
|---|---|
| `cx` | default for these decks: S-parameters, cursors, slicer timing, final results |
| `ax` | faster iteration on long CDR, transient-noise and adaptation runs; confirm the last point with `cx` |
| `mx`, `lx`, `vx` | large mixed-signal or extracted tops only; compare one eye against `cx` before trusting them |

## Settings that change the answer

1. A plain `+preset=cx` run ignores `maxstep`, `errpreset`, `method`, `reltol`, `vabstol` and `iabstol` from the deck and says so
   only in warning SPECTRE-592. Measured on a 20 ns sine run: 104 time points with or without `maxstep=5p`, because the
   step limit became stop/100. `-preset_override` makes the deck values count.
2. Without that option, `strobeperiod` still forces solved time points. In the same test `strobeperiod=10p` cut the waveform error
   from 1.2 mV to 0.02 mV.
3. `+mt=1` or `+mt=2` is fastest for decks this small. Use more threads only for transistor-level tops.
4. Channel models: set `fgdloss` and `fgdloss1` with `gdloss` in `mtline`, and use `interp=bbspice passivity=fit_enforce` in `nport`.
   Reasons and numbers are in [the channel reference](serdes-architecture-and-channel.md).
5. In a transient sine source the phase parameter is `sinephase`. `phase` applies to AC only.
6. Transient noise needs `noisefmax` (and `noiseseed` for a repeatable run) on the `tran` line. `noiseruns` is not a `tran`
   parameter in Spectre 24.1: it is ignored with warning SFE-106.
7. `strobeoutput=strobeonly` still writes the points at 0 and at the stop time. Pass traces through `extract_uniform_strobe()` and
   keep `strobedelay` below `strobeperiod`.

## What an error count proves

- Zero errors in N bits bounds the BER near 3/N at 95 % confidence. The link decks check 130-360 bits (bound 8e-3 to 2e-2)
  and the CDR decks 800-4000 (bound 0.7e-3 to 4e-3). The analyzers print this as `ber_upper_95pct`.
- The decks have no noise unless you add it, so a longer run of the same PRBS adds no evidence. Cover one full pattern, then
  take the BER estimate from the eye opening at the clock edge divided by the measured noise.
- PRBS-7 is enough for block checks. Finish equalizers and adaptation on PRBS-9 or longer: long runs expose tail ISI and wander.

## Pass criteria

| Check | Limit |
|---|---|
| Channel causality `pre2_cursor_ratio_pct` | below 2 % |
| Baseline wander against RC theory `rel_err_pct` | below 5 % |
| T-coil, ideal Butterworth network | bandwidth 2.83x, S11 near -125 dB to 20 GHz |
| TX and RX SDD11 to Nyquist | below -12 dB, or the standard's mask |
| CTLE `noise_last_octave_pct` | below 1 % |
| Offset calibration `residual_lsb` | at most 1, with `converged` true |
| Slicer noise run | `valid` true; both fractions of ones between 0.05 and 0.95 |
| Eyes | `eye_height_at_clk_mv` above offset plus $7\sigma$ noise, not just `eye_open` |
| Adaptation | all DONE flags, `at_clamp` false, tap error within a few update steps |
| CDR | `jtol_screen_all_pass`, `ppm_err_pct` below 5 %, at least two wraps |
| PAM4 TX `rlm` | 0.95 or more, FFE off |

## Fault checks

A harness that never fails proves nothing. Before trusting a pass, break the circuit once and confirm the analyzer reports it:

- PAM4 `rlm_err` above 0.05, or a wrong DFE `VREF`
- CDR `ppm_offset` or jitter amplitude beyond the slew limit
- TX skew or clipping, an undersized coupling capacitor, or CTLE swing past P1dB
- the T-coil coupling sign, which should drop the bandwidth gain from 2.83x to 1.55x
