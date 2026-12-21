# OTA and op amp in ngspice

License-free transistor-level runs on PTM 180 nm at 1.8 V. Sizing theory is in
`references/ota-topologies-and-sizing.md`; signoff decks are in
[`../tb/`](../tb/README.md). Setup, outputs and model limits:
[`common/ngspice`](../../../../common/ngspice/README.md).

| Suite | Circuit | All analyses | One analysis | Design variables |
|---|---|---|---|---|
| `five_transistor/` | NMOS-input 5T OTA | `run_ota.py` | `run_ota_dc.py`, `run_ota_ac.py`, `run_ota_noise.py` | `ota_common.py` |
| `two_stage/` | PMOS-input two-stage Miller op amp | `run_opamp.py` | `run_opamp_dc.py`, `run_opamp_ac.py`, `run_opamp_pz.py`, `run_opamp_noise.py` | `opamp_common.py` |

Default results with ngspice 46, useful as a check of your installation:

| | DC gain | Unity-gain frequency | Phase margin | Supply current |
|---|---|---|---|---|
| 5T OTA | 34.3 dB | 85.0 MHz | not reported | not reported |
| Two-stage | 64.3 dB | 13.7 MHz | 80.7 deg | 956 uA |

The two-stage default `CC = 12 pF` is deliberately conservative: the second pole sits
4.7 times above the unity-gain frequency.
