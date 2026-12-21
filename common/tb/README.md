# Device-level Spectre decks

| Deck | Gives | Analyzer |
|---|---|---|
| `tb_gmid_nmos_pmos.scs` | gm/ID tables for NMOS and PMOS | `analyze_gmid.py RAW` |
| `tb_mc_offset_template.scs` | Offset spread and yield | `analyze_mc.py RAW` |
| `tb_pvt_mc_wrapper_template.scs` | Supply and temperature sweep with saturation audit, batched Monte Carlo | `analyze_op_region.py RAW`, `analyze_mc.py RAW` |
| `tb_ring_process_mon.scs` | Ring-oscillator speed | `analyze_ring_mon.py RAW` |

```bash
python3 common/run_deck.py common/tb/tb_mc_offset_template.scs    # prints the results folder, RAW
```

Pins of your own circuit: `dut_mc_offset INP INN VDD VSS OUTP OUTN`, `dut_ring_inv IN OUT VDD VSS`.
