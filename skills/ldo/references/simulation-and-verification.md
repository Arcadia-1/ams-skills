# LDO verification

Decks, metrics and circuit interfaces are listed in the [suite README](../assets/tb/README.md).

## Setup

- Spectre X with `+preset=cx` ignores `maxstep`, `errpreset` and the tolerances in a deck unless `-preset_override` is
  given. `common/run_deck.py` adds it.
- All decks with an output capacitor default to 2.2 uF and 200 mOhm, which suits the external-capacitor example. For a
  capless LDO set `cload` (for example 100p) and `resr` in every deck and shorten the times of the load-step deck. The
  external-capacitor example is unstable at 100 pF (phase margin -70 degrees), so do not mix the two.
- `tb_ldo_stb.scs` runs one load current. Run it at the minimum and the maximum load, or use the load and ESR grid.
- Spectre reports negative feedback as a loop gain with a negative real part at DC. The analyzer prints
  `negative_feedback` and gives no margin when it is false.

## Pitfalls

- Use a resistive load for startup and shutdown. An ideal current source pulls the disabled output below ground.
- Soft start too short: the inrush reaches the current limit, the error amplifier winds up, and the output overshoots.
- Foldback latch-up: with a constant-current load the short-circuit current must exceed the maximum load current.
  Otherwise the load line crosses the foldback curve near zero volts and the output never recovers.
- Brown-out: the overshoot appears when the pass device leaves triode, so the supply must recover with a fast edge.
- Small-signal PSRR misses slewing. Compare it with the 100 mV peak-to-peak ripple test (`dyn_psrr_db`).
- `t_recover` and `t_settle` are NaN when the output never settles inside the window.

## Targets

| Metric | Target | Worst corner |
|---|---|---|
| Phase margin | 60 degrees nominal, 45 worst case | Capless: lightest load, largest load capacitance, slow and hot. External capacitor: heaviest load at lowest and highest ESR |
| Gain margin | 10 dB | Heaviest load, fast and cold, low ESR |
| Dropout | below minimum input minus output | Heaviest load, slow and hot |
| Load and line regulation | below 1 to 5 mV/mA and 5 mV/V | Slow, lowest supply |
| Load-step undershoot | below 5 to 10 % of the output | Fastest edge, minimum to maximum load |
| Startup | monotonic, overshoot below 1 to 2 %, inrush below the current limit | Largest capacitor, fast and cold |
| Short circuit | foldback to 0.3 to 0.5 of the peak limit, clean recovery | Fast and cold for power, slow and hot for latch-up |
| Brown-out recovery | overshoot below 3 to 5 % | Fast supply edge, heavy load, fast and cold |
| Temperature drift | below 30 to 50 ppm per degree | |
| Shutdown leakage at 125 degrees | below 1 to 10 uA | Fast |
