# Current-steering DAC decks
Characterize a 10-bit differential DAC into 50 Ohm loads.

| Deck | Measures | `analyze_cs_dac.py` mode |
|---|---|---|
| `tb_dac_static_dnl_inl.scs` | DNL and INL over 1024 codes | `static` |
| `tb_dac_dynamic_sfdr.scs` | SFDR and ENOB, or IM3 with `sig_mode=1` | `dynamic`, `twotone` |
| `tb_dac_glitch_settle.scs` | Major-carry glitch and settling | `glitch` |
| `tb_dac_sfdr_vs_fin.scs` | SFDR at four frequencies up to Nyquist | `sfdr_sweep` |
| `tb_dac_psrr_jitter.scs` | Supply ripple and clock jitter | `psrr_jitter` |
| `tb_dac_output_compliance.scs` | Compliance limit, HD2 with 2 % load mismatch | `compliance` |
| `tb_dac_dem_mismatch.scs` | Mismatch spurs with and without cell rotation | `dem` |

```spectre
subckt dut_cs_dac DIN9 DIN8 DIN7 DIN6 DIN5 DIN4 DIN3 DIN2 DIN1 DIN0 VDD VSS IOUTP IOUTN
subckt dut_cs_dac_clk DIN9 .. DIN0 CLK VDD VSS IOUTP IOUTN         // jitter deck
subckt dut_cs_dac_dem DIN9 .. DIN0 CLK DEM_EN VDD VSS IOUTP IOUTN  // rotation deck
```

```bash
python3 common/run_deck.py skills/dac/assets/tb/current_steering/tb_dac_glitch_settle.scs
python3 skills/dac/assets/tb/current_steering/analyze_cs_dac.py glitch WORK/decks/tb_dac_glitch_settle/assets/tb/current_steering/raw
```

Example (behavioral): glitch 0.82 pV*s, INL 0.12 LSB, SFDR 77 dB at 22 MHz and 67 dB at 88 MHz.
