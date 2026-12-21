# Integer-N PLL decks

Verify a charge-pump PLL in closed loop. Only the lock deck needs a circuit; the others are built from `assets/va` models.

| Deck | Measures | `analyze_int_n_pll.py` mode |
|---|---|---|
| `tb_int_n_pll_ac_loop.scs` | Bandwidth, phase margin, peaking | `ac_loop` |
| `tb_int_n_pll_lock.scs` | Lock, settling, ripple | `lock` |
| `tb_int_n_pll_bandcal_lock.scs` | Band calibration and lock detector | `bandcal` |
| `tb_int_n_pll_ref_spur.scs` | Reference spur, by FFT and from ripple | `spur` |
| `tb_int_n_pll_psrr.scs` | Supply rejection at three frequencies | `psrr` |
| `tb_int_n_pll_noise_scaling.scs` | Jitter budget, margin over N and pump current | `noise_scaling` |

```spectre
subckt dut_int_n_pll FREF OUTP OUTN VCTRL VDD VSS
```

```bash
python3 common/run_deck.py skills/pll/assets/tb/int_n_pll/tb_int_n_pll_lock.scs
python3 skills/pll/assets/tb/int_n_pll/analyze_int_n_pll.py lock WORK/decks/tb_int_n_pll_lock/assets/tb/int_n_pll/raw
```

Example: locks to 1 GHz within 1 ppm; the error is below 0.1% after 0.86 us.
