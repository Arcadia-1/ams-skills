# PFD and charge-pump decks

Characterize the phase detector and pump. The example is a behavioral PFD with a transistor pump.

| Deck | Measures | `analyze_pfd_cp.py` mode |
|---|---|---|
| `tb_pfd_cp_transfer.scs` | Gain, Up/Down mismatch, dead zone in 5 ps steps | `transfer` |
| `tb_cp_compliance_mismatch.scs` | Mismatch, output resistance, compliance range | `compliance` |

```spectre
subckt dut_pfd_cp FREF FDIV IOUT VDD VSS
subckt dut_cp UP DN IOUT VDD VSS  // compliance deck
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/pfd_cp/tb_pfd_cp_transfer.scs
python3 skills/pll/assets/tb/pfd_cp/analyze_pfd_cp.py transfer WORK/decks/tb_pfd_cp_transfer/assets/tb/pfd_cp/raw
```

Example: 99 uA, -0.5% mismatch at mid-supply, lowest local slope 99% of nominal, no dead zone.
