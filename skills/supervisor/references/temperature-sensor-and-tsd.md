# Temperature sensor and thermal shutdown rules

`p` is the current-density ratio, `a` the weight of the PTAT term, `mu = a*dVBE/(VBE + a*dVBE)` the ratiometric output.

## Numbers for a silicon sensor

- `dVBE` rises 0.179 mV per degree for `p = 8`. `VBE` near 0.65 V falls 2.0 to 2.2 mV per degree.
- After a two-point fit the curvature of `VBE` leaves 0.4 to 0.8 degrees over -40 to 125. Subthreshold MOS sensors leave 1.5 to 3.
- Typical accuracy for a BJT sensor with chopping: 1.5 to 4 degrees untrimmed, 0.8 to 1.3 with one point, 0.4 to 0.65 with two, 0.1 to 0.25 with curvature correction.

## One-point trim

- Spread in saturation current shifts `VBE` by an amount proportional to absolute temperature. Correct it by adding a
  PTAT term to `VBE`, that is by trimming the bias current of the `VBE` device.
- A gain trim of the output, or a trim of `a`, does not cancel it, because `mu` is a ratio. For +30 % saturation current a gain trim leaves -0.3 and +0.7 degrees at
  -40 and 125, and a trim of `a` leaves -0.5 and +1.4.
- `err_1pt_27c_max_abs_c` applies a gain trim to the simulated circuit. On a nominal netlist it shows curvature only, so run it with process spread too.

## Offset and mismatch

- Offset in the amplifier gives an error of `Vos/(0.179 mV) * (1 - mu)` for `p = 8`. 1.2 mV is 3.3 degrees at room temperature.
- Current-ratio mismatch gives `T/ln(p) * (1 - mu) * dp/p`. 1 % is about 0.7 degrees. Rotate the elements.

## Supply and noise

- Supply sensitivity in degrees per volt is the supply gain divided by the temperature slope. Aim for less than 0.5 to 1.
- At 2 mV per degree, 20 mK rms in 100 kHz needs 40 uV rms, or 126 nV/sqrt(Hz).

## Thermal shutdown

- Comparing `VBE` with `K*dVBE` gives a slope of 3.2 mV per degree at a 135 degree trip point: 2.2 from `VBE` and 1.0 from the PTAT term, because `K` is only 5.7 there.
  5 mV of comparator offset is 1.5 degrees.
- Use 15 to 25 degrees of hysteresis. Without it the power stage cycles at the trip point.
- Place the sensing device within 50 to 150 um of the power device. Gradients reach 10 to 20 degrees per mm in a short circuit.
