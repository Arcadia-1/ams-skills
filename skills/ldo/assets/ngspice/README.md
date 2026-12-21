# PMOS-pass LDO in ngspice

License-free transistor-level run on PTM 180 nm: 2.3 V in, 1.8 V out, 100 mA, 1 uF.
Theory and sizing are in `references/ldo-architectures-and-sizing.md` and
`references/stability-psrr-noise.md`; signoff decks are in [`../tb/`](../tb/README.md).
Setup, outputs and model limits: [`common/ngspice`](../../../../common/ngspice/README.md).

| Task | Script |
|---|---|
| DC, AC, noise and load step together | `run_ldo.py` |
| One of them | `run_ldo_dc.py`, `run_ldo_ac.py`, `run_ldo_noise.py`, `run_ldo_tran.py` |
| Phase margin against compensation or load capacitor | `run_rcomp_sweep.py`, `run_ccomp_sweep.py`, `run_cout_sweep.py` |
| Hand formulas against simulation | `run_theory_verification.py` |
| First sizing from output voltage and load | `run_auto_design.py --vout 1.8 --iload 50` |

`run_auto_design.py` sizes the feedback divider, pass device and compensation, then
checks them with an AC run. It does not resize the error amplifier; edit
`ldo_common.py` for that.

Default results with ngspice 46: 51.7 dB loop gain, 1.18 MHz unity-gain frequency,
58.6 deg phase margin, 57.3 dB DC PSRR, 22.9 mV undershoot for a 0 to 100 mA step.

| Change | Improves | Costs |
|---|---|---|
| Wider input pair | regulation, PSRR, noise, offset | phase margin |
| Wider pass device | dropout, regulation, PSRR | phase margin, through its gate capacitance |
| Longer mirror load | gain, 1/f noise, offset | speed |
| Larger compensation capacitor | phase margin | high-frequency PSRR and load response |
