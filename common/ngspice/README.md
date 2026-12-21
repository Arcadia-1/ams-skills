# Shared ngspice foundation (`common/ngspice/`)

Runner, template renderer, parsers and public model cards for the ngspice suites
in [`sar-adc`](../../skills/sar-adc/assets/ngspice/README.md),
[`opamp-ota`](../../skills/opamp-ota/assets/ngspice/README.md) and
[`ldo`](../../skills/ldo/assets/ngspice/README.md). They need `ngspice` on `PATH`
and Python 3.9+ with `numpy`, `scipy` and `matplotlib`; no commercial license or PDK.

- `ngspice_core.py`: used by the small `ngspice_common.py` in each suite.
- `models/ptm180.lib`: PTM 180 nm, BSIM3v3 (`NMOS` / `PMOS`).
- `models/ptm45hp.lib`: PTM 45 nm HP, BSIM4 (`nmos` / `pmos`).

Logs, plots and rendered netlists go to `WORK/<suite>/` at the repository root.
Set `ANALOG_WORK_DIR` to write them elsewhere.

**Limits.** PTM cards are predictive models for learning and quick comparisons.
The 180 nm card carries no 1/f data, so flicker noise uses the simulator's BSIM3
defaults: treat every 1/f number and corner frequency as illustrative. Sign off
with the Spectre decks and your own PDK.
