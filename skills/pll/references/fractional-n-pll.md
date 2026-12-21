# Fractional-N PLL with a MASH 1-1-1 modulator

## Facts to get right

- The divider modulus moves over $N_{\text{int}} - 3$ to $N_{\text{int}} + 4$. The accumulated phase error is the second difference of the last-stage error, so it stays within $\pm 2\,T_{\text{VCO}}$ of its mean.
- Quantization noise at the PLL output before loop filtering, as single-sideband $\mathcal{L}(f)$, for order $m$ = 3:

$$\mathcal{L}(f) = 10\log_{10}\left\{\frac{(2\pi)^2}{12 f_{\text{ref}}}\left[2\sin\frac{\pi f}{f_{\text{ref}}}\right]^{2(m-1)}\right\}$$

- It rises at 40 dB/dec. A second-order filter only flattens it, so use a third-order filter ($R_3$, $C_3$).
- Without noise cancellation keep the bandwidth at $f_{\text{ref}}/30$ to $f_{\text{ref}}/50$. DTC or DAC cancellation allows about $f_{\text{ref}}/15$.
- Seed the first accumulator with an odd value (`seed_lsb=1` in `va_mmd_mash111.va`) or add LSB dither. Fractions such as 1/4 or 1/8 otherwise fall into short cycles and give strong tones.

## Noise folding

Any kink in the PFD and charge-pump transfer at zero phase error, mainly Up/Down mismatch, folds the shaped noise into the loop bandwidth.
Expect 10–25 dB of extra in-band noise, which the loop filter cannot remove.

- Look for it in the in-band spectrum of the output edges. Period jitter does not show it: in the bundled example, 5% mismatch raises the 150 kHz to 1 MHz jitter from 0.51 ps to 3.4 ps, while period jitter stays at 0.57 ps.
- A static bleed current keeps the pump on one side of the kink. The offset must exceed $2\,T_{\text{VCO}}$ plus the reset pulse. It raises the reference spur and the pump noise.
- A unity-gain replica buffer on the unused pump branch removes charge sharing.
- A DTC reduces the phase swing to below $0.1\,T_{\text{VCO}}$ and relaxes both pump linearity and the filter.

## Integer-boundary spurs

For small $\alpha$, the tone at $\alpha f_{\text{ref}}$ lies inside the bandwidth and is not filtered. Test the worst case with $\alpha f_{\text{ref}} \approx 0.3 f_u$, real pump mismatch and VCO-to-reference coupling. The behavioral models have no such coupling, so a behavioral run is optimistic.

## Simulation window

A periodic pattern needs a window that holds whole repeats: 256 reference cycles for the default seeded 7-bit modulator. For wider modulators use at least ten periods of the lowest frequency you report.
