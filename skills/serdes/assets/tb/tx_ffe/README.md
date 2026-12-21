# TX driver and FFE

Checks a differential TX with 50 ohm outputs. The example is a behavioral 4-tap FFE driver with 2 ps of P/N skew.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_tx_s11.scs` | SDD11 from 10 MHz to 20 GHz | `s11` |
| `tb_dc_termination.scs` | output resistance over the swing | `dc_term` |
| `tb_tx_ffe_channel.scs` | cursors and eye after 0.5 m | `eye` |
| `tb_tx_cm_skew_sndr.scs` | edges, skew, common-mode noise, SNDR | `cm_sndr` |

```spectre
subckt dut_tx INP INN CLK VDD VSS OUTP OUTN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/tx_ffe/tb_tx_ffe_channel.scs
python3 skills/serdes/assets/tb/tx_ffe/analyze_tx_ffe.py eye WORK/decks/tb_tx_ffe_channel/assets/tb/tx_ffe/raw
```

Example: SDD11 -24 dB at 5 GHz, eye 79 mV after the channel, skew 2.0 ps, common mode 8.3 mV RMS, SNDR 50 dB (no noise).
