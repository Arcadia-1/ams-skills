# Comparator decks
Characterize a clocked comparator.

| Deck | Measures | `run_cmp_tb.py --analyze` test |
|---|---|---|
| `tb_cmp_pss_pnoise.scs` | Noise, delay, reset time, tau, energy | `pss_pnoise` |
| `tb_cmp_trannoise.scs` | Noise and offset from decision counts | `trannoise` |
| `tb_cmp_delay.scs` | Delay and energy at one input | `delay` |
| `tb_cmp_offset.scs` | Offset; memory with `vpre=+/-100m n_cycles=36` | `offset` |
| `tb_cmp_kickback.scs` | Kickback on floating CDAC capacitors | `kickback` |

```spectre
subckt dut_cmp CMPCK DCMPN DCMPP VDD VIN VIP VSS  // VIP > VIN: DCMPP - DCMPN rises
// tb_cmp_pss_pnoise also reads the internal latch nodes I0.LP and I0.LM; V(LP) - V(LM) rises
```

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/comparator/tb_cmp_pss_pnoise.scs
python3 skills/sar-adc/assets/tb/comparator/run_cmp_tb.py --analyze pss_pnoise WORK/decks/tb_cmp_pss_pnoise/assets/tb/comparator/raw
```

Example (transistor StrongARM): noise 0.270 mV, delay 99 ps, tau 11 ps, 31 fJ. Transient noise gives 0.264 mV +/- 5 %.
For many corners and circuits, use `run_cmp_tb.py --config` (see `--help`).
