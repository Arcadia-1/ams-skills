# CTLE, VGA and offset calibration

Checks an RX front end with 50 ohm inputs. The example is a behavioral CTLE with 8 mV of input offset.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_ctle_ac_noise.scs` | gain, peaking, bandwidth, output noise | `ac_noise` |
| `tb_ctle_channel_ac.scs` | flatness of channel plus CTLE | `channel_ac` |
| `tb_ctle_channel_eye.scs` | cursors and eye before and after | `eye` |
| `tb_ctle_linearity_p1db.scs` | P1dB, HD2, HD3 over 8 amplitudes | `linearity` |
| `tb_vga_offset_cal.scs` | closed-loop offset calibration | `offset_cal` |

```spectre
subckt dut_ctle_vga INP INN VBOOST VOFF_CAL VDD VSS OUTP OUTN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/ctle_vga/tb_ctle_ac_noise.scs
python3 skills/serdes/assets/tb/ctle_vga/analyze_ctle_vga.py ac_noise WORK/decks/tb_ctle_ac_noise/assets/tb/ctle_vga/raw
```

Example: 9.6 dB peaking at 7.9 GHz, 1.80 mV RMS noise, eye from -50 to 360 mV, input P1dB 0.68 Vpp, residual offset 0.67 LSB.
