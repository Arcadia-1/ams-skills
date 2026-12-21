# Fully differential OTA decks
Characterize a differential OTA and its CMFB loop. The decks add the divider from `VOP` and `VON` to `VCM_FB`.

| Deck | Measures | `analyze_fd_ota.py` mode |
|---|---|---|
| `tb_fd_ota_dm_cm_stb.scs` | Differential and CMFB loop margins | `dm_cm_stb` |
| `tb_fd_ota_cmrr_psrr_noise.scs` | Input CM and supply rejection, input noise | `cmrr_psrr_noise` |
| `tb_fd_ota_dc_signoff.scs` | Offset, output CM error, input range, swing | `dc_signoff` |
| `tb_fd_ota_cl_zout_gm.scs` | Closed-loop bandwidth, both output impedances, gm | `cl_zout_gm` |
| `tb_fd_ota_slew_settle.scs` | Slew rate, settling, output CM disturbance | `slew_settle` |
| `tb_fd_ota_thd_fpbw.scs` | THD, HD2, HD3 | `thd_fpbw` |
| `tb_fd_ota_power_ramp.scs` | Tracking on a slow ramp, ringing after a fast one | `power_ramp` |
| `tb_fd_ota_supply_surge_cmstep.scs` | Supply edges and input common-mode step | `supply_surge_cmstep` |
| `tb_fd_ota_sc_closed_loop.scs` | Loops, settling and noise in a switched-capacitor stage | `sc_closed_loop` |
| `tb_fd_ota_gain_swing.scs` | Swing that keeps the gain error below `--err` | `gain_swing` |

```spectre
subckt dut_fd_ota VIP VIN VOCM VCM_FB VOP VON VDD VSS
```

```bash
python3 common/run_deck.py skills/opamp-ota/assets/tb/fully_diff/tb_fd_ota_dm_cm_stb.scs
python3 skills/opamp-ota/assets/tb/fully_diff/analyze_fd_ota.py dm_cm_stb WORK/decks/tb_fd_ota_dm_cm_stb/assets/tb/fully_diff/raw
```

Example (behavioral OTA): differential loop 26 MHz and 53 degrees, CMFB loop 20 MHz and 86 degrees. Its gain is too low for `gain_swing` at 0.5 % (NaN); use `--err 0.01`.
