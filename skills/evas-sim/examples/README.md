# EVAS examples

```bash
cd data-converter/dac_therm_16b
python analyze_dac_therm_16b.py    # simulate and plot
python validate_dac_therm_16b.py   # check the waveform
```

Needs `evas-sim`, `numpy` and `matplotlib`. `manifest.json` lists the 15 groups. `bootstrap_nol` has no analysis script:
run `evas simulate tb_bootstrap_nol.scs -o ../../../output/bootstrap_nol` first.
