# PAM4

Checks a 10 Gbaud PAM4 TX, DFE and link. The example blocks are behavioral.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_pam4_tx_rlm_eye.scs` | levels, RLM and three eyes | `tx_rlm` |
| `tb_pam4_dfe_ber.scs` | eyes and errors with a 1-tap DFE after 0.35 m | `dfe_ber` |
| `tb_pam4_link_top.scs` | eyes per stage and errors after 0.55 m | `link_top` |

```spectre
subckt dut_pam4_tx   INP INN CLK VDD VSS OUTP OUTN
subckt dut_pam4_ctle INP INN VBOOST VOFF_CAL VDD VSS OUTP OUTN
subckt dut_pam4_dfe  INP INN CLK H1 VREF VDD VSS SUMP SUMN SYM_OUT MSB_OUT LSB_OUT
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/pam4/tb_pam4_link_top.scs
python3 skills/serdes/assets/tb/pam4/analyze_pam4.py link_top WORK/decks/tb_pam4_link_top/assets/tb/pam4/raw
```

Example: RLM 0.97, worst eye -66 to 75 mV over the DFE; link eye 92 mV at the clock, 0 errors in 360 bits (BER bound 8e-3).
