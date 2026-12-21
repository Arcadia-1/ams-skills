# TDC and DCO decks

Characterize the converter and oscillator of an all-digital PLL.

| Deck | Measures | `analyze_tdc_dco.py` mode |
|---|---|---|
| `tb_tdc_transfer.scs` | Resolution, offset, DNL and INL in 1 ps steps | `tdc` |
| `tb_dco_tuning.scs` | Gain, and single-LSB steps across the mid-scale carry | `dco` |

```spectre
subckt dut_tdc FREF FDIV TDC_OUT VDD VSS  // TDC_OUT carries the code as a voltage
subckt dut_dco FTW OUTP OUTN VDD VSS
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/tdc_dco/tb_tdc_transfer.scs
python3 skills/pll/assets/tb/tdc_dco/analyze_tdc_dco.py tdc WORK/decks/tb_tdc_transfer/assets/tb/tdc_dco/raw
```

Example: 9.94 ps per code, DNL 0.09 LSB, INL 0.12 LSB, with 0.1 LSB resolution.
