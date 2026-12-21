# Fractional-N PLL deck

Verify a PLL with a MASH 1-1-1 divider in closed loop. Set `mismatch=0.05` in the example to see noise folding.

| Deck | Measures | Analyzer |
|---|---|---|
| `tb_frac_n_pll_lock.scs` | Average ratio, ripple, in-band jitter and largest tone | `analyze_frac_n_pll.py` |

```spectre
subckt dut_frac_n_pll FREF OUTP OUTN VCTRL VDD VSS
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/frac_n_pll/tb_frac_n_pll_lock.scs
python3 skills/pll/assets/tb/frac_n_pll/analyze_frac_n_pll.py WORK/decks/tb_frac_n_pll_lock/assets/tb/frac_n_pll/raw
```

Example: -0.09 ppm error, 0.51 ps in-band jitter with matched currents, 3.4 ps with 5% mismatch.
