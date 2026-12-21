# Temperature sensor and thermal shutdown decks
Characterize a ratiometric sensor with a shutdown comparator.

| Deck | Measures | `analyze_temp_sensor.py` mode |
|---|---|---|
| `tb_tsens_linearity.scs` | Slopes, error untrimmed and after 1 and 2 points | `linearity` |
| `tb_tsens_psrr_noise.scs` | Supply sensitivity, noise, offset with `CHOP` on and off | `psrr_noise` |
| `tb_tsens_thermal_alarm.scs` | Trip and release temperature | `tsd` |

```spectre
subckt dut_tsens VDD CHOP VPTAT VBE VTEMP TSD_OUT VSS  // VTEMP: 2 mV/K; CHOP and TSD_OUT active high
```

```bash
python3 common/run_deck.py skills/supervisor/assets/tb/temp_sensor/tb_tsens_linearity.scs
python3 skills/supervisor/assets/tb/temp_sensor/analyze_temp_sensor.py linearity WORK/decks/tb_tsens_linearity/assets/tb/temp_sensor/raw
```

Example (behavioral): 2.01 mV per degree, error 1.42 degrees untrimmed, 1.28 with one point, 0.63 with two.
