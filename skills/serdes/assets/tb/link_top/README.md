# Full NRZ link

Runs TX FFE, 0.85 m channel (-24 dB at 5 GHz), CTLE and 3-tap DFE at 10 Gb/s. The example blocks are behavioral.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_serdes_link_top.scs` | eye after each stage and bit errors | none |

```spectre
subckt dut_link_tx   INP INN CLK VDD VSS OUTP OUTN
subckt dut_link_ctle INP INN VBOOST VOFF_CAL VDD VSS OUTP OUTN
subckt dut_link_dfe  INP INN CLK H1 H2 H3 VREF_ERR VDD VSS SUMP SUMN DOUTP DOUTN ERRP ERRN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/link_top/tb_serdes_link_top.scs
python3 skills/serdes/assets/tb/link_top/analyze_link_top.py WORK/decks/tb_serdes_link_top/assets/tb/link_top/raw
```

Example: eye -217 mV after the channel, 238 mV after the CTLE, 364 mV at the DFE clock edge; 0 errors in 179 bits (BER bound 1.7e-2).
