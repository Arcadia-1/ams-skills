# Pierce crystal oscillator

Symbols: motional arm $R_m$, $L_m$, $C_m$; shunt $C_0$; pin capacitances $C_1$ at XI and $C_2$ at XO including strays; $C_L = C_1 C_2/(C_1 + C_2)$.
The decks default to a 24 MHz crystal: 7.33 mH, 6 fF, 40 Ω, $C_0$ = 2 pF, $C_1 = C_2$ = 16 pF, $Q$ = 27 600.

## Negative resistance and startup

Seen by the motional arm, with $C_0$ included and output conductance neglected:

$$R_{\text{neg}} = \frac{g_m C_1 C_2}{(g_m C_0)^2 + \omega^2\left[C_1 C_2 + C_0(C_1 + C_2)\right]^2}$$

- It has a maximum. Beyond $g_{m,\text{opt}} = \omega(C_1 + C_2 + C_1 C_2/C_0)$ more $g_m$ lowers the margin.
- $g_{m,\text{crit}} = 4\omega^2 R_m (C_0 + C_L)^2$ for equal pin capacitors. Doubling $C_L$ costs 3–4 times the current, so check the highest trim code.
- Require $R_{\text{neg}} \ge 5\,R_{m,\max}$ at the slow, hot, low-supply corner. Between 3 and 5 is marginal, below 3 is not acceptable.
- The envelope grows with $\tau = 2L_m/(R_{\text{neg}} - R_m)$. Startup from noise takes about 13 $\tau$. The default crystal with 360 Ω needs about 0.6 ms.
- For fast wake-up raise $g_m$ by 2–4 times during startup only.

## Drive level

The current through $C_0$ is driven by the full XI-to-XO swing, not by the XI swing alone:

$$I_{m,\text{pk}} = \omega\left[C_1 + C_0\left(1 + \frac{V_{XO}}{V_{XI}}\right)\right]V_{XI,\text{pk}} \approx \omega\,(C_1 + 2C_0)\,V_{XI,\text{pk}}, \qquad P = \tfrac12 I_{m,\text{pk}}^2 R_m$$

| XI swing, default crystal | Drive |
|---|---|
| 1.0 Vpp | 46 µW |
| 1.2 Vpp | 66 µW |
| 1.8 Vpp | 147 µW |

- Limits: about 100 µW for small MHz crystals, 1 µW for 32.768 kHz tuning forks. Use the data-sheet value.
- To reduce it, limit the core current or add a loop that regulates the amplitude. A series resistor at XO also works but lowers $R_{\text{neg}}$, so rerun the margin deck with it.

## Load capacitance and trim

$$\frac{\Delta f}{f_s} = \frac{C_m}{2(C_0 + C_L)}, \qquad \frac{1}{f_s}\frac{\partial f}{\partial C_L} = -\frac{C_m}{2(C_0 + C_L)^2}$$

- Typical slope is −10 to −35 ppm/pF at 24 MHz.
- These formulas hold in steady state, when compression has reduced $g_m$ until $R_{\text{neg}} = R_m$. An AC solution at the startup $g_m$ overstates the pull: 370 ppm against 177 ppm by harmonic balance for the example circuit, from 10 to 22 pF per pin.
- Keep the switch $Q$ of each trim unit at 30–50 or more.
- Count pad and ESD capacitance (0.5–1.5 pF per pin) in $C_1$ and $C_2$.

## Phase noise

- The resonator half-bandwidth $f_0/2Q$ is only about 430 Hz here, so most of the jitter comes from the flat floor. Raise the XI swing up to the drive limit, and lower the buffer noise.
- Close-in noise comes from flicker noise in the core. Use channels of 3–5 times the minimum length.
- Take the clock from XI through a dedicated buffer on a quiet supply. XI has less distortion than XO.

## Layout

- Coupling between XI and XO adds to $C_0$, and so lowers both the margin and the trim range. Put a grounded shield between the pads.
- If the core still has margin at the third overtone, a small series resistor at XO reduces it there first.
