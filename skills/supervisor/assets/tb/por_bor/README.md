# POR and BOR decks
Characterize a reset supervisor with an active-low output.

| Deck | Measures | `analyze_por_bor.py` mode |
|---|---|---|
| `tb_por_thresholds_hys.scs` | Thresholds, hysteresis, low-supply glitch, supply current | `thresholds` |
| `tb_por_ramp_rates.scs` | Release delay on 10 us, 200 us and 4 ms ramps | `ramps` |
| `tb_por_glitch_immunity.scs` | Response to dips of 0.5, 1.5, 5 and 15 us | `glitch` |
| `tb_bor_multi_level.scs` | Thresholds of all 8 trim codes | `bor_levels` |

```spectre
subckt dut_por_bor VDD VTRIM RSTB VSS  // VTRIM: code 0..7 as a voltage; code 3 is 1.05 V
```

```bash
python3 common/run_deck.py skills/supervisor/assets/tb/por_bor/tb_por_thresholds_hys.scs
python3 skills/supervisor/assets/tb/por_bor/analyze_por_bor.py thresholds WORK/decks/tb_por_thresholds_hys/assets/tb/por_bor/raw
```

Example (behavioral): 1.054 V rising, 0.950 V falling, 150 nA.
