# Simulating and verifying a PLL

## Order of work

1. Phase-domain `stb` and `ac` for the loop, then a behavioral lock transient.
2. Each transistor block alone: VCO by `pss` and `pnoise`; pump, divider and TDC by transient and `dc`.
3. Put the block noise into the phase-domain noise deck. Do not extract phase noise from a closed-loop transistor transient.
4. Replace one behavioral block at a time in the closed loop: the pump for spurs and folding, the VCO for startup and tuning.
5. For the full transistor lock, start VCTRL or the tuning word near its final value. This saves 5–10 times the run time.

## Spectre X

`+preset=cx` ignores `maxstep`, `method`, `errpreset`, `reltol`, `vabstol` and `iabstol` in the deck unless `-preset_override` is given (warning SPECTRE-592 in the log). `common/run_deck.py` always passes it.

## Free-running oscillator

```spectre
pss (OUTP OUTN) pss fund=f_est harms=20 errpreset=conservative tstab=t_stab autotstab=yes
pnoise (OUTP OUTN) pnoise sweeptype=relative relharmnum=1 start=1k stop=100M dec=20 \
    pnoisemethod=fullspectrum noisetype=timeaverage noiseout=[pm]
```

- The node pair on `pss` is what makes the analysis autonomous. In ADE, check the generated `input.scs` for it and for `noiseout=[pm]`.
- `pnoisemethod=fullspectrum` needs a Spectre X preset or `+aps`. Otherwise Spectre stops with SPCRTRF-15412.
- A symmetric LC core can stay at its unstable DC point. Kick it with a short current pulse that ends before `tstab` does.
- `tstab`: 20–100 cycles for an LC oscillator, 5–15 for a ring. For crystal oscillators use harmonic balance: see the `oscillator` skill.
- The `pm` output is single-sideband noise in V/√Hz rms, and `pss.fd.pss` gives the peak carrier. So $\mathcal{L} = 20\log_{10}[\text{out}/(V_{\text{pk}}/\sqrt2)]$. Dividing by $V_{\text{pk}}$ is 3 dB wrong.

## Phase noise to jitter

$$\sigma_\phi = \sqrt{2\int_{f_1}^{f_2} 10^{\mathcal{L}(f)/10}\,df}, \qquad \sigma_t = \frac{\sigma_\phi}{2\pi f_{\text{out}}}$$

- State the band. All $\mathcal{L}$ formulas in this skill are single-sideband, so the factor 2 applies to them.
- Check: −40 dBc total phase noise power at 2.4 GHz is 0.01 rad, or 663 fs.
- Period jitter weights the noise by $4\sin^2(\pi f T_0)$ and hides in-band noise. Use integrated jitter for clocks and LOs.

## Transient pitfalls

- A lock transient without transient noise shows only deterministic jitter. The analyzers name it so.
- For ripple, spurs or jitter use `errpreset=conservative` and a step of at most $T_{\text{VCO}}/20$.
- Keep `strobedelay` below `strobeperiod` (SPECTRE-16394), and drop the off-grid first and last points with `extract_uniform_strobe` in `common/psf_utils.py`.
- A Verilog-A node that carries hertz trips the 1 GV limit (SPECTRE-16384). `va_phase_err_mon.va` therefore outputs gigahertz.

## Targets

| Check | Target |
|---|---|
| Phase margin | 55–65° nominal, at least 45° at every corner and $N \times I_{\text{cp}}$ setting |
| Closed-loop peaking | Below 2 dB |
| Unity-gain frequency | At most $f_{\text{ref}}/10$; constant when $I_{\text{cp}}$ scales with $N$ |
| Local pump slope near zero offset | Above 70% of nominal at every 5 ps step |
| Pump current drop | Below 10% over the tuning window |
| Band overlap | At least 20% of the band step, no gaps |
| Divider | No wrong cycle at any input frequency |
| Reference spur | FFT and ripple estimate agree within 1 dB |
| Supply rejection | High in band; tends to $20\log_{10}(K_{\text{VCO}}/K_{\text{VDD}})$ far out |
| Band calibration | Lock detector asserts after calibration and stays asserted |
