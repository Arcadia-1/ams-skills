# Verilog-A Pitfalls With Code

Each rule was checked by compiling a small module, unless it is marked as a language rule.

## Operators that hold state

`transition`, `slew`, `ddt`, `idt`, `idtmod`, `laplace_*`, `zi_*` and `absdelay` remember the past, so they must be
evaluated at every step. Do not place them in a branch that runs only sometimes.

```verilog
// Rejected
if (V(en) > vth) V(y) <+ transition(vh, 0, tr);
else             V(y) <+ 0;

// Accepted
target = (V(en) > vth) ? vh : 0.0;
V(y) <+ transition(target, 0, tr);
```

## Vector ports

Electrical vectors take a constant or `genvar` index. Integer variables may index `real` and `integer` arrays only.

```verilog
genvar k;
analog begin
    code = 0;
    for (k = 0; k < 4; k = k + 1)
        if (V(d[k]) > vth) code = code + (1 << k);
    for (k = 0; k < 4; k = k + 1)
        V(q[k]) <+ transition(((code >> k) & 1) ? vh : 0.0, 0, tr);
end
```

## Potential and flow on one branch

```verilog
V(y) <+ 1.0;
I(y) <+ 1m;   // y is now a current source; the 1 V contribution is gone
```

Into a 1 kohm load this gives -1 V instead of 1 V, with a warning only. For a source with output resistance, contribute
one kind: `V(y, gnd_ref) <+ vtarget - rout * I(gnd_ref, y);`.

## Events

- `cross` needs a change of sign. With an input held at 1 V from the start, `@(cross(V(a) - 0.5, +1))` never fires and
  `@(above(V(a) - 0.5))` does.
- `cross` fires just after the crossing, within its time tolerance. Pass `time_tol` when sampling a fast signal.
- Two events in the same step run in source order. Do not let one depend on a value the other has just written.
- Initialize each state variable with an assignment, not an increment. `initial_step` runs once per analysis, and the
  variables keep their values from the previous analysis. Use `@(initial_step("tran"))` for one analysis type.

## Phase and frequency

```verilog
phase = idtmod(freq, 0.0, 1.0);            // cycles, stays in [0, 1)
V(out) <+ vamp * sin(`M_TWO_PI * phase);
$bound_step(0.02 / freq);                  // about 50 points per cycle
```

Multiplying `$abstime` by a changing frequency also multiplies the past. For a tone swept from 1 to 2 MHz it produced
15 cycles where 7.5 were due. Without `$bound_step` an oscillator with a quiet output may be stepped over.

## State and periodic analyses

A variable that is assigned in an event and used later is hidden state. Transient and DC accept it; periodic
steady-state analysis stops with an error that names the variable. Two ways out: hold the state on an internal
electrical node, or, when the state truly repeats every period, add the attribute some simulators offer,
`(* ignore_hidden_state *)`, before `module`.

## Convergence

- `max`, `min`, `abs` and hard clamps have a kink. Inside a feedback loop use a smooth form such as
  `vmid + vswing * tanh((x - vmid) / vswing)`.
- Use `limexp()` for junction-like exponentials, and guard `ln()` and `sqrt()` against arguments at or below zero.
- Give every internal node a DC path.

## Noise (language rules)

- `white_noise(pwr)` takes a power density in V^2/Hz or A^2/Hz: `4 * `P_K * $temperature / r` for a resistor current.
- `flicker_noise(pwr, exp)` takes the power density at 1 Hz.
- Each call is an independent source. For correlated noise, contribute one source to an internal node and use that
  node's voltage twice.
- These functions act in small-signal noise analyses. For noise in a plain transient, add `$rdist_normal(seed, 0, s)`
  inside a `timer` event; its power then depends on the timer period.

## Names already taken

`disciplines.vams` defines the disciplines `electrical`, `thermal`, `magnetic`, `kinematic` and `rotational`. Defining
`thermal` again replaces the original with only a warning. Use the standard one: `thermal t; ... Temp(t)`, `Pwr(t)`.

## Files and random numbers

- Open files in `initial_step`, write inside events, close in `final_step`. Writes in the plain analog block repeat at
  every solver iteration.
- Draw random numbers inside events, and keep the seed in an `integer` that is not reset afterwards.
