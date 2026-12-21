# Top-Level Integration

## Connections

```
VIP    -> CDAC_P sampling switch source, CDAC_N dummy switch, bootstrap P input
VIN    -> CDAC_N sampling switch source, CDAC_P dummy switch, bootstrap N input
VBTSP  -> gate of the CDAC_P sampling switch only      (VBTSN likewise for N)
VTOPP  -> comparator VIP                               (VTOPN -> comparator VIN)
DCMPP, DCMPN -> SAR logic;   CMPCK: SAR logic -> comparator
INV(DON[k]) -> CDAC_P switch k;   INV(DOP[k]) -> CDAC_N switch k
CLKS   -> bootstrap and SAR logic, about 20 to 25 % high
```

`DOP` / `DON` are the latched copies of `DCMPP` / `DCMPN`, which reset high. The bundled models call the control that lowers
the P side `DCTRLN`.

## Sign check before any FFT

Apply `VIP > VIN` and follow one decision. The CDAC update must reduce `VTOPP - VTOPN`. If the difference grows, the ADC
returns only code 0 or full scale: swap the two DAC control buses or the two comparator outputs, not both.

Also check that the comparator outputs reset to the level the SAR latch expects
([comparator.md](comparator.md) lists the inverter count).

## Supplies

Start with ideal `VREFP` / `VREFN`. Add buffer impedance, bond wire and decoupling only when the core works, so that
reference errors can be told apart from logic errors. Keep the logic supply apart from the reference and the comparator.

## Failure modes

| Symptom | Cause |
|---|---|
| Only code 0 and full scale | loop sign inverted, or logic samples the comparator in reset |
| Scrambled or bit-reversed codes | bus order: Spectre expands `[N-1:0]` MSB first |
| Poor SFDR at high input frequency only | dummy switches missing or tied to the wrong input |
| Corrupted LSBs | output registers clocked before the conversion ends |
| Undecided LSBs, or codes one sample late | conversion longer than the window at the slow corner |
| Two comparisons for one bit | `VALID_L` against `EN` race, see [sar-logic.md](sar-logic.md) |
| One comparison too many | `VALID_LSB` reaches `STOP` only through the SR latch |
| Bottom plates stuck high | `VREFN` of the DAC drivers not connected |
