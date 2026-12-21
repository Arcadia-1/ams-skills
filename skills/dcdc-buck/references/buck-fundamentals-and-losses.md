# Buck power stage rules

Numbers refer to the operating point of the bundled decks: 3.3 V to 1.2 V, 2 MHz, 2.2 uH (80 mOhm), 10 uF (15 mOhm), 120 and
90 mOhm switches, 10 ns dead time, 5 to 500 mA.

## Values to check a simulation against

- Duty cycle in continuous conduction, with all resistive and body-diode drops:
  `D = (Vout + I*(Rdcr + Ron_ls) + 2*Vf*tdead*fsw) / (Vin - I*(Ron_hs - Ron_ls))`. At 300 mA this is 0.388, not the ideal 0.364.
- Inductor ripple 174 mA peak to peak. Continuous conduction ends at half of that, 87 mA.
- Output ripple: when `ESR*Cout` exceeds half of both the on and the off time, it equals `dIL * ESR`. When the ESR is small it is
  `dIL/(8*fsw*Cout) + dIL * ESR^2 * Cout * fsw / (2*D*(1-D))`. Do not add the two parts in quadrature. Here it is 2.6 mV.
- Gate-drive loss is `(Cg_hs + Cg_ls) * Vin^2 * fsw` and does not fall with load. Below 1 to 5 % load only a lower switching frequency helps.

## Dead time

- Zero or negative: both switches conduct and the supply current reaches several amperes. A 5 ns overlap costs 20 to 30 % of efficiency.
- 5 to 15 ns: enough margin for driver skew and the Miller plateau. The body diode takes `2*Vf*tdead*fsw/Vout` of the output
  power, 2.5 % at 10 ns here.
- 40 to 60 ns: the diode conducts for up to 24 % of the period, efficiency falls by more than 10 %, and reverse recovery adds loss.
- Check zero overlap in the fast cold corner and diode loss in the slow hot corner.

## Switch node

Input-loop inductance rings with the switch-node capacitance. Keep the bypass capacitor at the power pins and limit the
high-side turn-on speed with the driver resistance. Undershoot below ground injects minority carriers into the substrate.
