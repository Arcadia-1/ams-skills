# LDO stability, regulation, PSRR and noise

Only the points that are easy to get wrong. `gmp` and `ro` belong to the pass device, `Aea` is the error-amplifier gain,
`beta = VREF/VOUT`, `T0 = beta * Aea * gmp * (ro || RL)`.

## Worst load for stability

- Capless LDO with Miller compensation: the worst case is the lightest load. The unity-gain frequency `beta*gm1/Cc` stays put
  while the output pole `gmp/CL` falls with the load current. Keep a minimum load of 10 to 50 uA in the feedback divider, or
  move the pole with cascode compensation or load-tracking bias.
- LDO with an external capacitor: the worst case is the heaviest load, at the lowest and at the highest ESR.
- An NMOS pass device needs a gate voltage above the output by `Vth + Vov`, so its dropout is high without a charge pump.

## External capacitor and ESR

- ESR too low: the zero `1/(2*pi*ESR*CL)` sits above the unity-gain frequency and does not cancel the pass-gate pole.
- ESR too high: the zero comes early, the loop gain flattens and the unity-gain frequency runs into the internal error-amplifier pole.
- Both ends must be checked with the real capacitor: include the ESR at cold and the loss of capacitance under DC bias.

## Regulation

- Load regulation is the closed-loop output resistance `(ro || RL)/(1 + T0)`, about `1/(beta * Aea * gmp)`. Using `ro` alone
  overstates it by `ro/(ro || RL)`.
- Line regulation is about `1/(1 + T0)` only if the error-amplifier output follows VDD.
- Error-amplifier offset reaches the output as `Vos/beta`.
- Below dropout the pass device is in triode and both loop gain and PSRR collapse. Specify them at the minimum input voltage.

## PSRR by frequency

- DC: the gate must follow VDD. With a PMOS mirror load it does, and PSRR is about `1 + T0`. With a ground-referenced output
  stage VDD modulates the gate-source voltage and PSRR falls to about `beta * Aea`.
- Mid band: PSRR falls with the loop gain and is worst near the unity-gain frequency.
- Above it the loop is open and the output capacitor divides against the pass device. Beyond `1/(2*pi*ESR*CL)` the ESR
  sets the floor at `ESR/(ESR + ro)`.

## Noise

- Output noise in band: `(Sref + Sea)/beta^2 + 4kT*R1*(1 + R1/R2)`, with `R1` from output to feedback node.
- The decks drive VREF from an ideal source. Reported noise and PSRR therefore exclude the reference. Add its noise and
  supply gain, both multiplied by `1/beta`.
