# Single-ended op amp decks
Characterize an op amp or OTA with one output.

| Deck | Measures | `analyze_ota.py` mode |
|---|---|---|
| `tb_ota_stb_ac.scs` | Loop gain, margins, supply current | `stb` |
| `tb_ota_cmrr_psrr_noise.scs` | CMRR, PSRR, input noise | `cmrr_psrr_noise` |
| `tb_ota_dc_signoff.scs` | Offset, input range, swing against load, supply range | `dc_signoff` |
| `tb_ota_cl_zout_gm.scs` | Closed-loop bandwidth, impedances, gm | `cl_zout_gm` |
| `tb_ota_slew_settle.scs` | Slew rate, overshoot, settling | `slew_settle` |
| `tb_ota_thd_fpbw.scs` | THD as follower and inverter | `thd_fpbw` |
| `tb_ota_power_ramp.scs` | Tracking on a slow ramp, ringing after a fast one | `power_ramp` |
| `tb_ota_supply_surge_cmstep.scs` | Supply edges and input common-mode step | `supply_surge_cmstep` |

```spectre
subckt dut_ota VIP VIN VOUT VDD VSS
```

```bash
python3 common/run_deck.py skills/opamp-ota/assets/tb/single_ended/tb_ota_stb_ac.scs
python3 skills/opamp-ota/assets/tb/single_ended/analyze_ota.py stb WORK/decks/tb_ota_stb_ac/assets/tb/single_ended/raw
```

Example (behavioral op amp): 80.0 dB, 30.7 MHz, 78 degrees, 18.5 V/us, 15.1 nV/sqrt(Hz).
