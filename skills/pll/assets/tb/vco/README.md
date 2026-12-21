# VCO decks

Characterize an LC or ring VCO. The example is a transistor 2 GHz LC-VCO and a behavioral multi-band VCO.

| Deck | Measures | `analyze_vco.py` mode |
|---|---|---|
| `tb_vco_tuning_kvco.scs` | Tuning range and gain | `tuning` |
| `tb_vco_pss_pnoise.scs` | Phase noise, figure of merit, jitter | `pss_pnoise` |
| `tb_vco_capbank_overlap.scs` | Overlap of 8 bands, tuning linearity | `capbank` |

```spectre
subckt dut_vco VCTRL OUTP OUTN VDD VSS
subckt dut_vco_mb VCTRL VCODE OUTP OUTN VDD VSS  // cap-bank deck; VCODE is an integer voltage
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/vco/tb_vco_pss_pnoise.scs
python3 skills/pll/assets/tb/vco/analyze_vco.py pss_pnoise WORK/decks/tb_vco_pss_pnoise/assets/tb/vco/raw
```

Example: 2.12 GHz, -119.4 dBc/Hz at 1 MHz, 0.96 mW, FoM 186 dBc/Hz.
