# LDO decks
Characterize a PMOS-pass LDO. All decks default to a 2.2 uF output capacitor.

| Deck | Measures | `analyze_ldo.py` mode |
|---|---|---|
| `tb_ldo_dc_reg_dropout.scs` | Dropout, line and load regulation | `dc_reg` |
| `tb_ldo_stb.scs` | Loop margins at one load | `stb` |
| `tb_ldo_stb_esr_grid.scs` | Loop margins for 3 loads and 3 ESR values | `esr_grid` |
| `tb_ldo_psrr_zout_noise.scs` | PSRR, output impedance, noise | `psrr_zout_noise` |
| `tb_ldo_load_line_tran.scs` | Load step and supply step | `tran` |
| `tb_ldo_startup_inrush.scs` | Soft start, inrush, discharge | `startup` |
| `tb_ldo_ocp_foldback.scs` | Current limit and recovery from a short | `ocp` |
| `tb_ldo_dropout_tran.scs` | Brown-out recovery, large-signal ripple | `dropout_tran` |
| `tb_ldo_temp_shdn.scs` | Drift, quiescent current, shutdown leakage | `temp_shdn` |

```spectre
subckt dut_ldo VDD VREF VOUT FB_IN VSS        // FB_IN: feedback input, for the iprobe
subckt dut_ldo_en VDD VREF EN VOUT FB_IN VSS  // startup and temperature decks
```

```bash
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs
python3 skills/ldo/assets/tb/analyze_ldo.py stb WORK/decks/tb_ldo_stb/assets/tb/raw
```

Example (behavioral LDO, 1 mA): 84.4 dB, 96 kHz, 68 degrees. The ESR grid falls to 22 degrees at 10 mA and 5 mOhm.
