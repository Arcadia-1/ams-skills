# Sign-sign LMS adaptation

Closes the adaptation loops around a DFE or a CTLE. Both examples are behavioral.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_sslms_adapt.scs` | VGA gain and three DFE taps against known values | `--mode dfe` |
| `tb_sslms_ctle_boost.scs` | CTLE boost on a 0.5 m channel | `--mode ctle_boost` |

```spectre
subckt dut_sslms_dfe INP INN CLK H1 H2 H3 VREF_ERR VDD VSS SUMP SUMN DOUTP DOUTN ERRP ERRN
subckt dut_ctle_vga  INP INN VBOOST VOFF_CAL VDD VSS OUTP OUTN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/sslms/tb_sslms_adapt.scs
python3 skills/serdes/assets/tb/sslms/analyze_sslms.py --mode dfe WORK/decks/tb_sslms_adapt/assets/tb/sslms/raw
```

Example: gain 1.60, worst tap error 3 mV, all DONE; boost settles at 4.2 V control and the eye goes from -78 to 600 mV.
