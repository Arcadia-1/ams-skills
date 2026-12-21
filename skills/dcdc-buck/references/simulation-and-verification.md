# Buck verification

Decks, metrics and circuit interfaces are listed in the [suite README](../assets/tb/README.md).

## Pitfalls

1. Average power over a whole number of switching cycles after settling. A window with a fraction of a cycle changes efficiency by up to 5 %.
2. Let the output settle before reading loss. A drift of 10 mV in 5 us on 10 uF looks like 24 mW. Settle an open-loop filter for five
   time constants, about 100 us here. A negative loss in the results means the run had not settled.
3. Give transistor power switches their drain and source areas (`ad`, `as`, `pd`, `ps`). With zero area there is no body diode and the switch node
   falls far below -0.75 V in the dead time.
4. Use a resistive load for a cold start. An ideal current source pulls the output below ground before the converter is enabled.
5. Strobe the output at a whole fraction of the switching period, so that the switching spurs fall on FFT bins. The deck takes 32 points per cycle over 32 cycles.
6. Spectre X with `+preset=cx` ignores `maxstep`, `errpreset` and the tolerances in a deck unless `-preset_override` is given.
   `common/run_deck.py` adds it.
7. Spectre reports negative feedback as a loop gain with a negative real part at DC. The analyzer prints `negative_feedback` and fails the corner when it is false.

## Checking the testbench itself

- Soft start with `t_ss=5u` instead of `80u` must reach the 850 mA current limit and overshoot.
- Loop with `r_comp=50 c_comp=500p c_hf=100p` must give `stb_pass` false.
- Dead time of -5 ns must give `deadtime_safe` false.

## Targets

| Metric | Target | Worst corner |
|---|---|---|
| Efficiency | 88 to 93 % peak, 85 to 90 % at full load | Slow and hot; light load at high input voltage |
| Output ripple | below 1 to 2 % of the output | Highest input, smallest capacitance under DC bias, highest ESR when cold |
| Switch node | above -1.0 V, and below the device rating | Highest input and load, fast and cold, largest input inductance |
| Soft start | monotonic, overshoot below 2 %, peak current below 0.7 of the limit | Largest capacitor, shortest ramp, light load |
| Load step | within 3 to 5 % of the output | Smallest capacitor, largest inductor, slow and hot |
| Loop | phase margin 50 to 60 degrees, 45 worst case; gain margin 10 dB | Lowest input (largest duty cycle) and highest input, both ends of capacitance and ESR |
| Short circuit | peak current at the limit, full recovery | Highest input, fast and cold |
| Dead time | no shoot-through | Fast and cold; diode loss in slow and hot |
