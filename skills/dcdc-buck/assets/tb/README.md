# Buck converter decks
Characterize a 3.3 V to 1.2 V, 2 MHz, 500 mA converter. The decks contain a behavioral converter and need no `--dut`.

| Deck | Measures | `analyze_buck.py` mode |
|---|---|---|
| `tb_buck_eff_ccm_dcm.scs` | Efficiency at 20, 100, 300 and 500 mA | `efficiency` |
| `tb_buck_ripple_sw.scs` | Ripple, duty cycle, switch-node overshoot | `ripple` |
| `tb_buck_softstart_inrush.scs` | Soft start and inrush | `softstart` |
| `tb_buck_load_line_tran.scs` | Load step and supply step | `tran` |
| `tb_buck_loop_stb.scs` | Averaged loop margins in 4 corners | `stb` |
| `tb_buck_ocp_short.scs` | Current limit and recovery from a short | `ocp` |
| `tb_buck_psrr_noise.scs` | Supply rejection and switching spurs | `psrr_spur` |
| `tb_buck_deadtime_shoot.scs` | Dead time of -5, 10 and 60 ns | `deadtime` |

To test a transistor circuit, replace these blocks in the decks with a subcircuit of the same pins:

```spectre
dut_halfbridge or va_buck_power_stage (VIN SW GH GL VSS)    // GH and GL active high, 0 to VIN
va_buck_controller (VIN VREF EN FB COMP ISNS GH GL VSS)     // V(ISNS) = r_sns * inductor current
```

```bash
python3 common/run_deck.py skills/dcdc-buck/assets/tb/tb_buck_loop_stb.scs
python3 skills/dcdc-buck/assets/tb/analyze_buck.py stb WORK/decks/tb_buck_loop_stb/assets/tb/raw
```

Example (behavioral): crossover 142 kHz, worst margins 72 degrees and 10.3 dB, peak efficiency 90.7 %.
