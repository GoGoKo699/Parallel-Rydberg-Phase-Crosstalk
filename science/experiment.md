# Measure one four-atom phase

The experiment compares a prediction made on isolated pairs with an independent measurement on four atoms. It needs pair-selective timing, phase-stable preparation and analysis, a way to estimate Rydberg populations or their phase response, and a separate measurement of loss and leakage. All numerical results here are simulations.

## Predict before scanning

1. Fix the geometry and record the four cross interactions. Characterize closure, leakage and conditional phase separately for each isolated pair. Specify the initial internal states and what happens during a wait. Account for local Z corrections in the reference.
2. Estimate the excitation history for each computational input. For example, interrupt the pulse at controlled times on independently prepared trials and measure the expected excitation number. At finite blockade count double excitation twice. Use the original input labels when the waveform contains flips.
3. Alternatively, perturb the Rydberg energy by a weak calibrated shift $`\epsilon w(t)`$ on one pair. Under isolated closure the derivative of its conditional phase with respect to $`\epsilon`$ is $`-\int w(t)d(t)\,dt`$, by the [interaction-picture calculation](phase.md). Use weak positive and negative windows to estimate local averages. Correct for the instrument response. A constant shift alone measures only the area.
4. Compute the predicted phase slope on a preselected grid of delays, including simultaneous, sequential and both sides of a candidate crossing. Use the full bond-weighted cross-correlation if the pairs or their site contrasts differ. Propagate calibration uncertainties into a prediction band. If only one global waveform is available, simultaneous operation still tests the zero-delay prediction.

## Eight spectator strings

For each three-bit string $`b`$, prepare the first atom in an equal superposition of 0 and 1 with the other three atoms in $`b`$. Run the two gates. Measure both X and Y quadratures of the first atom. Let their observables act as zero on the Rydberg level. Include all spectator levels. Use identical acquisition and analysis for isolated references. Eight strings require multiple shots, two quadratures and a reference each.

Let $`Q_b`$ be the complex X plus iY fringe and $`Q_b^0`$ its unit-modulus ideal reference. Define

```math
\begin{aligned}
Q_b&=2\langle |0\rangle\langle1|\otimes I\rangle,\qquad
q_b=Q_b(Q_b^0)^*,\\
r_4&=\tfrac1{16}\sum_b(-1)^{|b|}\arg q_b .
\end{aligned}
```

Unwrap near zero coupling. The angle is the phase of 1 relative to 0. For a diagonal computational return without leakage, $`\arg q_b=g_{0b}-g_{1b}`$, giving $`r_4=g_4`$. The factor is one sixteenth because each of the eight fringe angles includes two inputs. The sign and normalization implement the [Ramsey and Walsh principle](../references/README.md).

**Why the slopes still agree.** For either pulse, within each closed block, a zero stays dark and a one stays in the span of one and the Rydberg level. Distinct initial strings occupy disjoint sets of basis states at every time in the ideal evolution. Bit flips at closed boundaries permute those labels. Since the interaction is diagonal, its interaction-picture matrix between different computational inputs is zero. Consequently, to first order each input acquires only the predicted phase and a possible amplitude outside the computational space. Neither quadrature connects that leakage space to a computational state. The referenced fringe therefore gives the correct phase difference through first order.

At finite coupling, overlapping leakage components on the unobserved atoms can add a complex term. The [finite example](finite.md) proves that the unconditioned measurement and the return phase can cross zero at distinct delays. With the phase-only sequence, projecting the coherence onto the computational space of all four atoms instead isolates the product of the two return amplitudes exactly. That measurement requires resolving leakage and retaining the rejected population in the error budget.

## A falsifiable scan

- Randomize the order of delays. Hold the wait **between trials** fixed or vary it independently to expose slow drift or lingering decay products. Include a no-overlap control and repeat isolated calibrations during the scan.
- Vary the separation of the two pairs while maintaining their internal geometry. Recompute bond weights for each setting. Fit the weak-interaction slope at each delay, allowing curvature and a baseline. A physical sign reversal of every bond is unnecessary. One-sided extrapolation needs a documented sensitivity check to the fit range.
- Report phase and fringe magnitude, trial counts, uncertainties, calibration residuals and loss. A poorly resolved phase on a vanishing fringe cannot establish a zero. If repeating gates to amplify a small phase, check that accumulation is linear and that leakage and decay products do not accumulate unexpectedly.
- A reproducible slope inconsistent with the single-pair prediction after accounting for calibration and timing uncertainty challenges the model. Check addressing light, asymmetric drives, extra levels, atom motion and imperfect closure before interpreting a discrepancy.

## What would justify staggering gates?

For the [two examples](pulses.md) the execution window is $`T+\tau`$ for $`0\le\tau\le T`$. Compare simultaneous, delayed and sequential starts at matched resources and with realistic idle time. Evaluate the whole operation including lower-order phases, leakage, decay, bandwidth and any local corrections. In a many-pair layer a favorable delay for two neighbors need not work for a third.

The [numerical example](../verification/README.md) already gives a warning. At the echoed first-order zero the leakage is about 2.84 times its simultaneous value. A 10% delay gives lower entanglement infidelity than the phase zero. A laboratory may have a good reason to **measure** this phase even if it ultimately chooses a different operating point.
