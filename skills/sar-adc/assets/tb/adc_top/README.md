# Full ADC decks
Characterize a complete 10-bit SAR ADC at 50 MS/s.

| Deck | Measures | `analyze_adc_top.py` mode |
|---|---|---|
| `tb_sar_adc_fft.scs` | ENOB, SFDR, THD | `fft` |
| `tb_sar_adc_ramp_dnl.scs` | DNL, INL, missing codes, usable swing | `ramp` |
| `tb_sar_adc_twotone_imd.scs` | IMD2, IMD3 near Nyquist | `twotone` |
| `tb_sar_adc_trannoise_fft.scs` | Noise with a large and a small sine | `noise` |
| `tb_sar_adc_erbw_jitter.scs` | ENOB against input frequency, jitter | `erbw_jitter` |
| `tb_sar_adc_vref_droop.scs` | Reference droop with small and large decoupling | `vref_droop` |
| `tb_sar_adc_input_driver.scs` | Settling of a weak and a strong input driver | `input_driver` |
| `tb_sar_adc_psrr_cmrr.scs` | Supply and common-mode rejection | `psrr_cmrr` |
| `tb_ti_sar_mismatch.scs` | Spurs of 4 interleaved channels, calibration | `ti_sar` |

```spectre
subckt dut_sar_adc VIP VIN CLKS DOUT9 ... DOUT0 VDD VSS            // CLKS high: track
subckt dut_sar_adc_vref VIP VIN CLKS DOUT9 ... DOUT0 VREF VDD VSS  // tb_sar_adc_vref_droop only
```

```bash
python3 common/run_deck.py skills/sar-adc/assets/tb/adc_top/tb_sar_adc_fft.scs
python3 skills/sar-adc/assets/tb/adc_top/analyze_adc_top.py fft WORK/decks/tb_sar_adc_fft/assets/tb/adc_top/raw --m-bin 19
```

Example (behavioral ADC): 9.85 bits; 9.66 bits with 288 uV of kT/C noise (`noise --sigma-ktc-uv 288`).
