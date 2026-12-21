# Fully differential OTAs and common-mode feedback

## Rules

- Two loops must be stable over corners and load: differential mode and common mode. Require a phase margin of 60 degrees in both.
- Set the CMFB bandwidth to 0.5 to 1.5 times the differential bandwidth. Slower loops let common-mode
  disturbances linger and compress the swing. Faster loops meet the error-amplifier poles.
- A resistive sensor loads the output. Keep `Rcm` well above the output resistance or the differential gain drops.
- The sensor pole is `2 / (Rcm * Cin)`, with `Cin` the CMFB amplifier input. Add small capacitors `Ccm` across `Rcm` to cancel it.
- A differential-pair sensor clips at large differential swing. A switched-capacitor sensor does not, but needs clocks.
- In a two-stage OTA do not close the CMFB from the second-stage output to the first-stage tail without dedicated
  compensation, because that loop has three poles. Use one CMFB loop per stage.

## Measuring both loops at once

`tb_fd_ota_dm_cm_stb.scs` places a `diff_stb_probe` in the feedback path. It splits the pair into differential and
common mode across two `iprobe` devices without disturbing the bias:

- `stb ... probe=I_PRB.IPRB_DM` gives the differential loop.
- `stb ... probe=I_PRB.IPRB_CM` gives the CMFB loop. The common-mode sensing divider must come after the probe,
  otherwise the CMFB loop is not broken and the result is wrong.
