# Bootstrapped Sampling Switch

## Circuit

| Device | Type | Gate | Drain | Source | Bulk | Role |
|---|---|---|---|---|---|---|
| `MS` | NMOS | `VGATE` | `VTOP` | `VIN` | `VSS` | sampling switch, usually inside the CDAC |
| `CB` | capacitor | | `CB_TOP` | `CB_BOT` | | holds VDD |
| `M1` | PMOS | `VGATE` | `CB_TOP` | `VDD` | `CB_TOP` | hold phase: charges `CB_TOP` to VDD |
| `M2` | NMOS | `CLKSB` | `CB_BOT` | `VSS` | `VSS` | hold phase: discharges `CB_BOT` |
| `M3` | NMOS | `VGATE` | `CB_BOT` | `VIN` | `VSS` | track phase: `CB_BOT` follows `VIN` |
| `M4` | PMOS | `NET_G4` | `VGATE` | `CB_TOP` | `CB_TOP` | track phase: passes the boosted node to `VGATE` |
| `M4A` | NMOS | `VGATE` | `NET_G4` | `VIN` | `VSS` | track phase: holds the gate of `M4` at `VIN` |
| `M4B` | PMOS | `CLKS` | `NET_G4` | `VDD` | `VDD` | hold phase: turns `M4` off |
| `M4C` | NMOS | `CLKS` | `NET_G4` | `CB_BOT` | `VSS` | starts `M4` at the clock edge |
| `M5` | NMOS | `CLKSB` | `NET_5A` | `VSS` | `VSS` | hold phase: discharges `VGATE` |
| `M5A` | NMOS | `VDD` | `VGATE` | `NET_5A` | `VSS` | shields `M5` from `VIN + VDD` |

- The n-wells of `M1` and `M4` must tie to `CB_TOP`. `CB_TOP` rises to `VIN + VDD`; a well tied to VDD forward-biases
  the junction and discharges `CB`.
- The cell outputs a gate voltage, not a sampled signal. `VIN` goes directly to the source of `MS`; `VGATE` goes only to
  its gate. Use one cell per side, both on the same `CLKS`.

## Boost loss and capacitor size

With `Cpar` the total parasitic on the boosted node (gates of `MS`, `M1`, `M3`, `M4A`, junctions, wiring), charge
conservation gives

`Vgs = (CB * VDD - Cpar * VIN) / (CB + Cpar)`

The first term lowers the drive. The second term makes it depend on the signal and causes distortion.
Ron spread `max/min` over 5 to 95 % of VDD, simulated with the bundled ngspice switch (bulk of `MS` at VSS):

| `CB / Cpar` | 180 nm | 45 nm |
|---|---|---|
| about 6 | 1.49 | 1.52 |
| about 10 | 1.31 | 1.30 |
| about 15 to 20 | 1.26 | 1.25 |
| about 30 to 40 | 1.23 | 1.22 |
| about 100 | 1.22 | 1.20 |

Use `CB >= 20 Cpar`. Above that the body effect of `MS` dominates, and only an isolated bulk that follows `VIN` helps.

## Pitfalls

- Low-Vth `MS` leaks charge off the floating top plate during a long conversion.
- Check `Vgs`, `Vgd` and `Vds` of every device in the transient at high VDD. `M5A` protects `M5`, but its own `Vds`
  reaches about `VDD + Vth` when `VIN` is near VDD. Give it a longer channel or stack it.
- A DC sweep never charges `CB`, so it shows no boost. Sweep `VIN` with a running clock, as the Ron deck does.
- A plain switch turns off near VDD. An analysis that drops those points reports a good ratio; the analyzer keeps them.

## Verification

1. Ron flatness: clocked sweep with a fixed 1 mV across the switch.
2. Linearity: coherent sine near Nyquist, sampled in the hold phase on the real CDAC capacitance. The bundled deck is
   single-ended, so HD2 dominates; HD3 is the figure that remains in a differential pair. The example gives HD2 = -67 dB
   and HD3 = -81 dB. Run two cells for the differential THD.
3. Settling: full-scale step at the start of tracking, slow corner, within 0.5 LSB before `CLKS` falls. This takes
   `(N+1) ln 2` time constants, 7.6 for 10 bits.
4. Gate drive: `VGATE - VIN` droops less than 2 % of VDD while tracking, and `VGATE` returns to 0 V in hold.
