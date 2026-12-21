# SerDes testbenches

Each suite README lists its decks, pins and run command. Every deck runs as shipped with `dut_example.scs`.

- [channel](channel/README.md): S-parameters, TDR, pulse response, crosstalk, baseline wander
- [tx_ffe](tx_ffe/README.md): return loss, termination, FFE, edges, skew, SNDR
- [ctle_vga](ctle_vga/README.md): peaking, noise, linearity, eye, offset calibration
- [slicer_dfe](slicer_dfe/README.md): slicer thresholds, noise, timing, kickback; 3-tap DFE
- [sslms](sslms/README.md): sign-sign LMS adaptation
- [tcoil](tcoil/README.md): bridged T-coil and RX mode conversion
- [cdr](cdr/README.md): phase detector, interpolator, jitter transfer and tolerance, frequency offset
- [pam4](pam4/README.md): RLM, DFE and a full PAM4 link
- [clocking_jitter](clocking_jitter/README.md): duty cycle, I/Q error, supply-induced jitter, bathtub
- [link_top](link_top/README.md): full NRZ link
