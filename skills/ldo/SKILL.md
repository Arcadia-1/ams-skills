---
name: ldo
description: >
  Design and verify PMOS-pass LDO regulators, with an external capacitor or capless. Spectre decks and analyzers for
  dropout, regulation, loop stability over load and ESR, PSRR, output impedance, noise, load and line steps, soft
  start, foldback current limit, brown-out recovery and shutdown leakage, plus an ngspice suite that needs no
  license. Use for LDO compensation, PSRR, protection or startup work, and when an LDO oscillates or fails to recover.
---

# LDO regulators

Rules and process-independent decks for PMOS-pass LDOs. NMOS-pass regulators are not modeled.
Switching regulators are in [`dcdc-buck`](../dcdc-buck/SKILL.md) and references in [`bandgap`](../bandgap/SKILL.md).

| Task | Read or run |
|---|---|
| Worst-case load, ESR, regulation, PSRR, noise | `references/stability-psrr-noise.md` |
| Test setup, pitfalls, targets and corners | `references/simulation-and-verification.md` |
| Spectre decks and circuit interface | `assets/tb/README.md` |
| Transistor-level LDO or a first sizing without a license | `assets/ngspice/README.md` |
| Behavioral LDO with enable, soft start and current limit | `assets/va/va_ldo_signoff.va` |
| Simple behavioral LDOs | `assets/va/va_ldo_pmos.va`, `assets/va/va_ldo_capless.va` |

## Pitfalls that cost the most time

1. The worst load for stability is the lightest one for a capless LDO and the heaviest one with an external capacitor.
2. The decks default to 2.2 uF. Set `cload` and `resr` in every deck for a capless LDO.
3. Use a resistive load for startup and shutdown, never an ideal current source.
4. A foldback limit below the maximum constant-current load latches the output near zero.
5. The decks use an ideal VREF, so noise and PSRR exclude the reference.
6. Spectre X with `+preset=cx` ignores the accuracy settings of a deck unless `-preset_override` is given.

## Run a deck

```bash
python3 common/run_deck.py skills/ldo/assets/tb/tb_ldo_stb.scs
python3 skills/ldo/assets/tb/analyze_ldo.py stb WORK/decks/tb_ldo_stb/assets/tb/raw
```

Without `--dut` this uses `dut_example.scs` next to the deck. Pass `--dut` and `--models` for your own circuit.
