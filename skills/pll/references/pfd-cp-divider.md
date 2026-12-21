# PFD, charge pump and dividers

## PFD

- Reset pulse $t_{\text{rst}}$ of 60–150 ps, just above the pump turn-on time at the slow corner. Below about 30 ps the dead zone returns. Above 200–300 ps, pump noise and mismatch spurs grow.
- The highest usable reference is about $1/(2 t_{\text{rst}})$. Beyond that, edges arrive during reset and the detector can change sign.

## Charge pump

- Mismatch causes static offset and spurs in integer-N loops, and noise folding in fractional-N loops.
- Charge sharing: keep the current sources on and steer them to a replica node held at $V_{\text{ctrl}}$ by a unity-gain buffer. The bundled example pump works this way.
- Use cascodes or long channels, and switches at the source or in a steering pair rather than at the output.
- Check compliance over the whole tuning window, typically 0.2–0.8 $V_{\text{DD}}$.
- White noise scales with the on-time fraction: $S_I \approx 4kT\gamma(g_{m,\text{up}} + g_{m,\text{dn}})\,t_{\text{rst}}/T_{\text{ref}}$. A larger overdrive lowers it at the cost of compliance.

## Dividers

- CML above about 5–10 GHz or for small sine inputs, TSPC below that with rail-to-rail clocks.
- A chain of $K$ 2/3 cells divides by $2^K$ to $2^{K+1} - 1$. Extend the range before using it with a MASH modulator, which needs −3 to +4 around $N_{\text{int}}$.
- Retime the divider output with one flip-flop clocked by the VCO. This removes the jitter of the chain.

## Measurements

- Transfer curve: hold the output at 0.2, 0.5 and 0.8 $V_{\text{DD}}$, sweep the edge offset $\Delta t$ with two slightly detuned clocks and integrate the charge per cycle. $K_d = (1/2\pi)\,dQ/d\Delta t$.
- Dead zone: step $\Delta t$ by 5 ps or less near zero and look at every local slope. One slope across a 200 ps span passes a ±29 ps dead zone.
- Divider: compare the ratio cycle by cycle, not only on average, over at least 256 output cycles, at the lowest and highest input frequency.
- Pump and divider noise: driven `pss`, then `pnoise`; for the divider use sampled noise at the output crossing. The divider jitter $\sigma_t$ gives in-band $\mathcal{L} = 10\log_{10}[(2\pi f_{\text{out}}\sigma_t)^2/f_{\text{ref}}]$. No deck is bundled for either.
