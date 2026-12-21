# Peak current-mode loop, compensation and protection

`Rs` is the current-sense gain, `ma` the added ramp in V/s, `m1 = Rs*(Vin - Vout)/L`, `m2 = Rs*Vout/L`, `D' = 1 - D`.

## Slope compensation

- A current error is multiplied by `-(m2 - ma)/(m1 + ma)` each cycle. `ma >= 0.5*m2` is stable at every duty cycle. Use 0.6 to 0.85.
- Too much slope turns the loop into voltage mode and lowers the current limit at high duty cycle.
- At 1.2 V, 2.2 uH and `Rs` = 1 Ohm, `m2` is 0.545 V/us. The decks use 0.45 V/us.

## Averaged model

`stb` and `ac` do not work on a switching netlist. Use `va_buck_avg_model.va`, or PSS with PAC.

- Control-to-output: low-frequency pole `wp = 1/(Rload*Cout) + (mc*D' - 0.5)/(L*Cout*fsw)`, ESR zero `1/(ESR*Cout)`, and a double pole at half the
  switching frequency with `Qp = 1/(pi*(mc*D' - 0.5))`, where `mc = 1 + ma/m1`.
- As `mc*D'` approaches 0.5 the double pole peaks and removes the gain margin. This is subharmonic oscillation seen in the frequency domain.
- Modulator gain is `1/(ma*Tsw)`.

## Type II compensation with a transconductance amplifier

`Rc` in series with `Cc`, both in parallel with `Chf`, on COMP. `beta = Vref/Vout`.

1. Crossover `fc` at or below `fsw/10`.
2. `Rc = 2*pi*fc*Rs*Cout / (beta*gm)`.
3. `Cc = 1/(2*pi*fz*Rc)`, with `fz` at 0.05 to 0.15 of `fc`.
4. `Chf = 1/(2*pi*fp*Rc)`, with `fp` at the ESR zero or `fsw/3`, whichever is lower.

The decks use 47 kOhm, 330 pF and 5 pF with 400 uS, for a crossover of 145 kHz and a phase margin near 72 degrees. Without `Rc`, or with the zero
far above crossover, the phase margin falls below 20 degrees.

## Transients

- Droop on a load step is about `dI/(2*pi*fc*Cout) + dI*ESR`.
- Overshoot on load release cannot be less than `L*dI^2/(2*Cout*Vout)`. Loop bandwidth does not help.
- Supply rejection is worst between the crossover and half the switching frequency.

## Soft start and short circuit

- Peak inductor current in soft start is `Iload + Cout*Vout/tss + dIL/2`. If `tss` is so short that this reaches the current limit, COMP winds up and the
  output overshoots.
- Leading-edge blanking sets a minimum on time. In a hard short the current ratchets up unless
  `Vin*tleb*fsw < Iocp*(Rshort + Rdcr + Ron_ls)`. If that fails, use frequency foldback or hiccup mode.
