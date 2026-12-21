# SAR ADC blocks in ngspice

| Script | Gives |
|---|---|
| `comparator/run_tran_strongarm_comp.py` | StrongARM waveform, noise, transfer curve, figure of merit (30 s) |
| `comparator/run_compare_wave.py` | StrongARM against a single-stage dynamic comparator |
| `comparator/run_*_sweep_plot.py`, `run_sweep_*.py` | Delay, regeneration time, power or noise against size, input or common mode |
| `bootstrap/run_tran_bts.py` | Gate boost and on-resistance of a bootstrapped switch against plain switches |

Sizes are in `comparator_common.py` (45 nm, 1 V) and `bootstrap_common.py` (180 nm, 1.8 V).
Example: the bootstrapped switch stays between 70 and 86 ohm over the input range.
