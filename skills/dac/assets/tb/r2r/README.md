# R-2R ladder decks
Characterize an 8-bit voltage-mode ladder.

| Deck | Measures | `analyze_r2r.py` mode |
|---|---|---|
| `tb_r2r_static.scs` | DNL, INL and gain error over 256 codes | `static` |
| `tb_r2r_settle.scs` | Settling at full scale and at the major carry | `settle` |

```spectre
subckt dut_r2r_dac DIN7 DIN6 DIN5 DIN4 DIN3 DIN2 DIN1 DIN0 VREF VSS VOUT
```

```bash
python3 common/run_deck.py skills/dac/assets/tb/r2r/tb_r2r_static.scs
python3 skills/dac/assets/tb/r2r/analyze_r2r.py static WORK/decks/tb_r2r_static/assets/tb/r2r/raw
```

Example (transistor switches, 10 kOhm): DNL -0.24 LSB at the major carry, INL 0.14 LSB, 63 ns to half an LSB with 1 pF.
