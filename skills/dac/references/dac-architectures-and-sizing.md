# DAC sizing rules

## Segmentation

- With `M` thermometer and `B` binary bits the worst DNL sigma is `sqrt(2^(B+1) - 1)` unit sigmas, against `sqrt(2^N - 1)` for a binary DAC.
- The variance and the worst glitch therefore fall by `2^(M-1)`, not `2^M`: 33 times for 6+4 bits.
- Segmentation does not improve INL. Mid-scale INL still sums all unit sources.
- Usual split: 5 to 7 thermometer bits for 10 to 14 bits.

## Unit-source matching

- `sigma(I)/I <= INL / (C * sqrt(2^(N-1)))` with `C` = 2.0, 2.6 or 3.0 for a target of 95, 99 or 99.7 %. For 10 bits, 0.5 LSB and `C = 3` this is 0.73 %.
- State the INL definition. In a Monte Carlo of 20000 random 10-bit DACs, 0.73 % gave a yield of 99.97 % with end-point INL, which the analyzers report, and only 94 % against an absolute line.
- Gate area per cell: `WL >= 0.5 * (Ab^2 + 4*Avt^2/Vov^2) / (sigma(I)/I)^2`. The factor 0.5 is there because `Avt` and `Ab` describe the difference of two
  devices and `sigma(I)/I` a single one.
- 200 Monte Carlo runs without a failure prove a yield of only 98.5 % at 95 % confidence. 99.7 % needs about 1000.

## R-2R ladders

- Voltage mode: every leg needs the same total resistance, so use equal switches, include the terminating leg, and subtract the on-resistance from `2R`. Without compensation
  the on-resistance must stay far below `2R/2^N`, which is `R/512` for 10 bits.
- Current mode into a virtual ground: scale the switches with the leg current so that all drop the same voltage.

## System limits

- Zero-order hold loses 3.92 dB at half the sampling rate.
- Jitter: `SNR = -20*log10(2*pi*f*sigma)`. 70 dB at 100 MHz needs 0.50 ps rms.
