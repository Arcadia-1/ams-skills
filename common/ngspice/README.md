# ngspice helpers

`ngspice_core.py` runs the ngspice suites in the `sar-adc`, `opamp-ota` and `ldo` skills. They need ngspice and Python
with `numpy`, `scipy` and `matplotlib`. Output goes to `WORK/<suite>/`, or to `ANALOG_WORK_DIR`.

`models/` holds public predictive cards for 180 nm and 45 nm. The 180 nm card has no 1/f data, so flicker results use
simulator defaults and are only illustrative.
