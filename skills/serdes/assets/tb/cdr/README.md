# Clock and data recovery

Checks the CDR blocks and the closed loop at 10 Gb/s. The example blocks are behavioral.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_bbpd_transfer.scs` | detector polarity and dead zone | `bbpd` |
| `tb_pi_linearity.scs` | interpolator DNL and INL | `pi` |
| `tb_cdr_jtol.scs` | tracking error and jitter transfer at 20 MHz | `jtol` |
| `tb_cdr_jtol_mask.scs` | the same at four frequencies | `jtol_mask` |
| `tb_cdr_ppm_wrap.scs` | +1000 ppm offset with phase wraps | `ppm_wrap` |

```spectre
subckt dut_bbpd     INP INN CLKP CLKN VDD VSS UP DN DOUT
subckt dut_cdr_loop UP DN CLK VDD VSS VCODE FREQ_MON
subckt dut_pi       CKI_P CKI_N CKQ_P CKQ_N VCODE VDD VSS CLKP CLKN
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/cdr/tb_cdr_jtol.scs
python3 skills/serdes/assets/tb/cdr/analyze_cdr.py jtol WORK/decks/tb_cdr_jtol/assets/tb/cdr/raw
```

Example: dead zone 10 mUI, DNL 0.42 LSB, INL 0.84 LSB, corner 121 MHz, 1005 ppm recovered; no errors (BER bound 0.7e-3 to 4e-3).
