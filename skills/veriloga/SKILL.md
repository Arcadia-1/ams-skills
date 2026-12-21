---
name: veriloga
description: >
  Write, review or repair Verilog-A behavioral modules (.va). Use for language-level questions:
  contributions and branches, analog operators inside conditionals, cross/above/timer events,
  vector ports and genvar loops, state variables, phase accumulation, noise functions, and models
  that compile but give wrong or non-convergent results. Self-contained language guidance; it does
  not run a simulator.
---

# Verilog-A Language Authoring

## Order of work

1. Fix the interface: ports, directions, disciplines, parameters with ranges.
2. Keep three kinds of code apart: events update variables, plain assignments derive values,
   contributions (`<+`) drive branches. Every output is driven outside events and conditionals.
3. Check the module against the table below before returning it.

Return complete source unless a patch is asked for, then list the ports and parameters a user must set.

## Mistakes that cost the most time

| Mistake | What happens | Write instead |
|---|---|---|
| `transition()`, `ddt()`, `idt()`, `slew()`, `laplace_*()` inside `if`, `case` or an event | Compile error, or lost operator state | Pick the target value in the conditional; keep one operator outside it |
| `V(d[i])` with an integer `i` | Compile error in strict compilers | `genvar` loop, or write the bits out |
| `V(b) <+` and `I(b) <+` on the same branch | The branch turns into the last kind; the other contribution is dropped, often with only a warning | One kind per branch; add a series branch if both are needed |
| Output driven by a variable without `transition()` | Instant jumps, tiny time steps, no convergence | `V(y) <+ transition(q, td, tr, tf)` |
| `transition()` around a continuously moving value | Breakpoints at every step, wrong delay | `slew()`, a filter, or nothing |
| `@(cross())` used to set the starting state | A level that is already high never triggers it | `@(above())`, or read the level in `@(initial_step)` |
| `sin(2*pi*f*$abstime)` with a varying `f` | Wrong frequency | `sin(2*pi*idtmod(f, 0, 1))` |
| `1/2` in a real expression | Integer division, gives 0 | `1.0/2` |

`references/pitfalls.md` has the code for each case and the less common traps: state carried between
analyses, hidden state in periodic analyses, noise units, step control, redefined disciplines.

Start from `assets/template.va`. `assets/examples/` holds one small module per language construct.
