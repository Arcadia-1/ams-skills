# SAR logic deck
Check asynchronous SAR logic in a loop with a behavioral comparator and CDAC.

| Deck | Measures | Analyzer |
|---|---|---|
| `tb_sar_logic_timing.scs` | Pulse count, code, conversion time over 4 inputs | `analyze_sar_logic.py` |

```spectre
subckt dut_sar_logic CLKS DCMPP DCMPN CMPCK EOC DOUT9 ... DOUT0 \
    DCTRLP9 ... DCTRLP1 DCTRLN9 ... DCTRLN1 VDD VSS
// DCMPP and DCMPN reset low and one rises; DCTRLN[k]=1 when bit k is 1
```

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/sar_logic/tb_sar_logic_timing.scs
python3 skills/sar-adc/assets/tb/sar_logic/analyze_sar_logic.py WORK/decks/tb_sar_logic_timing/assets/tb/sar_logic/raw
```

Example (behavioral logic): all 4 frames pass, conversion 6.8 ns of 16 ns.
Repeat with a fast comparator (`cmp_td_min=15p cmp_td_rst=10p`) and a slow one (`cmp_td_min=120p cmp_tau=35p`).
