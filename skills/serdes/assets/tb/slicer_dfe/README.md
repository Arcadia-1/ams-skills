# Slicer and DFE

The example slicer is a transistor-level StrongARM on the generic BSIM4 models; the example DFE is behavioral.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_slicer_hys_vtf.scs` | offset and hysteresis | `vtf` |
| `tb_slicer_noise_tran.scs` | input noise and offset from decisions | `noise_tran` |
| `tb_slicer_clk2q_setup_hold.scs` | clock-to-Q, regeneration, setup and hold | `clk2q_sh` |
| `tb_slicer_kickback.scs` | input kickback, single and interleaved | `kickback` |
| `tb_dfe_3tap_eye.scs` | eye before and after a 3-tap DFE | `dfe_eye` |

```spectre
subckt dut_slicer   INP INN CLK VDD VSS DOUTP DOUTN
subckt dut_dfe_3tap INP INN CLK H1 H2 H3 VREF_ERR VDD VSS SUMP SUMN DOUTP DOUTN ERRP ERRN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/slicer_dfe/tb_slicer_clk2q_setup_hold.scs
python3 skills/serdes/assets/tb/slicer_dfe/analyze_slicer_dfe.py clk2q_sh WORK/decks/tb_slicer_clk2q_setup_hold/assets/tb/slicer_dfe/raw
```

Example: regeneration 4.7 ps, clock-to-Q 21 ps at 100 mV, noise 0.60 mV RMS (+/-11 %), hysteresis within one 0.4 mV step.
