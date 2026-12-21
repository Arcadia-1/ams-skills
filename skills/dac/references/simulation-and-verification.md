# DAC verification

Decks, metrics and circuit interfaces are listed in the [suite READMEs](../assets/tb/README.md).

## Pitfalls

1. Spectre writes points at 0 and at the stop time even with `strobeoutput=strobeonly`. They cause FFT leakage and false steps of -1 LSB. Filter with
   `extract_uniform_strobe()` from `common/psf_utils.py`, as the analyzers do.
2. `strobedelay` must be shorter than `strobeperiod`, otherwise Spectre stops with SPECTRE-16394. Drop warm-up cycles afterwards with `samples[-n_fft:]`.
3. Glitches last 50 to 150 ps. Bound `maxstep` to 5 ps or a quarter of the edge. Spectre X with `+preset=cx` ignores this and prints only a warning unless
   `-preset_override` is given. `common/run_deck.py` adds it.
4. One sample per clock after settling shows mismatch, compliance and static output resistance. It hides cell capacitance, glitches and clock jitter.
5. Taking eight samples per clock of the raw staircase folds its images back into the signal band. Put a third-order Butterworth filter at `0.65*fs` before sampling, as the frequency-sweep and jitter decks do.
6. Two tones at full scale clip the digital code. Keep each at or below -6.2 dBFS (`amp_fs <= 0.98`).
7. Coherent sampling: use an odd bin number with no factor in common with the FFT length, and include a bin near Nyquist. Use at least 1024 points for
   10 bits: with 256, quantization alone puts -80 dBc into the HD3 bin and made a DAC with -76 dBc read -85.
8. The jitter deck estimates SNR from 1024 random edges. Expect an error of about 0.3 dB.
9. Settling times are NaN when the output never enters the band inside the window. A drifting output shifts the final value they refer to.
10. Peak output voltage must stay below `v_comp_max_v` with all cells saturated. Check HD2 with 2 % load mismatch.

## What the decks do not show

- Yield. A single netlist gives one sample of the mismatch. Use Monte Carlo with enough runs for the yield you claim, see [sizing](dac-architectures-and-sizing.md).
