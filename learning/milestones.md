# From one driven atom to two interacting gates

[Learning guide](README.md) · [Worked example](bridge.md) · [Scientific account](../science/README.md)

The first **10 milestones** build a description of a gate that ends with the right phase even though its atoms leave the computational states during the pulse. The next **20** explain how those excursions couple two gates, why simultaneous starts matter, and how to test the prediction. This second part includes separate arguments about the timing of one phase and the performance of the whole operation.

Section numbers refer to Daniel A. Steck, [*Quantum and Atom Optics*](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=3), revision 0.16.11. They identify the underlying physics. The links in each entry point to the project arguments that use it.

## Background and preliminaries

### M01 · Which states does the laser connect?

An atom in logical state 1 can reach a Rydberg level. Logical state 0 stays dark. Following the [driven transition](bridge.md) explains why the two computational states have different excitation histories.

Start here · Steck §5.1.5

### M02 · How does a square pulse set the population?

The drive strength and detuning jointly determine the oscillation frequency. Off resonance the peak excitation falls. The [population calculation](bridge.md) uses the diagonal energy shift in angular frequency units, so its sign convention matters for phases.

Uses M01 · Steck §§5.1.5, 5.2.1–5.2.2

### M03 · What does a population trace leave out?

States with the same populations can have different complex coherences. Following the [two amplitudes](../science/obstruction.md) explains how changing the laser phase can change a later return probability even when the instantaneous populations agree.

Uses M01–M02 · Steck §§5.2.2.1, 5.4

### M04 · How does a second atom change the drive?

In perfect blockade the doubly excited state is excluded. From input 11 two excitation paths reach a symmetric superposition, giving a [collective coupling](bridge.md) larger than the single-atom coupling by a factor of $`\sqrt 2`$.

Uses M02–M03 · Steck §5.2.2.1

### M05 · When does the pulse return a qubit pair?

For each computational input, the final state must be the same input times a phase. A [closed pulse](../science/pulses.md) can populate Rydberg levels substantially at intermediate times. The return condition concerns the end of the pulse.

Uses M03–M04 · Steck §§5.2.1–5.2.2

### M06 · Which phase makes the gate entangling?

Subtract the phases of 10 and 01 from those of 11 and 00. This removes global and single-atom contributions. A [conditional phase](../science/pulses.md) of an odd multiple of $`\pi`$ gives a controlled-Z gate up to local phases.

Uses M05 · Steck §5.4.1

### M07 · How can a relative phase be measured?

Ramsey interference turns a phase difference into a measurable population. Measuring two quadratures gives a signed angle when the contrast is nonzero. The [proposed experiment](../science/experiment.md) compares this angle with a reference.

Uses M03, M06 · Steck §§5.4–5.4.1

### M08 · What changes when one input bit is flipped?

Exchanging 0 and 1 on one atom reverses the parity of every original pair input. A flip between closed blocks therefore reverses the sign of a conditional phase from the next block. The [echoed design](../science/pulses.md) restores the input labels at the end.

Uses M05–M06 · Steck §5.4.2

### M09 · How do we separate weak interactions from strong drives?

Use the isolated driven gates as the reference evolution. In the [interaction representation](../science/phase.md) only the weak residual coupling remains to expand, even when the underlying laser rotations are large.

Uses M04–M06 · Steck §4.5.1

### M10 · What does a successful isolated-gate test establish?

Closure, a correct conditional phase and high interference contrast characterize different features of one pulse. Two individually successful gates may occupy Rydberg states at the same time. Those [overlapping populations](bridge.md) are the missing information for predicting the interaction between pairs.

Uses M05–M09 · Steck §§4.5.1, 5.4.1–5.4.2

## Narrative and innovation

### M11 · What can be learned from four population traces?

For each of 00, 01, 10 and 11, record the expected total number of Rydberg excitations on one isolated pair. Add the even inputs and subtract the odd ones. The [contrast](bridge.md) retains the part that depends jointly on both input bits.

Uses M06, M10 · Steck §5.2.2.1

### M12 · How does a pairwise interaction become a phase?

A cross bond contributes when both endpoint atoms occupy Rydberg levels. To first order its [phase contribution](../science/phase.md) is the integral of the product of the two isolated site populations times the bond strength. The product follows from the factorized reference evolution.

Uses M09–M11 · Steck §4.5.1

### M13 · Which signed sum isolates a four-atom effect?

Average the relative phase errors over all sixteen computational inputs with the parity sign of each input. Any term independent of even one bit cancels between two strings differing there. This gives the [four-body coefficient](../science/phase.md).

Uses M06, M12 · Steck §§4.5.1, 5.4.1

### M14 · Why can four unequal bonds contribute through their mean?

Exchange symmetry gives equal signed site contrasts within each pair. Each site supplies half the pair contrast, so the four [weighted bond contributions](../science/phase.md) combine through their mean. If the two sites respond differently, keep their individual traces.

Uses M11–M13 · Steck §4.5.1

### M15 · What does a start delay change?

Changing the start time shifts the population trace of the second pair. Extending the traces by zero outside their windows turns the [first-order phase slope](../science/phase.md) into a correlation. Identical gates give an autocorrelation.

Uses M12–M14 · Steck §4.5.1

