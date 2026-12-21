# Verilog-A models

Parameters and polarity are in each file header.

`behavioral_10b/`, 10 bits with adjustable errors:
- `va_cdac_10b_diff.va`: CDAC, Vcm-based or monotonic
- `va_cdac_10b_redundant.va`: 11-trial redundant CDAC
- `va_cmp_dynamic.va`: comparator with offset, noise, delay, kickback
- `va_sar_logic_10b_async.va`, `va_sar_logic_11b_red.va`: asynchronous logic
- `va_dac_10b_diff.va`: output code to voltage
- `va_bootstrap_sw.va`: bootstrapped or plain sampling switch
- `va_code_ramp_10b.va`: code sweep for the static CDAC test
- `va_vref_buffer.va`, `va_input_driver.va`: reference and input drivers
- `va_clk_jitter.va`: sampling-edge jitter

`tutorial_4b/`: ideal 4-bit blocks for teaching.
