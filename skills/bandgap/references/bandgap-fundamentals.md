# Bandgap core rules

Only the points that are easy to get wrong. `Q1` is the unit device, `Q2` has `M` times its area and `R1` in series,
`K = R2/R1`, `dVBE = VT * ln(M)`.

## Core equations

- Kuijk: `VREF = VBE1 + K*dVBE`, about 1.22 V. It needs at least 1.4 V of supply.
- Banba: `VREF = (R3/R2) * (VBE1 + K*dVBE)`. It works from about 0.9 to 1.0 V and `VREF` is free.
- For `M = 8`, `dVBE` rises 0.179 mV per degree, so `K` is 10 for a `VBE` slope of -1.8 mV and 11 for -2.0 mV.
- First-order cancellation leaves a curvature of 10 to 25 ppm per degree over -40 to 125 degrees. Anything below 5 ppm needs curvature correction.

## Amplifier offset

- `VREF = VBE2 + (1 + K)*(dVBE + Vos)` for Kuijk. The offset is multiplied by about 11, so 3 mV moves `VREF` by 2.5 to 3 %.
  Banba has the same relative error.
- The effect on temperature drift depends on the offset itself. An offset proportional to temperature costs about 25 to 30 ppm
  per degree for each mV. A constant offset costs little until a PTAT trim corrects it, and that trim then adds the drift.
- `va_bgr_signoff.va` assumes a proportional offset, so its `vos_tc_sensitivity_ppm_per_mv` of 25 is an input, not a finding.

## Trimming

- Trim `R1` or `R2` for the temperature slope. In a Banba core trim `R3` for the level, which leaves the slope alone.
- The span must cover 4 sigma of process and mismatch, typically 4 % each way. Five bits over that span give 1.5 to 1.6 mV per step at 0.6 V.
- Require monotonic steps and DNL below 0.5 LSB at the 15 to 16 carry, and check that both 3-sigma corners trim back to within 0.5 LSB
  without reaching code 0 or 31.

## Two feedback paths

The mirror current returns to both amplifier inputs. The `Q1` node sees `re`, the `Q2` node sees `R1 + re`, so the net
loop gain at DC is `Aop * gm_mirror * R1` and is negative only if the `Q2` path is the negative one.

- PMOS mirror driven by the amplifier: the mirror inverts, so the `R1 + Q2` node goes to the non-inverting input and the `Q1` node to the inverting input.
- Amplifier output driving the resistors directly: the reverse.
- With the inputs swapped the loop latches at a rail or at zero current.
- The `Q2` node has more junction capacitance behind more resistance and can roll off first. The two paths then approach each
  other near the unity-gain frequency and the phase margin collapses. Make the amplifier pole dominant.

## Startup

- The core has a second stable state at zero current. A supply edge faster than 1 us can kick a core without any
  startup circuit out of it, so a fast ramp proves nothing. Test a 500 us to 10 ms ramp and a mid-operation dip to below the minimum supply.
- The startup branch must turn off completely. A residue of 100 nA to 1 uA in the hot fast corner upsets the current ratio.

## Outputs

- A bare Banba output of 50 to 100 kOhm cannot drive switched capacitors. Buffer it to 5 to 50 Ohm and add 10 to 100 pF.
- PTAT current has a slope of +3330 ppm per degree at 27 degrees before the resistor drift is added. The drift of a
  zero-TC current is that of the resistor that defines it.
- An uncascoded mirror rejects only 15 to 25 dB of supply ripple in the bias currents.
