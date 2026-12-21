# RC relaxation oscillator

For a dual-capacitor oscillator whose threshold and charging current share one reference:

$$T_{\text{half}} = \alpha R C + t_{\text{cmp}}(T, V_{DD})$$

The reference cancels. What remains is the drift of $RC$, the comparator delay, and the comparator offset, which adds a fraction $V_{\text{os}}/V_{\text{th}}$.

## Temperature and supply

- A series pair of resistors with opposite temperature coefficients cancels the first order when $R_p/R_n = -(TC_n + TC_C)/(TC_p + TC_C)$.
- The curvature left over gives about 0.4–0.8% from −40 to 125 °C, or 25–50 ppm/°C by the box method.
- Comparator delay is often the largest error. At 16 MHz a 2 ns delay is 6.4% of the period. It varies about as $V_{DD}^{-1}$ to $V_{DD}^{-1.5}$ and +2000 to 3000 ppm/°C, so without cancellation ±10% supply moves the frequency by about ±0.8% and temperature by about 2.5%.
- Cancel the delay with a threshold that is lowered by the overshoot, or with a loop that holds the average voltage on $R$ at the reference; the second also removes offset. A local regulator helps with either.
- Typical accuracy after trim: 3–8% for a single-capacitor oscillator, 0.5–2% for a dual-capacitor one with delay cancellation.

## Trim

- $RC$ spreads by ±15–20%. Five bits cover ±18% at 1.2% per LSB. For better than 0.5% use 6–8 bits.
- Trimming the conductance gives steps that are linear in frequency. Trimming the capacitance gives steps linear in period, so the largest frequency step is at the fast end.
- Check monotonicity one LSB at a time across the carries (7–8, 15–16, 23–24). A coarse sweep does not prove it.

## Startup

The oscillator settles as fast as its bias, usually within 3–10 cycles. The first cycle can be 5–15% long. Block the clock for 4–8 cycles after enable. Shutdown current should be below 100 nA.

## Jitter and duty cycle

- White noise $\sigma_v$ at the comparator input gives period jitter $\sigma_T = (T/\sqrt2)(\sigma_v/V_{\text{th}})$. Halving it costs four times the power.
- The ratio of cycle-to-cycle to period jitter identifies the source:

| Ratio | Cause |
|---|---|
| 1.41 | White noise that accumulates from cycle to cycle |
| Well below 1.41 | Flicker noise, supply ripple, or a run that has not settled |
| Above 1.41, up to 1.73 | Noise that does not accumulate: output buffer, or time-step error of the simulation |

- Mismatch between the two half-cycles does not change this ratio, because every period contains both halves. It shows as duty-cycle error: about $\tfrac14\,\Delta C/C + \tfrac14\,\Delta V_{\text{os}}/V_{\text{th}}$.
