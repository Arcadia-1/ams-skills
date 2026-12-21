# Crystal oscillator decks

Verify a Pierce amplifier with a 24 MHz crystal model. The example is a transistor inverter with a current limit.

| Deck | Measures | `analyze_xo.py` mode |
|---|---|---|
| `tb_xo_neg_resistance.scs` | Negative resistance and startup margin | `neg_r` |
| `tb_xo_startup_drive.scs` | Startup time, swing, crystal drive | `startup` |
| `tb_xo_pullability_cload.scs` | Frequency and margin at five load capacitances | `pullability` |
| `tb_xo_pss_pnoise.scs` | Phase noise and jitter at full Q | `pss_pnoise` |

```spectre
subckt dut_xo_amp XI XO VDD VSS  // include the bias resistor from XO to XI
```

```bash
python3 common/run_deck.py skills/oscillator/assets/tb/xo/tb_xo_startup_drive.scs
python3 skills/oscillator/assets/tb/xo/analyze_xo.py startup WORK/decks/tb_xo_startup_drive/assets/tb/xo/raw
```

Example: 1.05 Vpp at XI, 51 uW crystal drive, 0.55 ms startup. Margin 10.5, or 6.6 at the highest load capacitance.
