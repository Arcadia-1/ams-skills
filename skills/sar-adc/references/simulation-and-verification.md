# Simulation and Verification

`+preset=cx -preset_override` is what `common/run_deck.py` uses. Every deck and its pin contract is listed in the suite
READMEs under `assets/tb/`.

## Coherent sampling

`fin = M / N * fs`, with N a power of 2 and M odd.

| N | M low / near Nyquist | SNR scatter of a 10-bit record (1 sigma) |
|---|---|---|
| 128 | 11, 19 / 59, 61 | 0.5 dB |
| 256 | 13, 43 / 113, 119 | 0.4 dB |
| 1024 | 127, 167 / 449, 487 | 0.1 to 0.2 dB |

- Compare two runs only if they differ by more than this scatter.
- Avoid `M = N/2 - 1`. HD2 folds to bin 2 and HD3 to two bins from the carrier, where a tool with a window or side bins
  hides them.
- Run a low tone (static linearity, noise) and a near-Nyquist tone (sampling linearity, jitter).
- Drive 85 to 95 % of full scale: a differential peak of 0.85 to 0.95 `Vref`, half of that on each side.

## Spectre settings

| Preset | Use |
|---|---|
| `cx` | signoff and small circuits |
| `ax` | faster iteration and transient noise; ENOB within about 0.03 bit of `cx` |
| `mx` | functional checks only; can lose 0.3 bit of ENOB |
| `lx`, `vx` | not for ENOB |

- Without `-preset_override`, Spectre X silently ignores `reltol`, `errpreset` and `maxstep` in the deck. Look for
  SPECTRE-592 in the log.
- `vsource type=sine` takes its amplitude from `ampl`, default 1 V. `mag` is for AC analysis only.
- `strobeoutput=strobeonly` with `strobeperiod=1/fs` stores one point per conversion and shrinks files by about 1000
  times. `strobeoutput=all` stores every time step as well. Combine it with `save=selected`.
- `strobedelay` must be smaller than `strobeperiod` (SPECTRE-16394).
- Spectre adds points at `t = 0` and `t = stop` that are off the strobe grid. They cause FFT leakage and false -1 LSB DNL.
  Remove them with `extract_uniform_strobe` in `common/psf_utils.py`.
- `-param X=Y` on the command line is read as a second netlist file (SPECTRE-132). Edit the `parameters` line instead.
- Decks include `../../va/...`. A staged copy must keep the folder depth; `common/run_deck.py` does this.
- For P parallel jobs on M cores use `+mt=floor(M/P)`. Letting each job take all cores can be 5 to 10 times slower.

## Transient noise

- In a netlist, transient noise needs only `noisefmax` (and `noiseseed`) on the `tran` line. `noiseruns` belongs to Maestro, which often sets 100; set it to 1 there.
- `noisefmax` must exceed the noise bandwidth of the sampling network and the comparator. Too low a value hides noise: in
  the bundled example 500 MHz instead of 10 GHz improved the SNR by about 2 dB. Raise it until sigma stops growing.
- Measure input noise with a small sine over several codes. A grounded input is wrong below about 0.5 LSB rms: with true
  noise of 0.16 LSB its histogram gave 0.41 LSB, because the input sat on a code edge.
- In a behavioral ADC, noise parameters such as `vnoise_rms` act in every transient, not only with transient noise on.

## DNL and INL

- Use the ramp deck. Its resolution is one over the hits per code (0.13 LSB with the default 8). It also counts codes that
  step back, which a histogram cannot see.
- A sine histogram needs about `h * pi * 2^(N-1)` samples for h hits at mid-scale: 25,000 samples for 16 hits at 10 bits.
  1024 samples give 0.64 hits, so `analyze_inl_from_sine` on an FFT record is meaningless at 10 bits.

## Pass criteria

| Quantity | Limit |
|---|---|
| Comparator noise | the share given to it in the noise budget; PNOISE and transient noise agree within the stated error |
| Comparator offset search | `in_range` true; Monte Carlo spread within the trim range |
| Kickback at the decision edge | below 0.5 LSB, and gone before the next clock |
| Ron `max/min`, 5 to 95 % of VDD | below 1.25 |
| Sampling THD, differential, near Nyquist | below -70 dB for 10 bits, -80 dB for 12 bits |
| CDAC and ADC linearity | DNL within 0.5 LSB, INL within 1 LSB, no missing code, no step back |
| CDAC settling, slow corner | `valid` true and 20 % shorter than the time the loop gives |
| Redundancy | no missing code with an MSB error inside the margin |
| SAR logic | `all_pass` true and positive slack with fast, typical and slow comparator delays |
| Reference | no ENOB loss against the ideal reference beyond the record scatter |
| Input driver | nonlinear settling error below 0.25 LSB at the end of tracking |
| PSRR, CMRR | set by the supply ripple; a value near `psrr_measurable_max_db` is only a lower bound |

BER is not covered by any deck.

## Order of integration

Start with the behavioral ADC in `assets/tb/adc_top/dut_example.scs`. Replace one block at a time with transistors and
rerun the FFT after each: comparator, bootstrap, CDAC, logic. Interface and polarity errors then point to one block.

ENOB alone is not enough. A code that arrives one sample late leaves the spectrum unchanged. Check undecided bits and
conversion time against the window as well.

## ADCToolbox

`analyze_spectrum(samples, fs=fs, create_plot=False)` returns `enob`, `sndr_dbc`, `sfdr_dbc`, `snr_dbc` and `thd_dbc`.
`find_coherent_frequency(fs, fin, N)` picks M. In PSF ASCII, bus bits appear with escaped brackets, as `DOUT\<0\>`.

## ADE Maestro

- `autotstab`, `pm0 jitterevent` and transient-noise fields set only through SKILL can be missing from `input.scs`. Read the
  generated netlist before trusting a result. Zero noise usually means a missing `noisefmax`.
- Corner `modelFiles` override test-level includes. Put standard-cell netlists in `definitionFiles`.
- Analysis forms need `VAR("tclk")`; standalone decks use the bare name.
- A history can end as "done" although single corners failed. Check each `spectre.out`.
