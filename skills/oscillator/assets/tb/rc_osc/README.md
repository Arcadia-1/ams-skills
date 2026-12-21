# RC oscillator decks

Verify a 16 MHz, 1.2 V oscillator with 5-bit trim. The example is the behavioral model.

| Deck | Measures | `analyze_rc_osc.py` mode |
|---|---|---|
| `tb_rc_osc_temp_vdd.scs` | Drift over temperature and supply | `temp_vdd` |
| `tb_rc_osc_trim_startup.scs` | Trim range and carries, startup after enable | `trim_startup` |
| `tb_rc_osc_jitter_duty.scs` | Period and cycle-to-cycle jitter, duty cycle | `jitter_duty` |

```spectre
subckt dut_rc_osc VDD EN VTRIM OUT VSS  // VTRIM carries the code 0 to 31 as a voltage
```

```bash
python3 common/run_deck.py skills/oscillator/assets/tb/rc_osc/tb_rc_osc_temp_vdd.scs
python3 skills/oscillator/assets/tb/rc_osc/analyze_rc_osc.py temp_vdd WORK/decks/tb_rc_osc_temp_vdd/assets/tb/rc_osc/raw
```

Example: 16.00 MHz, 0.58% drift over temperature (35 ppm/C), 0.97 %/V.
