# POR and BOR rules

## Architecture limits

- An RC delay with an inverter is not a POR. On a ramp of 10 ms to 10 s the capacitor follows the supply, the delay disappears, and a
  shallow brown-out is not detected at all.
- A threshold built from `Vthn + |Vthp| + Vov` is good to 5 to 15 %. For 1.5 to 3 % use a comparator against a bandgap.
- In the bandgap version switch a ladder segment with the output. The hysteresis `VBG*(1/k_rise - 1/k_fall)` then tracks the reference.

## Hysteresis

- Releasing reset starts the load current, which pulls the supply down by `dI * Rpdn`. If this exceeds the hysteresis, reset re-asserts and the system
  chatters.
- `Vhys >= dI*Rpdn + ripple(pp) + 6 sigma of the comparator offset + margin`. Typical values are 60 to 150 mV on a 1.8 V rail.
- Order of levels in every corner: retention maximum, falling threshold, rising threshold, minimum operating supply.

## Below the device threshold

Between 0 V and about 0.5 V no pull-down conducts, and coupling through the output PMOS can lift `RSTB` to 200 to 400 mV on a fast ramp.

- A bleed resistor of 5 to 20 MOhm from `RSTB` to ground holds it down but costs 90 to 360 nA at 1.8 V once released. Gate it off after release.
- A zero-threshold NMOS conducts from 50 mV of supply, but it does not turn off at zero gate-source voltage. Put an
  enhancement device in series, or its leakage exceeds the nA budget.
- Make the output NMOS 2 to 4 times as wide as the PMOS and keep the PMOS drain capacitance small.

## Deglitching

- An RC filter that must fall to half its value detects pulses longer than `0.69 * tau`. With 3.5 us it rejects 1.5 us and trips on 5 us.
- Rejection depends on depth as well as width: a deep dip discharges the filter faster.
- Recover the filter much faster than it discharges. Otherwise repeated short dips add up to a false trip.

## Release timer

- A supply dip during the delay must discharge the timing capacitor in under 100 ns, so that the full delay restarts.
- 50 nA into 1 pF up to 1 V gives 20 us.

## Supply current

Read it on a flat supply, not on a ramp, where `C*dV/dt` hides it. Repeat at 125 degrees in the fast corner, where leakage can exceed a 150 nA budget.
