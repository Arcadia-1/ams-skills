# LDO in ngspice

| Script | Gives |
|---|---|
| `run_ldo.py` | DC, loop gain, PSRR, noise and load step |
| `run_rcomp_sweep.py`, `run_ccomp_sweep.py`, `run_cout_sweep.py` | Phase margin against compensation or load capacitor |
| `run_theory_verification.py` | Hand formulas against simulation |
| `run_auto_design.py --vout 1.8 --iload 50` | First sizes, checked by an AC run |

Sizes are in `ldo_common.py` (180 nm, 2.3 V in, 1.8 V out, 100 mA).
Example: 51.7 dB loop gain, 58.6 deg phase margin, 57.3 dB PSRR.
