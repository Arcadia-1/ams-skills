# CDAC decks
Check a 10-bit differential capacitor array.

| Deck | Measures | `analyze_cdac.py` mode |
|---|---|---|
| `tb_cdac_static_dnl_inl.scs` | DNL, INL, common-mode shift over 512 states | `static` |
| `tb_cdac_settling.scs` | MSB settling time | `settling` |
| `tb_cdac_mismatch_redundancy.scs` | Redundancy against MSB errors, weight calibration | `mismatch_cal` |

```spectre
subckt dut_cdac VIP VIN CLKS \
    DCTRLP9 ... DCTRLP1 DCTRLN9 ... DCTRLN1 VCP VCN VDD VSS    // DCTRLN[k]=1 lowers VCP-VCN
subckt dut_cdac_red VIP VIN CLKS \
    DCTRLP10 ... DCTRLP1 DCTRLN10 ... DCTRLN1 VCP VCN VDD VSS  // weights 232 128 72 40 22 12 6 4 2 1
```

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/cdac/tb_cdac_static_dnl_inl.scs
python3 skills/sar-adc/assets/tb/cdac/analyze_cdac.py static WORK/decks/tb_cdac_static_dnl_inl/assets/tb/cdac/raw
```

Example (behavioral array, MSB 0.2 % too large): DNL and INL 0.51 LSB, settling 0.63 ns.
