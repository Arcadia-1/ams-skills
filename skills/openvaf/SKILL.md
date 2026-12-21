---
name: openvaf
description: >
  Compile Verilog-A device models with OpenVAF and simulate them in ngspice through OSDI. Use to
  compile a .va file, load an .osdi model, write the ngspice netlist for it, install the toolchain,
  or debug "couldn't be loaded", "unrecognized parameter" or a silently ignored instance. For
  compact models such as MOSFETs, BJTs, diodes, varactors and nonlinear resistors, not for clocked
  or event-driven behavior.
---

# OpenVAF With ngspice

OpenVAF compiles the analog subset used by compact models: currents and charges written with `I() <+`, `ddt()`,
`limexp()`, noise functions and parameters. It rejects `cross`, `above`, `transition`, `slew`, `laplace_*`,
`absdelay`, arrays, `genvar` and file I/O; use the `evas-sim` skill or Spectre for models that need them.
`references/supported_features.md` has the full list.

## Compile and run

```bash
openvaf mymodel.va        # writes mymodel.osdi
ngspice -b test.spice
```

```spice
* I-V of a compiled model
V1 in 0 DC 1
N1 in 0 m1
.model m1 mymodule r=1k
.control
pre_osdi ./mymodel.osdi
dc V1 0 5 0.01
print -i(V1)
.endc
.end
```

## Rules that fail silently or with a misleading message

| Rule | Otherwise |
|---|---|
| Load with `pre_osdi`, not `osdi` | The netlist is parsed before the model exists |
| Start instance names with `N` | ngspice takes `R...` or `M...` for its own devices |
| `.model NAME mymodule` uses the Verilog-A module name exactly | "unrecognized parameter" |
| Do not name a module `resistor`, `capacitor`, `diode`, `nmos` or `pmos` | It clashes with a built-in |
| Write the path with `./` or in full | A bare name is searched in ngspice's own library folder |
| Match the OSDI versions of compiler and ngspice | Wrong results or a crash; see `references/troubleshooting.md` |

`references/install.md` covers Linux and Windows, including the linker problem on Windows. `assets/` has compiled-model
examples with netlists: resistor, square-law MOSFET and varactor, plus smooth comparator and step, ramp and pulse
sources written without events.
