# Op amp and OTA sizing rules

Only the points that are easy to get wrong. `gm1`, `gm2` are the first and second stage, `Cc` the Miller capacitor,
`Rz` its series resistor, `CL` the load, `Cp1` the parasitic at the first-stage output.

## Two-stage Miller compensation

- Zero: `wz = 1 / (Cc * (Rz - 1/gm2))`, where a positive value means the left half plane.
- `Rz = 1/gm2` moves the zero to infinity.
- `Rz = (1/gm2) * (1 + CL/Cc)` puts a left-half-plane zero on the output pole `gm2/CL`. The next pole is about
  `1/(Rz * Cp1)`. The match does not hold over corners, so run `stb` in every corner.
- Phase margin with `Rz = 1/gm2` and unity feedback: 60 degrees needs `wp2/wu >= 1.73`. Use 2.2 to 3.0 to leave room
  for `1/(Rz * Cp1)` and layout, so `gm2/CL >= (2.2 to 3.0) * gm1/Cc`. With `Cc` at 0.25 to 0.35 of `CL` this gives
  `gm2` of about 6 to 12 times `gm1`.

## Slew and settling

- `SR = min(Itail/Cc, ID2/(CL + Cc))`. The output stage must also carry the Miller current, so size
  `ID2 > Itail * (1 + CL/Cc)` or use a class-AB output.
- Linear settling to half an LSB takes 7.6 time constants for 10 bits and 9.0 for 12 bits, with `tau = 1/(2*pi*beta*GBW)`.
- Settling to 0.01 % is fastest at a phase margin of 65 to 72 degrees. Below 55 degrees it rings.

## Noise and headroom

- Bias the input pair at `gm/ID` of 14 to 20 per volt and the mirror load at 6 to 10 per volt.
- A 5T OTA stacks tail, input and load, so its swing is at best `VDD - 3 Vov`, and with an NMOS pair the output
  cannot fall below `Vicm - Vthn`.

## Figures of merit reported by the analyzers

- `fom_s_mhz_pf_per_ma` is unity-gain frequency times `CL` over supply current.
- `fom_l_vus_pf_per_ma` is slew rate times `CL` over supply current.
