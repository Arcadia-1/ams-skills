# Current-steering DAC dynamics

`Nt = 2^N - 1` cells of output impedance `Z(f)` drive a load `RL` on each side.

## Output impedance

- Single ended: `HD2 = Nt*RL/(4*Z)`. Differential: `HD3 = (Nt*RL/(4*Z))^2`, provided the two sides match.
- For 10 bits, 50 Ohm and -72 dBc the cell needs 807 kOhm at the signal frequency. At 100 MHz that is 2.0 fF per cell.
- Above the pole of the cell HD3 rises 40 dB per decade and HD2 from side mismatch 20 dB per decade.
- Two tones: at equal amplitude per tone IM3 is 9.5 dB above HD3. Two tones that fill the same range are each 6 dB lower, which lowers IM3 by 12 dB in dBc, so it ends 2.5 dB below the full-scale HD3.

## Switch pair

- Both switches must never be off together. Cross NMOS gate drives at 60 to 65 % of the swing and PMOS at 35 to 40 %, so the common source moves by less than 20 to 50 mV.
- Limit the gate swing to what turns the switch off. Retime at every cell from a balanced clock tree.

## Glitch

- If the MSB is late by `dt` at mid scale the output is wrong by half of full scale: `E = 0.5 * Vfs(pp) * dt`. 100 ps on 1 V gives 50 pV*s.
- Mitigations in order of effect: 5 to 7 thermometer bits (16 to 64 times), local retiming to below 5 to 10 ps, return to zero (costs 6 dB of signal and raises jitter sensitivity).
- Rotating the cells (DWA) moves mismatch harmonics into high-pass noise. It helps in band only with oversampling. Random selection gives white noise instead.

## Layout

- Spread each cell over four quadrants to cancel linear and quadratic gradients, and add dummies on all sides.
- Separate the supply of the current sources from that of the latches and drivers. Route both outputs alike, because HD2 cancellation depends on it.
