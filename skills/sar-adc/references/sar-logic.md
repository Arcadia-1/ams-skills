# Asynchronous SAR Logic

Signals follow [integration.md](integration.md). Comparator outputs `DCMPP` / `DCMPN` reset high and one falls.

## Conversion sequence

1. `CLKS` high: `STOP = 1`, `CMPCK = 0`, all bit latches precharged, bottom plates in the sampling state.
2. `CLKS` falls: `STOP` drops and `CMPCK = NOR(VALID_G, STOP)` rises for the MSB.
3. One `DCMP` output falls. The active slice latches it, updates its DAC switch and arms the next slice. In parallel
   `VALID_G = NAND(DCMPP, DCMPN)` rises, `CMPCK` falls, the comparator resets, `VALID_G` falls and `CMPCK` rises again.
4. The LSB slice finishes: `VALID_LSB` sets `STOP`, and the code is captured.

## Dynamic bit slice

- Precharge PMOS pair on `DOP` / `DON`, gated by `RSTN = INV(ENB_P)`.
- NMOS pass gates from `DCMPP` / `DCMPN` to `DOP` / `DON`, gated by `EN`. The critical path has no logic gate.
- Cross-coupled latch on `DOP` / `DON` with series foot switches gated by `VALID_L` and `RSTN`.
- `VALID_L = NAND(DOP, DON)`: this bit is decided.
- `EN = NOR3(ENB_P, VALID_G, VALID_L)`: open only when the previous bit is done, the comparator is in reset (so the
  slice cannot capture the previous decision) and this bit is undecided.
- `ENB_N = NAND(VALID_L, RSTN_G)`: arms the next slice.

This cell needs comparator outputs that reset high. For outputs that reset low, flip the whole cell: NMOS predischarge,
PMOS pass gates and a NOR for `VALID_L`. Changing only one part breaks both `VALID_G` and the latch.

## Clock ring and stop

```
VALID_G   = NAND2(DCMPP, DCMPN)
CMPCK     = NOR2(VALID_G, STOP)
VALID_LSB = INV(ENB_N<0>)
SR latch (NOR type): S = CLKS, R = VALID_LSB  ->  Q = 1 during conversion, QN = 0
run       = NOR3(CLKS, QN, VALID_LSB)
STOP      = INV(run)
RSTP      = INV(run)          // separate buffer: ENB_P of the MSB slice
RSTN_G    = INV(RSTP)
```

`VALID_LSB` must enter the NOR3 directly. With `NOR2(CLKS, QN)` the delay of the SR latch lets `VALID_G` clear first and
start an extra comparison.

If `RSTP` follows `STOP`, the slices reset right after the LSB. Capture `DOUT` on the rising edge of `STOP`. To hold
`DOP` / `DON` until the next sampling phase, derive `RSTP` from `CLKS` instead.

## Timing constraints

### CDAC settling against the loop

Both paths start when `DCMP` falls:

- loop: `VALID_G` rise, `CMPCK` fall, comparator reset, `VALID_G` fall, added delay, `CMPCK` rise;
- DAC: slice latch, switch driver, settling.

The loop must be the slower one, worst at the MSB. If it is not, add delay between `VALID_G` and `CMPCK`, or use
redundancy.

### VALID_L against EN

When `DCMP` falls, two paths close `EN`:

- wanted first: pass gate, `DOP` / `DON` falls, `VALID_L` rises and locks the latch;
- competing: `VALID_G` rises and closes `EN` directly.

If the second path wins, `EN` closes before the latch has the decision. The bit is compared twice or stored wrong.
The risk is highest at `ff` and after layout, when wiring slows `DOP` / `DON`.

- Drive the DAC switches through inverters so that `DOP` / `DON` stay lightly loaded.
- Taking `CMPCK` from the first inverter of the comparator, to save delay, shortens the loop and can turn this margin
  negative.
- Wider pass gates help little, since they also load `EN` and `DCMP`. Add a small delay on `VALID_G -> EN` only.
- Margin per bit: `t(EN falls) - t(VALID_L rises)`, positive in every corner with extracted parasitics.

### Ring drive

`VALID_G` drives all N slices and the `CMPCK` gate; the `CMPCK` gate drives the comparator tail and reset devices. At
hundreds of MS/s, minimum-size gates here can take more than half of the bit time. Sizes near X4 to X8 for `VALID_G` and
X8 to X12 for `CMPCK` have cut an 8-bit conversion by about 40 %. Check the race margin again after every change.

## Polarity to the DAC

For `VTOPP > VTOPN`, `DOP` stays high and `DON` falls. The P side must now step down, so `INV(DON)` controls the P-side
switch and `INV(DOP)` the N-side switch. Wiring P to P gives positive feedback.

The bundled behavioral logic expects comparator outputs that reset low, with one rising. To connect reset-high outputs,
invert and swap: `P = INV(DCMPN)`, `N = INV(DCMPP)`.

## Verification

1. DC inputs at both signs, near zero and near full scale, several conversions each: correct code, exactly N `CMPCK`
   pulses, none while `CLKS` is high, and a full-swing reset pulse.
2. Corners: conversion time against `(1 - D) / fs`, where `D` is the sampling duty cycle; delay of comparator, reset,
   `VALID_G` and `CMPCK` per bit; the `VALID_L` margin above, probed inside the cell. The deck shows this race only as
   wrong codes or pulse counts.
3. Coherent sine: count undecided bits over all trials. A conversion that spills into the next sampling phase comes
   out one sample late, and an FFT does not show it.
