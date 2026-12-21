# Integer-N charge-pump PLL

Units: $K_{\text{VCO}}$ in Hz/V, $K_d = I_{\text{cp}}/2\pi$ in A/rad, $L(s) = K_d Z(s)\,2\pi K_{\text{VCO}}/(N s)$, $f_u$ = unity-gain frequency of $L$.

## Choosing the bandwidth

- Start where the in-band noise, referred to the output, crosses the free-running VCO noise.
- Keep $f_u \le f_{\text{ref}}/10$ at every corner, typically $f_{\text{ref}}/15$ to $f_{\text{ref}}/20$. MASH fractional-N loops need less: see `fractional-n-pll.md`.
- $K_{\text{VCO}}$ varies by ±30–50% over PVT and tuning. Require $\text{PM} \ge 45^\circ$ at the extremes of $K_{\text{VCO}}$, $I_{\text{cp}}$, $R$ and $C$.

## Passive loop filter ($R$, $C_1$, $C_2$)

$$Z(s) = \frac{1 + s R C_1}{s (C_1 + C_2)\left(1 + s R \frac{C_1 C_2}{C_1 + C_2}\right)}, \qquad \frac{\omega_{p2}}{\omega_z} = b = 1 + \frac{C_1}{C_2}$$

Phase margin peaks at $\omega_u = \sqrt{\omega_z \omega_{p2}}$. With $\gamma = \sqrt b = \tan(\text{PM}) + \sec(\text{PM})$:

$$R = \frac{N \omega_u}{I_{\text{cp}} K_{\text{VCO}}} \cdot \frac{b}{b-1}, \qquad C_1 = \frac{\gamma}{R\,\omega_u}, \qquad C_2 = \frac{C_1}{b - 1}$$

| PM | $\gamma$ | $b$ |
|---|---|---|
| 55° | 3.17 | 10.1 |
| 60° | 3.73 | 13.9 |
| 65° | 4.51 | 20.3 |

Check: $f_{\text{ref}}$ = 50 MHz, $N$ = 20, $I_{\text{cp}}$ = 100 µA, $K_{\text{VCO}}$ = 200 MHz/V, $f_u$ = 2 MHz and 60° give $R$ = 13.5 kΩ, $C_1$ = 22 pF, $C_2$ = 1.7 pF. The bundled integer-N decks use these values and measure 2.00 MHz and 60.0°.
The noise of $R$ at $f_u$ is about $10\log_{10}(4kTR\,K_{\text{VCO}}^2 / 2f_u^2)$ = −119 dBc/Hz there. To lower it, raise $I_{\text{cp}}$ and scale $R$ down.

A third pole ($R_3$, $C_3$) at 3–5 $\omega_{p2}$ costs 3–5° of phase margin but attenuates only 2–6 dB at $f_{\text{ref}}$ when $f_u$ is $f_{\text{ref}}/15$ to $f_{\text{ref}}/20$. Try values with `r3` and `c3` in the AC loop deck.

## Reference spurs

- Leakage: static offset $I_{\text{leak}} T_{\text{ref}}/I_{\text{cp}}$, and a first spur of

$$20\log_{10}\frac{I_{\text{leak}} K_{\text{VCO}}}{2\pi f_{\text{ref}}^2 C_2}\ \text{dBc}$$

- Current mismatch during the reset pulse: static offset $(\Delta I/I_{\text{cp}})\,t_{\text{rst}}$. Match the currents to 2–5%.
- From a measured ripple of peak amplitude $V_1$ at $f_{\text{ref}}$: $20\log_{10}(K_{\text{VCO}} V_1 / 2 f_{\text{ref}})$ dBc.

The spur deck (25 nA leakage, 2% mismatch) gives −74.6 dBc from the output FFT, −74.7 dBc from the ripple and −74.6 dBc from the leakage formula.

## Settling

After a frequency step, a 60° loop is slower than $\omega_u$ suggests, because its slowest closed-loop pole sits at $0.44\,\omega_u$.
Time until the frequency error last exceeds a fraction of the step, in units of $1/(2\pi f_u)$:

| Remaining error | Linear model | Lock deck, $f_u = f_{\text{ref}}/25$ |
|---|---|---|
| 10% | 5.7 | 7.6 |
| 1% | 11.3 | 12.8 |
| 0.1% | 16.6 | 18.6 |

Steps that push the phase error past one reference period slip cycles and take longer. Calibrate the VCO band to within a few percent first.
