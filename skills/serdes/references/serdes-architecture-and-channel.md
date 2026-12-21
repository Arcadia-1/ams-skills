# Link Partition, Channel and T-Coil

## Equalization partition

| Block | Removes | Cost |
|---|---|---|
| TX FFE | pre-cursor $h_{-1}$, part of $h_1$ | swing: $\sum\lvert w_k\rvert = 1$ |
| RX CTLE | smooth loss and the long ISI tail | amplifies high-frequency noise and crosstalk |
| RX DFE | post-cursors $h_1 \dots h_N$, no noise gain | 1-UI feedback loop, error propagation; cannot touch $h_{-1}$ |

Starting split for 15-30 dB loss at Nyquist: TX FFE cancels $h_{-1}$ plus 3-6 dB of $h_1$; the CTLE gives 6-14 dB of
peaking near $f_b/2$; the DFE takes the sharp residual $h_1 \dots h_3$ and reflections within its span.

## Channel metrics

- Mixed mode, input pair (1, 2), output pair (3, 4): $S_{DD21} = \frac{1}{2}(S_{31} - S_{32} - S_{41} + S_{42})$,
  $S_{DD11} = \frac{1}{2}(S_{11} - S_{12} - S_{21} + S_{22})$. Keep SDD11 below -10 to -15 dB up to Nyquist, which is
  half the symbol rate for both NRZ and PAM4.
- Single-bit response: send one isolated 1-UI bit and sample at the peak plus or minus whole UIs. The worst-case NRZ eye is
  $2(\lvert h_0\rvert - \sum_{k \ne 0}\lvert h_k\rvert)$. A negative value means the eye is closed. A single 1
  in an all-zero stream has twice the step, so scale by 0.5 to get cursors per +/-1 symbol.
- TDR through matched 100 ohm: $\rho = (V_{in} - V_{inc})/V_{inc}$ and $Z = 100(1+\rho)/(1-\rho)$. Read the plateau
  between the launch edge and the far-end reflection at two flight times.
- Sort eye traces by the bit that was sent. Sorting by the sign of the received waveform reports a small open eye
  (13 mV on the bundled 0.5 m channel) when the true eye is closed by 52 mV. The bundled analyzers use the sent bits.

## Channel models

- `mtline`: a bare `gdloss` term is not causal and gives ringing before the main pulse. Set `fgdloss` and `fgdloss1` with it,
  as in `channel_diff_lossy.scs`.
- `nport` with a Touchstone file: use `interp=bbspice passivity=fit_enforce`, which extracts the delay. On the bundled
  0.15 m file it fits with a mean relative error below 0.6 % and no passivity violation. `interp=rational` on the same
  file needed an order above 105, was not passive, missed the data by up to 0.27, and the DC solution failed.
- Include low-frequency points (0, 1, 2, 5, 10, 20, 50, 100 MHz) in the table. Without them the step from resistive DC to
  50 ohm gives `CMI-2839` discontinuity warnings.
- Causality check: $\lvert h_{-2}\rvert/h_0$ stays below 2 %. Real dispersion gives a small $h_{-1}$ but nothing before the
  flight time.

## Crosstalk

- NEXT enters after the channel loss and is not attenuated by it. It often dominates long-reach links.
- Drive aggressors with PRBS-9 on clocks a few percent off, so every phase alignment is visited.
- Compare against a victim with the same couplers and quiet aggressors. Otherwise the insertion loss of the connector is
  counted as crosstalk.

## AC-coupling baseline wander

With a capacitor $C_{ac}$ in each line, $\tau = (R_{src} + R_{rx})C_{ac} = 2Z_0C_{ac}$. A run of identical bits of length
$T$ droops by $V_0(1 - e^{-T/\tau})$, and the next bits lose that much margin against a 0 V threshold.

- Measure the wander as half the change of the differential capacitor voltage. The received plateau itself also contains
  the channel ISI tail and can be wrong by a factor of three on a lossy channel.
- Hold the generator at 0 V differential at `t = 0`. A static level precharges $C_{ac}$ in the DC solution and shifts the
  whole run. `va_prbs_gen` with `mode=3` does this.

## Bridged T-coil

For a load $C_L$ at the center tap and termination $R_L$, the input stays exactly $R_L$ at all frequencies when

$$L_1 = L_2 = \frac{C_L R_L^2}{4}\left(1 + \frac{1}{4\zeta^2}\right), \quad k = \frac{4\zeta^2 - 1}{4\zeta^2 + 1}, \quad C_B = \frac{C_L}{16\zeta^2}$$

| $\zeta$ | Response | $k$ | $L_1 = L_2$ | $C_B$ | Bandwidth vs. bare $R_L C_L$ | Step overshoot |
|---|---|---|---|---|---|---|
| 0.866 | linear phase | 0.500 | $0.333\,C_L R_L^2$ | $C_L/12$ | 2.72x | 0.4 % |
| 0.707 | maximally flat | 0.333 | $0.375\,C_L R_L^2$ | $C_L/8$ | 2.83x | 4.3 % |
| 0.58 | 0.5 dB peaking | 0.147 | $0.436\,C_L R_L^2$ | $0.186\,C_L$ | 2.73x | 10.7 % |

- Peaking does not buy bandwidth here: 2.83x is close to the maximum.
- The coupling is series-aiding: `L1 (IN MID)`, `L2 (MID OUT)`, positive `coupling`. With the sign flipped, S11 rises to
  -0.5 dB and the bandwidth gain falls to 1.55x.
- P/N mismatch in the ESD diodes, coil resistance or termination turns differential signal into common mode (SCD11, SCD21)
  and common-mode noise into differential error (SDC21). A good SDD11 does not show it, so check all four up to 20 GHz.
