# CDR, PAM4, Clocking and Jitter

## CDR

Alexander detector, data sample $D_k$ on the rising edge and edge sample $E_{k-1}$ half a UI earlier:

| Case | Meaning | Output |
|---|---|---|
| $D_k \ne D_{k-1}$, $E_{k-1} = D_k$ | clock late | UP: advance the clock |
| $D_k \ne D_{k-1}$, $E_{k-1} = D_{k-1}$ | clock early | DN: delay the clock |
| no transition, or $\lvert V_{edge}\rvert < v_{meta}$ | no information | hold |

- Dead zone: about $2v_{meta}/(dV/dt)$.
- A phase interpolator sets phase, not frequency, so a type-II loop needs two accumulators with $err = DN - UP$:
  $f \mathrel{+}= k_i\,err$, then $\phi \mathrel{+}= k_p\,err + f$. Keep $k_p \gg \sqrt{k_i}$ to hold jitter peaking below 0.5 dB.
- Slew limit: jitter with amplitude $A_{pp}$ [UI] needs $\pi f_{sj} A_{pp}$ [UI/s]; the loop gives at most
  $D_T k_p/(N_{codes} T_{UI})$ with transition density $D_T \approx 0.5$. Beyond it the loop slips and errors come in bursts.
- Frequency offset: $ppm = (1/(1 + f/N_{codes}) - 1)\cdot 10^6$. At 10 Gb/s, 1000 ppm slips 1 UI every 100 ns, so run long
  enough for two wraps and check the phase step at each wrap.
- Interpolator: sweep the full circle plus one code. Require DNL above -1 LSB. Quadrant bowing is a 4th-harmonic INL.
- Jitter tolerance needs several frequencies: large amplitude at low frequency shows tracking, small amplitude above the loop
  corner shows the static eye. Read the -3 dB transfer corner from the same sweep.
- A deck of 800-4000 bits only screens for slips and gross errors (see the error-count rule in
  [simulation-and-verification.md](simulation-and-verification.md)). It does not prove tolerance at BER 1e-12.

## PAM4

- Gray order (MSB, LSB): 00, 01, 11, 10 for levels 0 to 3. An adjacent-level error flips one bit, so BER is about SER/2.
- Each eye has one third of the NRZ height, -9.5 dB. Post-cursor ISI of $h_0/3$ closes all three.
- RLM (IEEE 802.3): $V_{mid} = (V_0+V_3)/2$, $ES_1 = (V_1-V_{mid})/(V_0-V_{mid})$, $ES_2 = (V_2-V_{mid})/(V_3-V_{mid})$,
  $RLM = \min(3ES_1,\ 3ES_2,\ 2-3ES_1,\ 2-3ES_2)$. Require 0.95 or more. Measure it with FFE off: de-emphasis spreads the levels.
- Slicer thresholds are $-\frac{2}{3}V_{ref}$, 0 and $+\frac{2}{3}V_{ref}$ with $V_{ref} = h_0$. The DFE subtracts $s_{k-1}h_1$ with
  $s \in \{-1, -\frac{1}{3}, +\frac{1}{3}, +1\}$. A wrong $V_{ref}$ causes errors even with open eyes.
- Long channels need light FFE, a linear CTLE and the DFE together. One tap cannot remove the long tail.

## Clocks

- Duty-cycle error: $(T_{high} - T_{low})/2$ of eye width. 5 % at 5 GHz costs 10 ps, or 0.1 UI at 10 Gb/s.
- I/Q error moves the edge samplers of a half-rate detector off center and makes quarter-rate UIs unequal.
- Calibrate the two separately, then check all four quadrant spacings, not only the duty cycle.
- Supply-induced jitter: put a sine on the supply, fit the edge timing error at that frequency, divide by the ripple.
  Clock paths typically need less than 0.1-0.2 ps/mV or their own regulator.

## Jitter and bathtub

- Order of removal from the zero-crossing error: duty cycle (rise minus fall mean), sinusoidal (fit at $f_{sj}$),
  data-dependent (mean per pattern position), then random (RMS within each position). Use at least four pattern periods.
- $TJ = DJ + 2Q\,\sigma_{RJ}$ with $2Q$ = 13.9 at BER 1e-12 and transition density 0.5, or 14.1 at density 1.
- The analyzer uses the peak-to-peak DJ, which is larger than the dual-Dirac DJ, so the eye width is pessimistic.
- About 250 edges give $\sigma_{RJ}$ to 5 %, which is 1 ps of eye width at 1.5 ps RMS. Lengthen the run before quoting tighter.
