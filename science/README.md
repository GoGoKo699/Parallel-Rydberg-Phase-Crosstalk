# How relative timing controls a four-atom phase

Two atoms in a controlled-Z (CZ) gate can each spend part of the operation in a Rydberg level. A second pair running nearby can interact with them during that time. The effect considered here is a signed component of their coherent error. Summing over all input strings with alternating signs isolates what cannot be explained by a phase on fewer than four bits.

## Where to start

| Question | Argument |
| --- | --- |
| What can an isolated pulse predict? | [Phase response](phase.md) derives the bond-weighted correlation and explains why equal start times maximize its absolute value for identical symmetric responses. |
| Can the synchronized contribution be exactly zero? | [Obstruction](obstruction.md) treats an arbitrary bounded piecewise continuous drive under perfect blockade and a constant onset at finite nonzero blockade. |
| How can two correct gates overlap at a zero? | [Pulse designs](pulses.md) use a sign-reversing echo or four laser phases, establish logical closure and explain the correlation calculation. |
| Does the crossing survive beyond first order? | [Finite coupling](finite.md) bounds the phase error using isolated trajectories and gives disjoint sign brackets for two measurements with exact interval arithmetic. |
| What would a laboratory need to measure? | [Experiment](experiment.md) specifies eight Ramsey preparations, isolated controls, competing explanations and the performance comparison. |

## Which result applies?

The linear formula assumes isolated closure and a weak interaction diagonal in Rydberg occupations. If site symmetry fails, retain the individual site contrasts. The positivity argument for identical simultaneous drives gives no universal lower bound on size.

The numerical pulses and the finite-coupling example assume perfect **internal** blockade. The finite nonzero interaction is **between** gates. At finite internal blockade the onset result still applies to square segments, but the pulse timings would require a fresh closure calculation. No hardware data enter these examples.

The [integer checks and direct propagation](../verification/README.md) offer independent ways to follow the proofs. For the sign convention, population histories and an explicit half-delay example, begin with the [textbook bridge](../learning/bridge.md). The [literature comparison](../references/README.md) distinguishes the four-atom phase from single-pair exposure and detuning response.
