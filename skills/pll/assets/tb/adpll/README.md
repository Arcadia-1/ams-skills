# All-digital PLL deck

Verify a TDC-based or bang-bang loop, integer-N or fractional-N.

| Deck | Measures | Analyzer |
|---|---|---|
| `tb_adpll_lock.scs` | Lock, settling, tuning-word wander | `analyze_adpll.py` |

```spectre
subckt dut_adpll FREF OUTP OUTN FTW TDC_OUT VDD VSS  // FTW and TDC_OUT carry the code as a voltage
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/adpll/tb_adpll_lock.scs
python3 skills/pll/assets/tb/adpll/analyze_adpll.py WORK/decks/tb_adpll_lock/assets/tb/adpll/raw
```

Example: settles to 0.2% in 1.0 us, 6 ppm mean error, 0.7 LSB tuning-word wander.
