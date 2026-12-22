# From a Rabi oscillation to a four-atom phase

[Learning guide](README.md) · [Thirty milestones](milestones.md) · [Scientific account](../science/README.md)

Two pairs of atoms each perform a controlled-Z gate. Tested separately, both pairs return every basis input to itself with the desired phase after local corrections. Yet during the pulses the atoms visit highly excited Rydberg levels. Does that shared time in excited states leave a signature when the gates run together?

## Four entry points in one book

Daniel A. Steck, [*Quantum and Atom Optics*](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=3), University of Oregon, revision 0.16.11, 28 October 2026. The section and equation numbers below identify the passages in that revision.

| Question | Where to read | What carries over |
| --- | --- | --- |
| What sets the sign of the frequency shift? | [§5.1.5, Eqs. 5.25–5.27](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=154) | The rotating frame puts the detuning into a diagonal energy. |
| How often is an atom excited? | [§§5.2.1–5.2.2.1, especially Eqs. 5.59–5.60](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=157) | A square pulse gives a population trace with a known frequency and peak. |
| How can an interaction be weak when the drive is strong? | [§4.5.1, Eqs. 4.243–4.246](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=144) | Remove known evolution before expanding in a small interaction. |
| How can a phase be read or reversed? | [§§5.4–5.4.2, especially pp. 171–176](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf#page=166) | Coherences carry relative phases. Ramsey interference reads them, and a flip can reverse a phase contribution. |

The book supplies the single-atom dynamics and the interaction representation. We now add the blockade within each pair, the weak bonds between pairs and the parity measurement.

## One segment of the echoed gate

Steck's ground and excited levels here correspond to logical 1 and the Rydberg level. Logical 0 stays dark. In angular frequency units, the excited-state diagonal shift $`\Delta`$ used here is the negative of Steck's laser detuning. The shift enters the population formula squared, but its sign matters when composing segments.

For input 10 or 01 a single atom can be excited. For 11, perfect blockade forbids simultaneous excitation of both atoms. A common laser connects 11 to the normalized sum of the two singly excited states. Their equal matrix elements add, and normalization gives a factor of $`\sqrt 2`$. With $`n`$ active ones, replace the single-atom Rabi frequency by $`\sqrt n\,|\Omega|`$ in Steck's Eq. 5.60. Starting with no excitation, the expected Rydberg number during this first square segment is

```math
p_n(t)=\frac{n|\Omega|^2}{R_n^2}\sin^2(R_n t/2),
\qquad R_n=\sqrt{n|\Omega|^2+\Delta^2}.
```

At most one excitation is possible here, so the expected number equals the probability of excitation. If the blockade is finite, a doubly excited state contributes twice its probability.

Take the [echoed pulse](../science/pulses.md), with $`|\Omega|=1`$, first shift about $`-0.728149`$, and segment length $`L=2\pi/R_2\approx3.950048`$. Time is in inverse Rabi frequency units. At the end of this segment the double-input sector has completed an oscillation. The single-input sectors have not.

| Original input | Expected excitation at time L | Sign in the pair contrast |
| --- | ---: | ---: |
| 00 | 0 | + |
| 01 | 0.270227 | − |
| 10 | 0.270227 | − |
| 11 | 0 | + |

Add the even inputs and subtract the odd ones. The result is $`d(L)\approx-0.540454`$. A negative value is possible because $`d`$ is a difference of populations. This is one point on a trace. To continue through a change of laser phase, propagate the complex amplitudes at the end of the segment.

## Why the two halves behave differently in parallel

The second segment closes the first block. Its conditional phase is $`\pi/2`$. Flip the first computational bit, apply a block with opposite shifts and laser phases, and flip the bit back. Before relabeling, the second block has the same population history and the opposite conditional phase. Relabeling exchanges even and odd inputs. This changes the second conditional phase back to $`\pi/2`$, so the complete gate has conditional phase $`\pi`$.

For the population contrast, the same relabeling gives $`d(t+T/2)=-d(t)`$ on the first half of the gate, where $`T=4L`$. Its signed area is zero. A constant perturbation coupling to the total Rydberg number gives no first-order conditional phase shift on that pair.

Now start the second pair a time $`\tau`$ later. Use the isolated driven gates as the reference evolution in the interaction representation. Both pairs remain in the calculation. To first order a bond contributes its strength times the integral of the product of the two isolated endpoint populations. The [phase derivation](../science/phase.md) explains how averaging the negatives of the sixteen relative return phases with parity signs gives, per unit mean bond strength,

```math
C(\tau)=\frac{1}{16}\int d(t)d(t-\tau)\,dt .
```

The factor of one sixteenth comes from averaging over four inputs on each of two pairs. Each atom carries half the signed pair contrast by symmetry. The two factors of one half turn the sum of the four bond strengths into their mean. The contrast is zero outside the gate. At simultaneous starts, two negative values multiply to give a positive contribution just as two positive values do. At a half-gate delay, only half the interval overlaps and the signs are opposite throughout that overlap. Thus $`C(T/2)=-C(0)/2`$, even though the two halves together have zero signed area.

## Compare three timings

The [numerical check](../verification/README.md) integrates the trace and independently propagates the four atoms. For the same echoed pulse, $`T\approx15.800191`$.

| Start delay as a fraction of T | Predicted slope in inverse Rabi units | Duration of both gates together |
| ---: | ---: | ---: |
| 0 | +0.256376 | 1.000000 T |
| 0.263684 | Approximately zero | 1.263684 T |
| 0.5 | −0.128188 | 1.500000 T |

Continuity guarantees a zero somewhere between the first and last rows. The middle row locates one numerically. The two gate windows still overlap for about **73.63%** of one gate duration.

What would the apparatus see? Put one atom in a superposition. For each of the eight strings on the remaining atoms, read the phase of 1 relative to 0, subtract the isolated reference and unwrap near zero. Add the four even-string differences, subtract the four odd-string differences and divide by sixteen. Each difference already accounts for two inputs. Under the [Ramsey protocol](../science/experiment.md) this combination isolates the four-body phase to first order.

The zero above concerns the slope with respect to weak coupling. At a finite coupling the phase can have a residual. The [finite-coupling analysis](../science/finite.md) treats the return phase and the Ramsey signal separately for the phase-only design. Leakage and other phases also affect the full operation. For four cross bonds of 0.001 times (1, 0.8, 0.7, 1.5) in Rabi units, the simulated echoed gate has entanglement infidelity of 1.144 parts per million at 10% delay and 1.821 at the delay in the middle row. Timing the two gates therefore requires a choice of performance measure.
