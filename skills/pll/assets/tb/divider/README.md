# Divider decks

Check a divider cycle by cycle. The example is a transistor TSPC divide-by-4 and a behavioral MASH 1-1-1 divider.

| Deck | Measures | `analyze_divider.py` mode |
|---|---|---|
| `tb_div_max_toggle.scs` | Wrong cycles, duty and edges at 1.5 to 6 GHz | `toggle --n-target 4` |
| `tb_div_func_mmd.scs` | Average and per-cycle ratio at 1 GHz | `func --n-expected 20.1015625` |

```spectre
subckt dut_divider CLK_IN CLK_OUT VDD VSS
subckt dut_mmd CLK_IN CLK_OUT VDD VSS  // functional deck; integer or fractional
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/divider/tb_div_max_toggle.scs
python3 skills/pll/assets/tb/divider/analyze_divider.py toggle WORK/decks/tb_div_max_toggle/assets/tb/divider/raw --n-target 4
```

Example: no wrong cycle at any of the four frequencies, so 6 GHz is a lower bound for the maximum.
