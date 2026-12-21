# Slicers, DFE and Sign-Sign LMS

## Slicer

CML latches suit full-rate loops and DFE summers but burn static current. StrongARM latches have no static current and
suit half-rate and quarter-rate receivers; check kickback and reset completeness
(see also the [sar-adc skill](../../sar-adc/SKILL.md)).

- Offset and hysteresis: ramp the input up and down. Offset is the mean of the two thresholds, hysteresis their difference.
  Compare the decision with the input at the clock edge, not at the later strobe: the moving ramp adds false hysteresis.
- Clock-to-Q: $t = t_0 + \tau_{regen}\ln(V_{ref}/\lvert V_{od}\rvert)$. Fit $\tau_{regen}$ over 0.5-100 mV of overdrive. It sets the
  DFE loop time and the metastability floor.
- Setup and hold: count only the unbroken run of good points from the largest margin. A lucky pass beyond a failure is
  not margin. The deck steps 3 ps.
- An SR latch tied directly to the regeneration nodes loads them differently for each stored bit and causes tens of mV of
  hysteresis. Put identical inverters between the nodes and the latch, and equalize while the clock is low.
- Noise: hold a small input of each sign for 300 cycles. Keep both fractions of ones between 0.05 and 0.95, then
  $\sigma = 2v/(z_+ - z_-)$. This separates noise from offset; 300 cycles give $\sigma$ to about 10 %.
  Set `noisefmax` well above $1/(2\pi\tau_{regen})$.
- Kickback: drive the slicer through the real source impedance. In a half-rate pair the fast evaluate edge and the slow
  reset edge do not cancel, so the odd slicer disturbs the even one. The residual just before the next sampling edge is the
  number that matters; the peak is not.

## DFE

- First-tap loop: $t_{ck-q} + t_{DAC} + t_{settle} + t_{setup} < 1$ UI. When it does not close, unroll the first tap: two
  slicers at $+h_1$ and $-h_1$ and a multiplexer driven by the previous bit. Later taps have 2 UI or more.
- One wrong decision leaves an error of $2h_1$ on the next bit. Keep $h_1$ below about 0.6-0.8 $h_0$ to limit bursts.
- Check the opening at the slicer clock edge, not only the best opening of the folded eye.

## Sign-sign LMS

With $e = y - d_{lev}\,d$:

- DFE tap m: $h_m \mathrel{+}= \mu\,\text{sgn}(e_k)\,\text{sgn}(d_{k-m})$
- VGA gain: $g \mathrel{-}= \mu\,\text{sgn}(e_k)\,\text{sgn}(d_k)$
- CTLE boost: the VGA rule, but only on bits with $d_k \ne d_{k-1}$, so the loop does not fight the VGA.

Practical rules:

- A wrong sign drives the weight into its clamp. Verify the signs on the behavioral loop first.
- Use a majority vote of 4-32 before each step.
- DONE must gate the update. A loop that sits at its clamp is not converged even when DONE is high; the analyzer reports
  `at_clamp`.
- Use PRBS-9 or scrambled data. Short periodic patterns correlate the taps with each other and with the gain.
