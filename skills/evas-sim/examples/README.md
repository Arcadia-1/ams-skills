# EVAS Example Library

Run an example from its folder, then check it:

```bash
cd data-converter/dac_therm_16b
python analyze_dac_therm_16b.py    # simulates, writes ../../../output/dac_therm_16b/
python validate_dac_therm_16b.py   # checks the waveform
```

The scripts need the `evas-sim`, `numpy` and `matplotlib` packages in the same Python environment.

| Folder | Examples |
|---|---|
| `data-converter/` | ideal 4-bit ADC and DAC, static code driver, clocked binary DAC, thermometer DAC, 8-bit weighted SAR ADC |
| `comparator/` | ideal, delay, StrongARM-like and offset-search comparators |
| `digital-logic/` | clock divider, gates and flip-flop, PRBS-31 source |
| `calibration/` | data-weighted-averaging pointer, with and without overlap |
| `stimulus/` | burst clock, noise, ramp, non-overlapping bootstrap clocks |
| `measurement/` | dither-based gain extraction and its convergence |

`manifest.json` is the index with the default testbench of each group. `stimulus/bootstrap_nol` has no analysis
script: run `evas simulate tb_bootstrap_nol.scs -o ../../../output/bootstrap_nol`, then its validator.
