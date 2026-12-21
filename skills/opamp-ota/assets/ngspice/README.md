# OTA and op amp in ngspice

| Script | Circuit | Example result |
|---|---|---|
| `five_transistor/run_ota.py` | 5T OTA | 34.3 dB, 85 MHz |
| `two_stage/run_opamp.py` | Two-stage Miller op amp | 64.3 dB, 13.7 MHz, 81 deg, 956 uA |

Single analyses: `run_ota_{dc,ac,noise}.py`, `run_opamp_{dc,ac,pz,noise}.py`. Sizes are in `ota_common.py` and
`opamp_common.py` (180 nm, 1.8 V).