### M16 · Why does synchronization maximize the magnitude?

A shift preserves the squared norm of a trace. Cauchy–Schwarz therefore bounds the magnitude of its autocorrelation by the value at zero delay. The [synchronized slope](../science/phase.md) is positive whenever the contrast has positive squared integral.

Uses M15 · Steck §4.5.1

### M17 · Can the contrast vanish throughout a driven pulse?

Perfect blockade relates the two excitation sectors through their common drive. The [coherence argument](../science/obstruction.md) shows that maintaining exactly twice the single-input population in the double-input sector would require a vanishing drive.

Uses M03–M04, M11, M16 · Steck §5.4

### M18 · What if double excitation is possible?

Finite blockade introduces a further amplitude and two excitations in the doubly excited state. The [short-time expansion](../science/obstruction.md) tests the first nonzero square segment, including the special shift where the leading coefficient vanishes.

Uses M04, M17 · Steck §§4.5.1, 5.2.2

### M19 · Why can a static detuning test miss this effect?

A constant extra shift probes the signed area of the contrast. Opposite contributions can cancel there while adding in the integral of its square. The [worked echo](bridge.md) shows why a flat conditional phase under a small common shift can coexist with substantial synchronized crosstalk.

Uses M08, M11, M16 · Steck §§4.5.1, 5.4.2

### M20 · When does a zero at partial overlap have to exist?

The integral of the autocorrelation is proportional to the square of the signed area. For a nonzero trace with zero area the positive peak must be offset by a negative region. Continuity then forces a [zero inside the timing window](../science/phase.md).

Uses M15–M16, M19 · Steck §4.5.1

### M21 · How can a pulse keep the desired phase while reversing the contrast?

In the [echoed construction](../science/pulses.md) the two closed blocks have opposite conditional phases before relabeling. A single-bit flip changes which inputs see the second block. The desired phases add while the signed population histories subtract.

Uses M06, M08, M19–M20 · Steck §§5.2.2, 5.4.2

### M22 · What can we predict before finding a numerical root?

When the second trace half is the negative of the first, a half-gate shift aligns one copy with its negative. Exactly half the squared integral participates. This [sign and magnitude check](bridge.md) places a zero strictly before half a gate.

Uses M15, M21 · Steck §5.4.2

### M23 · Can changing only the laser phase also work?

A different pulse uses four segments with a fixed diagonal shift. Reversing and negating the phases makes the second half the transpose of the first. The [closure condition](../science/pulses.md) makes both active sectors return with phase $`\pi`$.

Uses M03–M06, M15 · Steck §§5.1.5, 5.2.2

### M24 · How does a crossing translate into execution time?

A delay equal to a fraction of one gate adds that fraction to the layer duration for two equal pulses. The [two designs](../science/pulses.md) have different gate durations, so the overlap percentage alone cannot compare their elapsed times.

Uses M20, M22–M23 · Steck §5.2.2

### M25 · How can a calculation test the prediction independently?

Propagate all sixteen inputs under the full four-atom Hamiltonian. Compare the change in their signed phase average under small positive and negative coupling with the [isolated-pair prediction](../verification/README.md). This tests the coefficient and its normalization.

Uses M12–M15, M24 · Steck §4.5.1

### M26 · Why might a phase remain where the predicted slope vanishes?

The crossing removes the slope at zero coupling. Higher orders can still shift the phase at finite coupling. For the phase-only pulse and four cross bonds of 0.001 times (1, 0.8, 0.7, 1.5) in Rabi units, the [finite-coupling bounds](../science/finite.md) give separate crossings. At a delay fraction between 0.1607020 and 0.1607021 the unconditioned Ramsey signal crosses zero. Between 0.1607025 and 0.1607026 the return phase crosses zero. Each signal keeps a definite sign across the other bracket.

Uses M07, M15, M25 · Steck §§4.5.1, 5.4.1

### M27 · Does the smallest four-atom phase give the best gate?

Leakage and other phase errors enter the performance of the full operation. In the [echoed example](../verification/README.md) a 10% delay gives lower total entanglement infidelity than the delay where the first-order coefficient vanishes.

Uses M05, M24–M26 · Steck §§5.2.2, 5.4

### M28 · Why are eight Ramsey settings enough?

With one atom in a superposition, each string on the remaining three supplies a difference between two input phases. Alternating the eight differences recovers the [four-bit combination](../science/experiment.md) to first order under the model. Both quadratures and adequate contrast are needed.

Uses M07, M13, M26 · Steck §5.4.1

### M29 · How could the experiment disagree with the prediction?

Estimate the delay from isolated pairs before scanning their joint evolution. Compare the measured phase slope with the [predicted sign and crossing](../science/experiment.md) as coupling changes. Timing errors, imperfect closure and unequal site responses must be accounted for in that comparison.

Uses M14–M15, M25–M28 · Steck §§4.5.1, 5.4.1

### M30 · What would justify changing a gate schedule?

A useful delay must improve an operational objective after including time, leakage, other phases and the effects of additional neighboring gates. The [scientific account](../science/README.md) connects a prediction accessible on one pair to a four-atom test and the separate question of performance in a larger layer.

Uses M16–M18, M24, M27–M29 · Steck §§4.5.1, 5.4.1–5.4.2
