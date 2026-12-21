# CTLE, VGA and Offset Calibration

## CTLE

For a pair with load $R_D$, $C_P$ and degeneration $R_S \parallel C_S$ between the sources:

$$A_{DC} = \frac{g_m R_D}{1 + g_m R_S/2}, \quad \omega_z = \frac{1}{R_S C_S}, \quad \omega_{p1} = \left(1 + \frac{g_m R_S}{2}\right)\omega_z, \quad \omega_{p2} = \frac{1}{R_D C_P}$$

- Peaking is at most $1 + g_m R_S/2$, reached only when $\omega_{p2} \gg \omega_{p1}$. Put $\omega_{p1}$ near $f_b/2$ and
  $\omega_{p2}$ at 1.5-2 times $\omega_{p1}$ or higher; add shunt peaking when $C_P$ limits it.
- 6-12 dB per stage. Above 15 dB cascade two or three moderate stages.
- Too much peaking gives $h_1 < 0$ and amplifies noise and crosstalk. Check the combined channel and CTLE response:
  no gain above the DC value.
- Keep the VGA bandwidth at $0.7 f_b$ or more. Aim for 300-600 mVpp differential at the slicer.

## Noise and linearity

- Integrate output noise far past the last pole. The deck stops at 1 THz and the analyzer reports the share of the last
  octave, which should be below 1 %. Stopping at 20 GHz misses 20 % of the RMS noise of the bundled CTLE.
- Noise limit at the slicer: half the eye height divided by $\sigma_n$ must reach $Q = 7.03$ for BER 1e-12.
- P1dB and HD3: coherent tone, whole number of cycles, strobed samples after settling, tight tolerances. PAM4 needs the
  outer levels well below P1dB, or the CTLE spoils the level spacing that the TX delivered.
- Nonlinearity also breaks superposition, so cursors from a small single-bit response no longer predict the large-swing eye.
- Supply rejection gets worse with peaking when the coupling enters before the CTLE. Report PSRR at Nyquist, not only at DC.

## Offset calibration

- 10-20 dB of DC gain turns 5 mV of input offset into 16-50 mV at the slicer.
- Loop: short the inputs, slice the output with a slow clock, take a majority vote (4-8 samples), step a signed offset DAC
  until the vote flips. Cover at least 4 sigma of Monte Carlo offset.
- The loop stops one step after the crossing, so the residual can reach 1 LSB at the output. Size the LSB for that.
- DONE alone is not a pass. A code at the end of its range with DONE low means the offset exceeded the range.
