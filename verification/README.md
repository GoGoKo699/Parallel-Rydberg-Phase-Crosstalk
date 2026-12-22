# Reproduce the calculations

Run from the repository root with Python 3.10 or newer. The first three programs use only the standard library. None require hardware data.

## Integer proofs

```bash
python3 verification/check_onset.py
python3 verification/certify_crossing.py
python3 verification/certify_signals.py
```

1. [Check onset](check_onset.py) compares polynomial coefficients with the [finite-blockade expansion](../science/obstruction.md) at 729 grid points and 81 exceptional-shift points. Interpolation turns these finite integer equalities into polynomial identities. This verifies the constant-onset argument, including the case in which the sixth-order term vanishes.
2. [Certify crossing](certify_crossing.py) uses outward-rounded integer intervals. It brackets the scalar closure equation of the [phase-only pulse](../science/pulses.md), encloses the exact integral and checks both coarse and sharpened bounds at nonzero coupling. It prints opposite signs at 0.16078275018 and 0.16078275020 for the slope. The return-phase and Ramsey sign tests use 15% and 17%, and 14% and 18%, respectively.
3. [Certify signals](certify_signals.py) imports the same interval arithmetic but directly propagates the coupled dynamics. It includes the Taylor remainder at every step. Its output certifies the two separate finite brackets below. The interpolation test bounds the other signal throughout each bracket. The [proof](../science/finite.md) explains why the signs suffice.

Each program raises an error on an inconclusive check. The intervals concern the exact model and pulse as defined by an equation. Parameters rounded for display need not give identical signs at the tightest endpoints.

## Independent numerical simulation

Use NumPy and SciPy. A tested combination is Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. In a fresh environment, run

```bash
python3 -m pip install numpy scipy
python3 verification/check_rydberg_phase.py
```

To use just one waveform or change the delay fractions for the scan, try

```bash
python3 verification/check_rydberg_phase.py --pulse phase-only --delays 0.14 0.16 0.18
python3 verification/check_rydberg_phase.py --pulse echoed --delays 0 0.1 0.5
```

The [simulation](check_rydberg_phase.py) solves each pulse from the closure and phase conditions. Its prediction integrates the contrast of two-level sectors. The independent check constructs the individual site drives in the full allowed space. Each pair has eight states after excluding double excitation, so the four-atom evolution has 64 states and 16 logical inputs. The echoed local X exchanges 0 and 1 and leaves the Rydberg level fixed.

The default run uses seven delays per pulse, checks isolated closure, and compares **both** phase slopes with the prediction using a central difference at couplings ±0.00001. The absolute tolerance on slopes is $`10^{-8}`$. Each pulse also has three zero-delay controls with equal bonds, one nonzero bond and signed zero-mean bonds. The last is an algebraic test. The successful run ends with `All closure, slope, Ramsey, bond and finite-coupling checks passed.`

## Reading the output

All shifts and couplings are in units of the Rabi frequency. Times and slopes are in its inverse. The default bond matrix has rows (1, 0.8) and (0.7, 1.5), multiplied by the mean coupling. In each row of the program output the first four numbers are delay fraction, predicted slope, slope from the return amplitudes and slope from eight Ramsey coherences. The last three numbers are the four-atom return phase in radians, mean leakage probability and entanglement infidelity at mean coupling 0.001. These are direct simulation values at that coupling.

| Pulse | Delay fraction | Return phase (µrad) | Leakage (ppm) | Infidelity (ppm) |
| --- | ---: | ---: | ---: | ---: |
| Echoed | 0 | 256.399 | 0.375 | 2.020 |
| Echoed | 0.1 | 177.871 | 0.612 | 1.144 |
| Echoed | 0.263684394 | −0.0018 | 1.063 | 1.821 |
| Phase only | 0 | 296.582 | 0.419 | 2.979 |
| Phase only | 0.160782750 | −0.1433 | 0.511 | 1.278 |
| Phase only | 0.35 | 77.822 | 0.633 | 0.887 |

The displayed delays round the calculated values. Here ppm means parts per million. Leakage is the average probability of leaving the computational space. For the coupled and isolated isometries $`W,W_0`$ from the 16 inputs, define

```math
a=\mathrm{Tr}(W_0^\dagger W)/16,\qquad
1-|a|^2=\|W-aW_0\|_F^2/16 .
```

The right-hand expression evaluates the entanglement infidelity without subtracting nearly equal numbers. The program checks the two expressions against each other. No state is renormalized after leakage. These ideal dynamics omit decay, motion, finite pulse bandwidth and technical noise.

## Three timing questions

| Pulse | Linear coefficient zero | Return zero at 0.001 | Ramsey zero at 0.001 |
| --- | ---: | ---: | ---: |
| Echoed | 0.2636843944 | 0.2636821865 | 0.2637569670 |
| Phase only | 0.1607827502 | 0.1607025550 | 0.1607020335 |

These are numerical estimates of particular crossings, as fractions of a gate duration. The two finite-coupling **phase-only** brackets are (0.1607025, 0.1607026) for return and (0.1607020, 0.1607021) for Ramsey. Their certification uses integer bounds. The finite echoed roots are numerical observations only. No uniqueness, achievable timing resolution or speedup is inferred.

To regenerate the [response figure](response.svg) from the isolated predictions with [the plotting script](plot_response.py), run

```bash
python3 verification/plot_response.py
```

This writes the SVG next to the script. The curves plot the first-order coefficient with the actual delay divided by each pulse's own duration.
