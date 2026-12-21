# Shared files

- `run_deck.py`: runs one Spectre deck with its example circuit, or with yours (`--dut`, `--models`).
- `psf_utils.py`: reads Spectre PSF ASCII; FFT, DNL/INL, jitter, eye and S-parameter helpers.
- `models_generic_bsim4.scs`: synthetic `nch` / `pch`, 1.0 V. The default for example circuits.
- `models_sky130_minimal.scs`: SKY130 typical corner, 1.8 V, Apache-2.0.
- `models_asap7_minimal.scs`: ASAP7 FinFET typical corner, 0.7 V, BSD-3-Clause.
- [`tb/`](tb/README.md): device-level Spectre decks.
- [`ngspice/`](ngspice/README.md): runner and public models for the ngspice suites.

A Spectre X preset ignores the deck's `maxstep`, `errpreset` and tolerances unless `-preset_override` is given.
`run_deck.py` gives it; add it when you call Spectre yourself.
