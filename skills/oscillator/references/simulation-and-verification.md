# Simulating and verifying oscillators

## Spectre X

`+preset=cx` ignores `maxstep`, `method`, `errpreset`, `reltol`, `vabstol` and `iabstol` in the deck unless `-preset_override` is given (warning SPECTRE-592 in the log). `common/run_deck.py` always passes it.
Without it a 24 MHz crystal oscillator is simulated with Gear-2 and steps longer than its period, and a healthy circuit decays to zero. `+aps` also honors the deck.

## Crystal oscillator

- Startup transient: use `method=traponly` and a step of at most $T_0/40$. Gear-2 damping competes with the negative resistance.
- Never set `ic=` on the motional inductor. $C_m$ is open at DC, so the current charges the internal node through `gmin` to hundreds of volts. Start with a short current pulse across the crystal instead.
- Scaling $Q$ down ($L_m/k$, $C_m k$) speeds up the transient and keeps $R_m$, motional current, drive level and swing. Multiply the startup time by $k$. The oscillation frequency shifts, so do not read it from this deck.
- Never scale $Q$ for phase noise: a factor 20 adds 26 dB. Harmonic balance converges on the full $Q$ in seconds:

```spectre
pss (XO 0) pss fund=f_est harms=15 errpreset=conservative flexbalance=yes oscic=lin
pnoise (XO 0) pnoise sweeptype=relative relharmnum=1 start=10 stop=1M dec=15 \
    pnoisemethod=fullspectrum noisetype=timeaverage noiseout=[pm]
```

- Keep $C_0$ in the negative-resistance test. Without it the margin reads 56% too high for $C_0$ = 2 pF and $C_L$ = 8 pF, and the drop at high $g_m$ disappears.
- Take the margin from the AC run and the frequency from `pss`, at every trim code. AC gives the wrong pull.
- Read the drive level only after the envelope has settled.
- Behavioral amplifier models for `pss` must be smooth and without hidden states: no `@(cross)`, `idtmod` or stored variables.

## RC oscillator

- A transistor circuit shows jitter only with transient noise. The jitter deck sets `noisefmax`; keep it above the comparator bandwidth. Without it the deck reports almost no jitter and passes.
- Use at least 400 settled cycles. The rms value then has about 3.5% statistical error.
- The behavioral example has its own jitter parameter, so its result only checks the analyzer.

## Targets

| Check | Target |
|---|---|
| Startup margin at the highest load capacitance | At least 5 |
| Crystal drive | Below the data-sheet limit, 100 µW by default |
| Trim | Monotonic at every code tested |
| Crystal jitter, 1 kHz to 1 MHz | Below 100 fs |
| RC oscillator over −40 to 125 °C | 50 ppm/°C or better with a compensated resistor |
| RC oscillator supply sensitivity | Below 1 %/V with a regulator or delay cancellation |
| RC oscillator duty cycle | 50 ± 2% |
| RC oscillator period jitter | 80 ps rms by default at 16 MHz; set your own limit |
