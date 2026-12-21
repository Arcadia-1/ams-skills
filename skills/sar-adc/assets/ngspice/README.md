# SAR ADC blocks in ngspice

License-free transistor-level runs of two SAR ADC blocks. Theory and sizing are in
`references/comparator.md` and `references/bootstrap_switch.md`; signoff decks are in
[`../tb/`](../tb/README.md). Setup, outputs and model limits:
[`common/ngspice`](../../../../common/ngspice/README.md).

## `comparator/`: StrongARM, PTM 45 nm HP, 1.0 V, 1 GHz

| Task | Script |
|---|---|
| Waveform, noise and ramp together (about 30 s) | `run_tran_strongarm_comp.py` |
| One of them | `run_tran_strongarm_wave.py`, `run_tran_strongarm_noise.py`, `run_tran_strongarm_ramp.py` |
| Decision time, regeneration time constant or power against device width | `run_tcmp_sweep_plot.py`, `run_tau_sweep_plot.py`, `run_power_sweep_plot.py` |
| Decision time against input amplitude | `run_sweep_input_amplitude.py` |
| Noise against common mode, noise bandwidth or test amplitude | `run_sweep_vcm.py`, `run_sweep_noise_bw.py`, `run_sweep_k_valid.py` |
| StrongARM against Miyahara waveforms | `run_compare_wave.py` |
| High common-mode diagnosis | `diag_high_vcm.py` |

Widths, clock and common mode are globals in `comparator_common.py`. Input noise is an
injected stimulus (`NOISE_NA`, `NOISE_BW`), extracted as `sigma = Vin / probit(P(1))`
over 1000 cycles, so it varies by several percent between runs.

## `bootstrap/`: bootstrapped sampling switch, PTM 180 nm (1.8 V) and 45 nm (1.0 V)

| Task | Script |
|---|---|
| Waveform and on-resistance | `run_tran_bts.py` |
| Gate boost waveform | `run_tran_bts_wave.py` |
| On-resistance against input: NMOS, PMOS, CMOS, bootstrapped, both nodes | `run_tran_bts_ron.py` |

Widths and the boost capacitor are in `bootstrap_common.py`. With the defaults at
180 nm, on-resistance stays between about 70 and 86 ohm over the whole input range.
