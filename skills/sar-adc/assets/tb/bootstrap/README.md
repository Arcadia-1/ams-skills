# Bootstrapped switch decks
Characterize a sampling switch.

| Deck | Measures | `analyze_bootstrap.py` mode |
|---|---|---|
| `tb_boot_ron_sweep.scs` | On-resistance against input, with a running clock | `ron` |
| `tb_boot_tran_linearity.scs` | Distortion of a sampled sine near Nyquist, single-ended | `linearity` |

```spectre
subckt dut_bootstrap CLKS VIN VOUT VDD VSS  // CLKS high: on
```

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/bootstrap/tb_boot_ron_sweep.scs
python3 skills/sar-adc/assets/tb/bootstrap/analyze_bootstrap.py ron WORK/decks/tb_boot_ron_sweep/assets/tb/bootstrap/raw
```

Example (transistor switch): 32 to 34 ohm, max/min 1.08; HD2 -67 dB, HD3 -81 dB.
