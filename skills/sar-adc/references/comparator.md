# Dynamic Comparator

## Node names and polarity

StrongARM names used below: input devices M1 (gate `VINP`, drain `VN1`) and M2 (gate `VINN`, drain `VP1`); latch
device M3 (gate `LP`, drain `LM`, source `VN1`) and M4 (gate `LM`, drain `LP`, source `VP1`). For `VINP > VINN`,
`LM` falls and `LP` stays high.

| Topology | Latch in reset | Output inverters | Outputs in reset | On a decision | Fits an active-low SAR latch |
|---|---|---|---|---|---|
| StrongARM | both at VDD | 2 | both VDD | one falls | yes |
| StrongARM | both at VDD | 1 | both VSS | one rises | no |
| StrongARM | both at VDD | 0 | both VDD | one falls | avoid: logic load slows the latch and adds kickback |
| Double-tail or Miyahara | both at VSS | 1 | both VDD | one falls | yes |

Inverters do not hold the decision through reset. The SAR latch must capture it before `CMPCK` falls.

## Two-stage comparators

Three different circuits are called "Miyahara" or "double-tail":

- Conventional double-tail: the second-stage PMOS tail is clocked by `CLKB`. It needs accurate timing between
  `CLK` and `CLKB`, because the first stage gives its signal for only a short time.
- Miyahara (A-SSCC 2008): no `CLKB`. The first-stage outputs `Di` drive both the pull-down devices and the PMOS
  switches of the second stage, so one clock phase is enough.
- `comparator_miyahara.cir.tmpl` in the ngspice suite is neither. It is one stage, with the input pair in
  parallel with the NMOS latch, and its inverted outputs reset low.

Against a StrongARM, a two-stage comparator needs less headroom (3 stacked devices instead of 4) and kicks back less,
but usually costs 1.5 to 2 times the energy.

## Limits that appear only in the loop

- `CMPCK` comes from a small gate. A wider tail or reset device is faster with an ideal clock and can be slower in the
  loop, because it loads that gate. Confirm every size change in the closed loop.
- Residual latch voltage after reset appears as hysteresis. Measure it with the offset deck and `vpre = +/-100m`.
- A static offset only shifts the ADC transfer curve. An offset that changes with common mode distorts it.
- Noise budget: see the table in [design-and-tradeoffs.md](design-and-tradeoffs.md). 0.25 LSB rms already costs 0.4 bit.

## Noise from PSS and sampled PNOISE

```spectre
pss pss fund=1/tclk harms=100 errpreset=conservative autotstab=yes annotate=status
pnoise pnoise start=0 stop=0.5/tclk pnoisemethod=fullspectrum \
    noisetype=sampled measurement=[pm0] annotate=status
pm0 jitterevent trigger=[I0.LP I0.LM] triggerthresh=v_observe \
    triggernum=1 triggerdir=rise target=[I0.LP I0.LM]
```

- Observe the internal latch nodes, not the buffered outputs, at a level where regeneration is still linear
  (50 to 200 mV, well below VDD).
- Input noise is `sigma_n = (vidin / v_observe) * sqrt(integral of S^2 df, 0 to fclk/2)`. `S` is the `out` trace of
  `pnoiseMpm0.0.sample.pnoise` in V/sqrt(Hz), so square it before integrating.
- The gain `v_observe / vidin` holds only without offset. Remove mismatch, or use the transient-noise deck, which fits
  offset and noise together.
- `harms=10` is too few for these edges. Use 100.
- `tau` is the time from 0.1 V to 0.2718 V of latch difference, one factor of e.
- The PSS deck and the transient-noise deck must agree within the stated error. The bundled example gives 0.270 mV and
  0.264 mV +/- 5 %.

## Transient-noise cross-check

- Count decisions at `+vidin` and `-vidin` and fit `P = Phi((vid - offset) / sigma)`. With one input only, an offset is
  read as noise.
- Choose `vidin` near 1 to 2 sigma. 300 cycles at each input then give about 5 % (1 sigma).
- `noisefmax` must exceed the comparator bandwidth, about `1/(2 pi tau)`: 100 GHz is safe for `tau` near 10 ps.

## Figures of merit

Use energy per comparison so that the result does not depend on the clock rate:
`FoM1 = sigma_n^2 * E_cmp` in mV^2 fJ and `FoM2 = FoM1 * t_cmp` in mV^2 fJ ns. Lower is better.

## Kickback

Drive the comparator from floating capacitors, not from ideal sources, and give the two sides different series
resistance and capacitance. Read the differential shift at the decision edge: the later peak is larger but comes after
the decision. Then check that it returns to zero before the next clock.
