# Parallel Rydberg phase crosstalk

**Can two individually perfect controlled-Z gates leave a phase involving all four atoms when they run together?**

Yes. While the gates overlap, atoms from different pairs can interact in their Rydberg states. The leading four-atom phase can be predicted from the excitation history of **one isolated pair**. For identical synchronized drives it is proportional to an integral of a square. Delaying one gate can change the sign and cancel this term while both gates still run in parallel.

## Predict the effect from one pair

Measure the expected number of Rydberg excitations for each computational input. Add the traces for 00 and 11, then subtract those for 01 and 10. Call the result $`d(t)`$ and set it to zero outside the gate. For identical pulses with equal signed responses at the two atoms of a pair, the slope of the four-atom phase with respect to the mean cross interaction is

```math
C(\tau)=\frac1{16}\int_{\mathbb R}d(t)d(t-\tau)\,dt .
```

Here $`\tau`$ is the difference in start times. The [derivation](science/phase.md) also covers unequal bonds and different pulses. The [synchronized obstruction](science/obstruction.md) shows why the coefficient cannot vanish for the specified nontrivial drives.

![Predicted four-atom phase slope versus delay. The phase-only pulse crosses zero at 16.08 percent and the echoed pulse at 26.37 percent.](verification/response.svg)

| Pulse under perfect blockade | Delay at one first-order zero | Gate windows still overlapping |
| --- | ---: | ---: |
| Four laser phases, no local flips | 16.08% | 83.92% |
| Echo with a flip on one atom of each pair at the midpoint and end | 26.37% | 73.63% |

Both percentages refer to one gate's duration. The [pulse designs](science/pulses.md) specify all phases, shifts and timings. Each requires independent start times for the two pairs.

## What would a measurement see?

An [eight-setting Ramsey test](science/experiment.md) reads the same slope at weak coupling. At finite coupling, leakage on unobserved atoms can shift the measured phase. In one phase-only example, **the Ramsey signal and the return phase cross zero at provably different delays**. The [proof with interval bounds](science/finite.md) separates the two crossings near 16.07% delay. The small separation is a model result. Its experimental resolution remains open.

Canceling this phase can leave other errors. For the echoed example, leakage at the predicted first-order zero is about 2.84 times the simultaneous value. A 10% delay gives lower total entanglement infidelity than that zero. These calculations assume closed dynamics. Actual scheduling gains require measurements of the complete operation, including loss, noise and extra time.

## Reproduce the results

From the repository root with Python 3.10 or newer, the first three checks use only the standard library.

```bash
python3 verification/check_onset.py
python3 verification/certify_crossing.py
python3 verification/certify_signals.py
```

For a direct simulation of all 16 inputs and both measurement protocols, install NumPy and SciPy in your Python environment.

```bash
python3 -m pip install numpy scipy
python3 verification/check_rydberg_phase.py
```

- [Verification guide](verification/README.md) gives tolerances, expected results and the plot command.
- [Scientific account](science/README.md) maps the claims to the proofs and experiments.
- [Learning guide](learning/README.md) builds the calculation from a Rabi oscillation.
- [Related work](references/README.md) compares pulse design, exposure, residual interactions and Ramsey measurements.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
