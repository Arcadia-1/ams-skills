# Op amp and OTA verification

Decks, metrics and circuit interfaces are listed in the [suite READMEs](../assets/tb/README.md).

## Simulator settings

- Spectre X with `+preset=cx` ignores `maxstep`, `errpreset` and the tolerances written in a deck, and only prints a warning.
  Add `-preset_override` to honor them. `common/run_deck.py` does this. THD below -90 dB and glitch or ringing tests depend on it.
- Use `stb` with `iprobe`, or with the `diff_stb_probe` balun, for loop gain, phase margin and gain margin. Breaking
  the loop with a large inductor and capacitor changes the loading and misses feedback through the Miller capacitor.
- Spectre reports negative feedback as a loop gain with a negative real part at DC. The analyzers print
  `negative_feedback` and give no margin when it is false.
- A `dc` inside `sweep { }` restarts from scratch at each point. Without `restart=no` a high-gain loop can land on
  another solution near zero output and show a false dip in gain or swing.

## DC servo for open-loop measurements

- 1 GOhm with 1 F has a corner of 0.16 nHz, so the amplifier is open loop from 1 Hz while its bias stays closed.
  Use it for CMRR, PSRR, output resistance, input impedance and gm.
- Do not use 1 GOhm in a noise run. Tens of pA of gate leakage drop tens of mV across it, which shifts the bias, and its
  shot noise lands on a floating node. Use a noiseless 10 MOhm resistor (`isnoisy=no`) behind a unity buffer. The noise decks do this.
- For input common-mode range, add a level shift to the servo so the output stays at mid-rail while the input sweeps.
  A plain follower mixes the input range with the output swing.
- To measure gm(f), hold the output at AC ground through 10 Ohm and give the servo a gain of 1e4. Measuring into the real
  load adds the output divider and the output pole.

## What the numbers mean

- A four-resistor CMRR bridge reads at most about `1 + gm*R` when the output resistance is much larger than `R`. A
  single-stage OTA with 95 dB CMRR reads about 40 dB with 100 kOhm and 1 mS. Compare `cmrr_dc_db` with `cmrr_4r_dc_db`.
- Input common-mode range differs by more than 200 mV between definitions. State which one is meant:
  gain and CMRR within 6 dB of mid-rail (`icmr_ac_6db_v`), closed-loop bridge or CM hold, or follower tracking within 10 mV.
- Output swing is the span where the closed-loop slope stays above 90 % of its mid value, in an inverting stage so the
  input stays at mid-rail. Sweep the load from 1 MOhm to 1 kOhm: single-stage OTAs collapse near 10 kOhm.
- Swing by accuracy: the closed-loop error stays below `e` while the gain is above `(1 - e)/(e * beta)`, which is
  `199/beta` for 0.5 %.
- Input-referred noise is integrated only up to the open-loop unity-gain frequency. Beyond it the division by a gain
  below one makes the integral meaningless.
- For differential input noise, drive one source through splitters of +0.5 and -0.5 and name it as the noise `iprobe`.
  Two separate sources give an error of a factor of two.
- Settling: measure the dynamic error against the value the output really reaches, and report the static error
  `1/(1 + T0)` separately. Their sum bounds the total error at a given time.
- Closed-loop peaking above 1 dB means a phase margin near 53 degrees or less, or CMFB interaction.

## Symmetric fully differential netlists

An ideal symmetric netlist shows zero offset, more than 200 dB differential CMRR and PSRR, and no HD2. These say nothing. Instead:

- Check input-CM to output-CM gain and supply to output-CM rejection, which stay finite.
- Skew one input width by 1 % and look at the offset.
- Run mismatch Monte Carlo ([template](../../../common/tb/tb_mc_offset_template.scs)) for offset, CMRR, gain and
  unity-gain frequency. Large-signal settling depends on corners and bias more than on mismatch.

## Switched-capacitor stages

- Simulate the OTA in its own stage. A resistive loop hides `beta = CF/(CS + CF + Cin)` and the real load
  `CL + CF*(CS + Cin)/(CS + CF + Cin)`.
- The summing nodes have no DC path. `tb_fd_ota_sc_closed_loop.scs` holds them at the reset level through 1e16 H
  inductors for `stb` and `tran`, and through the noiseless 10 MOhm path for `noise`.

## Transient tests

- THD: strobe a whole odd number of periods that shares no factor with the FFT length (3 periods, 1024 points) after two settling periods.
  Run follower and inverting stages together: distortion seen only in the follower comes from the input common mode.
- Full-power bandwidth is where THD reaches 1 % at full swing, near `SR/(pi * VOPP)`.
- Repeat the step test with 100 mV and a 10 kOhm source to expose the pole at the input capacitance.
- Supply ramps: drive the input reference at half of the ramping supply. A fixed reference forward-biases junctions at
  zero supply and looks like a startup failure.
- A slow ramp alone can hide an oscillation, because the integrator steps over it. The ramp decks add a 1 us ramp with 5 ns steps
  and check the residue. An amplifier with a phase margin of -19 degrees passed the slow ramp and failed this test.

## Corners and Monte Carlo

- Require `region == 2` and `Vds - Vdsat >= 50 mV` at every point, checked with
  [`analyze_op_region.py`](../../../common/tb/analyze_op_region.py) on an operating-point dump.
- Write one netlist per corner and nest `sweep vdd { sweep temp { } }` inside it
  ([template](../../../common/tb/tb_pvt_mc_wrapper_template.scs)).
- Split long Monte Carlo jobs with one `seed` and `firstrun = 1, 51, 101, ...`. The pooled batches equal the single run.
- 100 runs give the standard deviation to about 7 %. They do not prove a yield.
