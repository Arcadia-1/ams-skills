# T-coil and RX front end

The example is a Butterworth bridged T-coil for 50 ohm and 500 fF. The second deck carries its own network.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_tcoil_bw.scs` | bandwidth gain, S11, step overshoot | `--mode bw` |
| `tb_rx_frontend_sdd11_scd21.scs` | SDD11, SCD11, SCD21, SDC21 with P/N mismatch | `--mode rx_frontend` |

```spectre
subckt dut_tcoil IN MID OUT VSS
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/tcoil/tb_tcoil_bw.scs
python3 skills/serdes/assets/tb/tcoil/analyze_tcoil.py --mode bw WORK/decks/tb_tcoil_bw/assets/tb/tcoil/raw
```

Example: 6.35 to 17.98 GHz (2.83x), S11 -125 dB, overshoot 4.3 %; with 5 % ESD mismatch SCD21 is -29 dB at 10 GHz.
