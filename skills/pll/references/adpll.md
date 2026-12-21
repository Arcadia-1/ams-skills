# All-digital PLL

## Mapping the loop to digital gains

Divider plus TDC loop, PI filter $\alpha + \beta/(1 - z^{-1})$ clocked at $f_{\text{ref}}$, TDC step $t_{\text{res}}$, DCO gain $K_{\text{DCO}}$ in Hz/LSB:

$$\alpha \approx \frac{N f_{\text{ref}}\, t_{\text{res}}\, \omega_u}{K_{\text{DCO}}}, \qquad \beta = \alpha\,\frac{\omega_z}{f_{\text{ref}}}, \qquad \text{PM} \approx \arctan\frac{\omega_u}{\omega_z} - 360^\circ D\,\frac{f_u}{f_{\text{ref}}}$$

- $\omega_u/\omega_z$ = 4–8 gives 76–83° before latency. $D$ counts the pipeline delay in reference cycles plus about half a cycle for the DCO hold. Aim for 60–70° after subtracting it.
- Keep $f_u \le f_{\text{ref}}/15$ for this approximation.
- Gear shifting: acquire with 4–8 times larger $(\alpha, \beta)$, then switch once the error stays below a threshold.
- The TDC range must cover the phase error of acquisition. A saturated TDC slews the loop through $\beta$ alone: with a ±630 ps range the bundled example took 5 µs to lock and overshot; with ±10 ns it took 1.0 µs.

## Quantization noise

TDC, in-band at the output (single-sideband $\mathcal{L}$):

$$10\log_{10}\left[\frac{(2\pi)^2}{12}\left(\frac{t_{\text{res}}}{T_{\text{out}}}\right)^2\frac{1}{f_{\text{ref}}}\right]$$

At 2.4 GHz with a 50 MHz reference this is −98 dBc/Hz for 20 ps and −110 dBc/Hz for 5 ps.

DCO step $\Delta f_{\text{res}}$ held at an update rate $f_s$, without dither:

$$10\log_{10}\left[\frac{1}{12}\left(\frac{\Delta f_{\text{res}}}{\Delta f}\right)^2\frac{1}{f_s}\,\text{sinc}^2\frac{\Delta f}{f_s}\right]$$

At $f_s$ = 50 MHz and 1 MHz offset this is −128 dBc/Hz for 10 kHz steps but −114 dBc/Hz for 50 kHz. For coarser steps dither the tracking LSBs with a modulator at $f_{\text{out}}/8$ to $f_{\text{out}}/4$.

## Bang-bang loops

- The detector gain depends on the jitter it sees: $K = \sqrt{2/\pi}/\sigma_t$. Set the bandwidth with the expected $\sigma_t$, not a fixed gain.
- Reduce $\alpha$ until the limit cycle stays within ±1–2 LSB of the tuning word, then check a frequency step for slope overload.

## Limits for the blocks

- TDC over PVT: DNL below 0.5 LSB, INL below 1 LSB, no missing codes. Sweep in steps of a tenth of the TDC step or finer; a sweep at one point per code hides DNL.
- DCO: monotonic in single-LSB steps across every bank carry. A coarse sweep does not prove it.
