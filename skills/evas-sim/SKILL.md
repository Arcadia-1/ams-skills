---
name: evas-sim
description: >
  Simulate voltage-mode, event-driven Verilog-A models with EVAS (pip package evas-sim), without a
  commercial license. Use to run or lint a .va model or a Spectre .scs testbench around behavioral
  models, check whether a model fits EVAS, install evas-sim, or read tran.csv and strobe.txt. Suits
  clocked logic, SAR control, comparators, DACs, calibration and stimulus models. Not for
  transistors, currents, AC or noise analysis.
---

# EVAS Verilog-A Simulation

EVAS runs clocked and event-driven models without a matrix solver. Statements here were checked with evas-sim 0.8.7;
0.8 is stricter than earlier releases.

## Does the model fit?

| Fits | Does not fit |
|---|---|
| `V(...) <+`, `V(a,b)`, `transition()`, `slew()` | `I(...) <+`, current probes, charge |
| `cross`, `above`, `timer`, `initial_step`, `final_step` | Transistors, R/C networks, KCL |
| Integer and real state, functions, file I/O, `$random` and `$rdist_*` | AC, DC sweep, noise analysis of a circuit |
| `ddt`, `idt`, `idtmod`, `laplace_*` as transient approximations | Spectre `subckt` hierarchy |

Use Spectre, or OpenVAF with ngspice for current-based device models (`openvaf` skill), when a model falls on the right.

## Run

```bash
uv tool install evas-sim            # or: pip install evas-sim
evas lint model.va --spectre-strict # find what Spectre would reject
evas simulate tb.scs -o output/run1
```

`tran.csv` holds time in seconds and the saved signals; `strobe.txt` holds `$strobe` output. Read `tran.csv` for
decisions, not the plot.

## Testbench rules

- Save signals by name: `save vin clk dout\<3\>:0`. An empty `tran.csv` usually means nothing was saved.
- Connect ports by position, and write bus bits out one by one, highest first. Ranges work only in `save`.
- Put a PWL list on one line, or end each line but the last with `\`.
- Give clocks real edges, for example `rise=10p fall=10p`, matched to the model's transition time.
- Spectre-only statements such as `info` are ignored, so one deck can serve both simulators.

## When a run fails

| Message or symptom | Cause |
|---|---|
| `transition() contribution is inside a conditional` | Choose the target first; keep one `transition()` outside the `if` |
| `undefined discipline 'electrical'` | Add the two standard `include` lines |
| `dynamic_state_array_access` | A state array is indexed at run time. Pack bits into an integer, or write the indices out |
| All outputs are 0 | The model drives current, which EVAS does not solve |
| EVAS passes, Spectre rejects | Run `evas lint --spectre-strict`; the usual cause is `V(d[i])` with an integer index |

A pass here shows that the logic and timing are right. It does not show electrical behavior.

## Examples

`examples/README.md` lists 15 runnable groups. Each has a testbench, an `analyze_*.py` that simulates and plots, and
most have a `validate_*.py` that checks the waveform. Copy the closest one.
