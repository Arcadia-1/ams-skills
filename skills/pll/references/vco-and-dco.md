# VCO and DCO

## Design rules

- Startup of an LC core: $g_{m,\text{eff}} R_p \ge 2.5$–3.5 at the slow, hot, low-supply corner.
- Current-limited differential amplitude (peak): $(2/\pi) I_{\text{tail}} R_p$ for an NMOS-only pair, $(4/\pi) I_{\text{tail}} R_p$ for a complementary pair.
- Tail noise near $2f_0$ converts to phase noise. Filter the tail with a $2f_0$ tank or a large capacitor.
- Balanced rise and fall slopes lower the $1/f^3$ corner.
- Keep the fine $K_{\text{VCO}}$ small: filter noise, supply noise and spurs all scale with it. Cover PVT with a switched-capacitor bank.
- Adjacent bands must overlap by at least 20% of the band step at every corner. This is the limit the cap-bank analyzer applies.
- DCO banks: binary for PVT, thermometer for acquisition and tracking. $\Delta f = -\tfrac12 f_0\,\Delta C/C_{\text{tot}}$.
- Ring oscillators need a dedicated regulator. Use $\Delta f/\Delta V_{\text{DD}}$ at ±5% supply to set its PSRR.

Typical figures of merit at 1 MHz offset: 185–192 dBc/Hz for LC, 155–165 dBc/Hz for ring oscillators. A result outside these ranges usually points to a setup error.

$$\text{FoM} = -\mathcal{L}(\Delta f) + 20\log_{10}\frac{f_0}{\Delta f} - 10\log_{10}\frac{P_{\text{DC}}}{1\text{ mW}}$$

The PSS and PNOISE setup is in `simulation-and-verification.md`.
