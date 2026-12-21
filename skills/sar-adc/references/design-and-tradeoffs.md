# Budgets, Reference, Input and Margins

## Amplitude convention

`Vref = VREFP - VREFN`. Differential full scale is `Vfs = 2 Vref` peak-to-peak and `1 LSB = 2 Vref / 2^N`.
A full-scale differential sine has a peak of `Vref`, which is `Vref/2` on each side. Mixing up peak and
peak-to-peak overdrives the ADC by 6 dB.

Top-plate parasitic `Cp` attenuates the DAC steps but not the sampled input, so the ADC clips early:
usable full scale is `2 Vref * Ctot / (Ctot + Cp)`. Measure it with the ramp deck before any FFT.

## Noise cost relative to quantization

Total input noise power is `LSB^2/12 + 2kT/C + sigma_cmp^2 + (2 pi fin sigma_t A)^2 / 2`, with `C` per side.
What one added Gaussian noise source costs an otherwise ideal converter:

| Noise (LSB rms) | SNR loss | ENOB loss |
|---|---|---|
| 0.10 | 0.5 dB | 0.08 bit |
| 0.15 | 1.0 dB | 0.17 bit |
| 0.20 | 1.7 dB | 0.28 bit |
| 0.25 | 2.4 dB | 0.40 bit |
| 0.29 (equal to quantization) | 3.0 dB | 0.50 bit |
| 0.40 | 4.7 dB | 0.77 bit |

Combine sources as a sum of squares before reading the table. The jitter ceiling is `-20 log10(2 pi fin sigma_t)`.

## Reference and supply

- Reference charge depends on the code, so a weak reference gives HD3 and ENOB loss, not only a gain error.
  Judge it by the codes, not by the droop alone.
- Reference and supply noise is sampled at every bit decision and folds into `0..fs/2`. Integrate it over the
  full bandwidth of the reference path, not up to `fs/2`. Ripple above `fs/2` aliases in the same way.
- Rejection needed for a ripple of peak `Vr` to stay below 0.5 LSB: `20 log10(Vr / 0.5 LSB)`. Example:
  25 mV peak, 10 bits and `Vref = 0.9 V` need 29 dB; 12 bits need 41 dB.
- Bond-wire inductance and on-chip decoupling ring. Include both in the reference model.
- Regulator loops, dropout and output impedance belong to the `ldo` skill.

## Input path

At the start of tracking, the array still holds the last residue and kicks the driver. Judge the error at the end of
tracking against an unloaded copy of the same driver, and remove the part at `fin`: that part is gain error and RC lag,
only the rest distorts. The input-driver deck does both.

## Corners and mismatch

- `ss` or `ff` corners that already contain local mismatch count it twice when combined with local Monte Carlo.
  Use global-only corners (often named `ssg` / `ffg`) with local Monte Carlo.
- Extracted RC commonly slows the async loop by 10 to 25 %. Reserve this from the start.

## Metastability and BER

- The error rate falls as `exp(-t_avail / tau)`. Take `tau` from the comparator PSS deck.
- No bundled deck measures BER. The offset deck measures offset and memory only, and `va_cmp_dynamic` clamps its
  delay at `v_meta`, so it always decides. A clean behavioral run says nothing about BER.
- Detection circuits on the latch nodes add capacitance, raise `tau` and can make BER worse.
- At 1 GS/s a BER of 1e-12 is one error every 17 minutes. Set the target from the allowed time between errors.
