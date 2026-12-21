# TX Drivers and FFE

## CML or VML/SST

| | CML | VML / SST |
|---|---|---|
| Static current for the same swing into 100 ohm | $V_{pp,diff}/R_L$ with $R_L = 50$ ohm | $V_{pp,diff}/(4R_L)$, four times less |
| Supply | 1.0-1.2 V or more: tail, pair and load drop | 0.8-1.0 V; swing scales with the supply |
| SDD11 | set by the load resistors, good without calibration | $R_{on} + R_{series}$ needs PVT calibration to stay below -12 dB |
| Supply noise | tail current isolates the differential output | poor; use a quiet LDO (see [ldo](../../ldo/SKILL.md)) |
| FFE | tail current DAC, fine tap steps | 24-64 parallel slices, coarse tap steps |

## FFE rules

- Total current or slice count is fixed, so $\lvert w_{-1}\rvert + \lvert w_0\rvert + \lvert w_1\rvert + \lvert w_2\rvert = 1$.
- De-emphasis for two taps: $20\log_{10}(1 - 2\lvert w_1\rvert)$. $w_1 = -0.25$ gives -6.0 dB at DC, half the low-frequency swing.
- First guess: $w_{-1} \approx -(h_{-1}/h_0)w_0$ and $w_1 \approx -(h_1/h_0)w_0$, from the single-bit response.
- More than 8-10 dB of de-emphasis shrinks $h_0$ against receiver noise and offset. Move the rest to the CTLE and DFE.

## Output checks

- Return loss: $\lvert S_{DD11}\rvert < -12$ dB at Nyquist needs $C_{tot} \le 1/(4\pi f_{Nyq} Z_0)$, about 320 fF at 5 GHz and
  115 fF at 14 GHz. Above that, use a T-coil.
- DC termination: sweep the output over the full swing and report $dV/dI$ against 50 ohm. A match at one bias point
  does not cover an SST driver.
- Edges: 20-80 % rise time at most 0.25-0.35 UI, duty-cycle error below 1-2 % of a UI.
- P/N skew of a few ps turns every edge into a common-mode spike. Report the skew with AC common-mode RMS and peak-to-peak.
- SNDR (IEEE 802.3 clauses 93 and 120): fit the waveform to the known PRBS bits with a linear pulse $p(k)$, then
  $\text{SNDR} = 10\log_{10}(p_{max}^2/(\sigma_e^2 + \sigma_n^2))$. Typical limits are 27-32.5 dB. The bundled deck has no noise
  source, so it returns the distortion part only; add the measured output noise $\sigma_n$.
- Output compression with FFE on distorts the peak levels first, so run SNDR with the real tap weights.
