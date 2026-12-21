# CDAC

## Conventions

`V_top = V_in + sum(C_i * dVbot_i) / (Ctot + Cp)`, where `dVbot_i` is the bottom-plate step after sampling.

With top-plate sampling the MSB is decided before any capacitor switches. An N-bit converter then needs N-1
switched bits and `2^(N-1)` units per side. The bundled 10-bit decks use 9 control pairs, 512 units and 512 states.

| Scheme | Differential step of bit i | Top-plate common mode |
|---|---|---|
| Monotonic (set-and-down) | `Vref * C_i / Ctot`, one side moves by the full step | falls from `Vcm` towards `Vcm - Vref/2` |
| Vcm-based, or split capacitor | `Vref * C_i / Ctot`, each side moves by half | constant |
| Conventional | `2 Vref * C_i / Ctot`, both sides move by the full step | constant, highest switching energy |

The monotonic common-mode ramp changes comparator offset, noise and speed from bit to bit. This turns a harmless
static offset into distortion. Check the comparator over the whole ramp.

Control names in the bundled models: `DCTRLN[k] = 1` means bit k is 1 and lowers `VCP - VCN`;
`DCTRLP[k] = 1` means bit k is 0 and raises it. In a set-and-down array `DCTRLN` therefore drives the
P-side capacitors. See [integration.md](integration.md) for the sign check.

## Redundant weights

Margin of bit k in LSB: `R_k = 1 + sum(w_j, j < k) - w_k`. The bundled 11-trial array uses
`{232, 128, 72, 40, 22, 12, 6, 4, 2, 1}`, which gives +56 LSB at the MSB, +32 and +16 at the next two and none
on the last three bits. Redundancy absorbs settling and decision errors of early trials. It does not reduce
sampling noise, the noise of the last trials or capacitor mismatch; mismatch needs weight calibration.

## Capacitor size

- Noise, differential, per side: `C >= 2 K^2 kT 4^N / Vfs^2`, where the noise is `1/K` LSB rms. `K = 4` costs 2.4 dB
  of SNR, `K = 6` costs 1.2 dB and `K = 10` costs 0.5 dB. Example: N = 11, `Vfs = 1.8 V`, `K = 4` gives 172 fF per side.
- Mismatch, single-ended N-bit array: `sigma_DNL = sqrt(2^N) * sigma_u / Cu` LSB at the MSB transition. The
  monotonic differential array with N-1 switched bits gives `sqrt(2^(N-1))`. For `|DNL| < 0.5 LSB` at 3 sigma,
  `sigma_DNL` must be at most 0.167 LSB; 0.3 LSB passes only 90 % of parts at that one transition.

## Switches and parasitics

- Bootstrap outputs drive only the gate of the sampling switch. The input goes straight to its source.
- Use standard-Vth sampling switches: low-Vth leakage discharges the floating top plate during conversion.
- `VIN` keeps moving during hold and couples through the off switch. An always-off copy of the switch from the top
  plate to the opposite input cancels this to first order.
- Scale each DAC switch with its capacitor so that `Ron * C_i` stays equal, down to minimum width.
- `DCTRL` low connects the bottom plate to `VREFP` (sampling state), high to `VREFN`.
- Constant `Cp` only reduces full scale. Voltage-dependent `Cp` (junctions, comparator gates) causes INL.
- Bottom-plate capacitance to ground does not change the settled ratio. Bottom-to-top coupling changes the weight.

## Verification

1. Static sweep: hold each switch state until settled and take DNL, INL and common-mode shift. One state step is
   2 ADC LSB, so INL in state steps is half the INL in ADC LSB; the analyzer converts it. DNL needs no conversion.
2. Settling: step the MSB in both directions. The final value counts only if the output has stopped moving, so check
   `valid`. Compare the time with the loop delay from `DCMP` to the next `CMPCK` rise.
3. Hold feedthrough: with the switch open, drive a fast sine on the inputs and check the differential top plate.
4. Extracted weights: drive one bottom plate with AC, ground the rest and the top plate, and read the top-plate current.
   For the total, ground all bottom plates and drive the top plate:

```spectre
V_TOP (vtop 0) vsource dc=vdd/2 mag=1 type=dc
ac ac start=1M stop=10G
save V_TOP:p    // C = |I| / (2*pi*f) in the flat region
```

Arrays whose switches cannot return to the sampling state need a fresh `CLKS` pulse before each state.
