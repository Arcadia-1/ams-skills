---
name: serdes
description: >
  NRZ/PAM4 wireline link design and Spectre X verification. Use for channel
  S-parameters, TDR, pulse response, crosstalk; TX drivers, FFE; CTLE, VGA,
  offset calibration; slicers, DFE, sign-sign LMS; T-coils; CDR, phase
  interpolators, jitter tolerance; PAM4 RLM; clock duty-cycle or I/Q error,
  supply-induced jitter, bathtubs; baseline wander; nport causality; or
  full-link runs. Bundles testbenches, analyzers and Verilog-A models.
---

# SerDes / Wireline

Electrical NRZ and PAM4 links at 10-56 Gb/s, from TX driver to recovered data. Not covered: clock-multiplying PLLs
(see the pll skill), protocol logic, forward error correction and optical front ends.

| Task | Read or run |
|---|---|
| Split equalization, channel loss, pulse response, crosstalk, baseline wander, T-coil | `references/serdes-architecture-and-channel.md`, `assets/tb/channel/`, `assets/tb/tcoil/` |
| TX driver type, FFE weights, return loss, skew, SNDR | `references/tx-cml-vml-and-ffe.md`, `assets/tb/tx_ffe/` |
| CTLE and VGA peaking, noise, linearity, offset calibration | `references/rx-ctle-vga-and-offset.md`, `assets/tb/ctle_vga/` |
| Slicer timing, noise, hysteresis, kickback; DFE; LMS adaptation | `references/dfe-slicer-and-sslms.md`, `assets/tb/slicer_dfe/`, `assets/tb/sslms/` |
| CDR, phase interpolator, jitter tolerance | `references/cdr-pam4-and-clocking.md`, `assets/tb/cdr/` |
| PAM4 levels, RLM, PAM4 DFE | `references/cdr-pam4-and-clocking.md`, `assets/tb/pam4/` |
| Duty cycle, I/Q error, supply-induced jitter, bathtub | `references/cdr-pam4-and-clocking.md`, `assets/tb/clocking_jitter/` |
| Whole NRZ link | `assets/tb/link_top/` |
| Presets, solver settings, error-count bounds, pass criteria | `references/simulation-and-verification.md` |

## Costly mistakes

- Running with a plain `+preset=cx`: it ignores the deck's `maxstep` and tolerances. Add `-preset_override`.
- Reading zero errors in a few hundred bits as a BER. It only bounds the BER near 3/N.
- Judging a closed eye by waveform sign. Sort the traces by the bit that was sent.
- Using `interp=rational` for a long Touchstone channel. Use `interp=bbspice passivity=fit_enforce`.
- Letting the generator hold a differential level at `t = 0` in an AC-coupled link. It precharges the capacitors.
- Trusting a DONE flag alone. An adaptation loop at its clamp or a saturated offset code is not converged.

## Run a deck

```bash
python3 common/run_deck.py skills/serdes/assets/tb/channel/tb_channel_sbr_eye.scs
python3 skills/serdes/assets/tb/channel/analyze_channel.py sbr_eye WORK/decks/tb_channel_sbr_eye/assets/tb/channel/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
