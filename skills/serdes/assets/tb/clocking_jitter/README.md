# Clocking and jitter

Checks a 5 GHz four-phase clock path and TX jitter. The example blocks are behavioral with known errors.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_clk_dcd_iq_skew.scs` | duty cycle and I/Q error before and after calibration | `dcd_iq` |
| `tb_psij_supply_noise.scs` | supply-induced jitter and CTLE supply rejection | `psij` |
| `tb_tx_jitter_bathtub.scs` | jitter split and bathtub eye width (no DUT) | `bathtub` |

```spectre
subckt dut_clk_dist CKI_P CKI_N CKQ_P CKQ_N VDCD_CAL VIQ_CAL VDD VSS CK0 CK90 CK180 CK270
subckt dut_ctle_vga INP INN VBOOST VOFF_CAL VDD VSS OUTP OUTN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/clocking_jitter/tb_clk_dcd_iq_skew.scs
python3 skills/serdes/assets/tb/clocking_jitter/analyze_clocking_jitter.py dcd_iq WORK/decks/tb_clk_dcd_iq_skew/assets/tb/clocking_jitter/raw
```

Example: 5 % and 6 degrees calibrate to zero, 0.117 ps/mV, PSRR 25 dB at 5 GHz, RJ 1.51 ps for 1.5 ps injected.
