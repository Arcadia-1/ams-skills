# Channel

Characterizes a 100 ohm differential channel. The example is the bundled 0.5 m `mtline` model.

| Deck | Measures | Analyzer mode |
|---|---|---|
| `tb_channel_sp_tdr.scs` | SDD21, SDD11; impedance over time | `sp`, `tdr` |
| `tb_channel_sbr_eye.scs` | cursors and PRBS-7 eye | `sbr_eye` |
| `tb_channel_nport_s4p.scs` | same for a Touchstone file, plus causality | `nport_s4p` |
| `tb_channel_xtalk_fext_next.scs` | eye loss from FEXT and NEXT | `xtalk` |
| `tb_channel_blw_cid.scs` | baseline wander after 64 equal bits | `blw_cid` |

```spectre
subckt dut_channel INP INN OUTP OUTN VSS
```

```bash
python3 common/run_deck.py skills/serdes/assets/tb/channel/tb_channel_sbr_eye.scs
python3 skills/serdes/assets/tb/channel/analyze_channel.py sbr_eye WORK/decks/tb_channel_sbr_eye/assets/tb/channel/raw
```

Example: SDD21 -14.1 dB at 5 GHz, h0 150 mV, h1 84 mV, eye closed by 52 mV; wander 99 mV against 103 mV from theory.
