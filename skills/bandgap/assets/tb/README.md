# Bandgap decks
Characterize a sub-1 V reference and its bias currents.

| Deck | Measures | `analyze_bandgap.py` mode |
|---|---|---|
| `tb_bgr_temp_line.scs` | Temperature drift, line regulation, lowest supply | `temp_line` |
| `tb_bgr_startup.scs` | Start on a 10 us ramp | `startup` |
| `tb_bgr_psrr_noise.scs` | PSRR, noise | `psrr_noise` |
| `tb_bgr_stb.scs` | Sign, gain and margins of the core loop | `stb` |
| `tb_bgr_trim_range.scs` | Trim linearity, centering at 3 sigma offset | `trim` |
| `tb_bgr_brownout_glitch.scs` | Recovery from a supply dip, start on a slow ramp | `brownout` |
| `tb_bgr_en_startup_leak.scs` | Shutdown current, wake-up, startup-branch leakage | `en_leak` |
| `tb_bgr_load_cap_step.scs` | Load regulation, recovery from a current step | `load_step` |
| `tb_bgr_bias_currents.scs` | PTAT and zero-TC currents, compliance | `bias_currents` |

```spectre
subckt dut_bandgap VDD VREF VSS                          // first three decks
subckt dut_bandgap_stb VDD VREF LOOP_OUT LOOP_IN VSS     // amplifier output, mirror gate
subckt dut_bandgap_signoff VDD EN VTRIM VREF IPTAT IZTC ISTART_MON VSS  // VTRIM: code 0..31
```

```bash
python3 common/run_deck.py skills/bandgap/assets/tb/tb_bgr_temp_line.scs
python3 skills/bandgap/assets/tb/analyze_bandgap.py temp_line WORK/decks/tb_bgr_temp_line/assets/tb/raw
```

Example (transistor-level core): 0.609 V, 33 ppm per degree, 1 % accuracy above 0.88 V.
