# What does a parallel gate tell us that a single gate cannot?

A two-atom gate can return every input to the computational space and acquire the intended conditional phase. Running a second gate nearby adds four weak interactions between the pairs. The [phase calculation](../science/phase.md) asks which part of the resulting phase depends jointly on **all four input bits** and how it changes when one start time moves.

## Parallel operation and competing sources of error

[Levine et al. (2019)](https://arxiv.org/abs/1908.06101) demonstrated parallel gates on separate clusters. Their two-pulse controlled-phase protocol uses a global drive and a change in laser phase. [Evered et al. (2023)](https://arxiv.org/abs/2304.05420) demonstrated high-fidelity parallel entangling gates with shaped pulses. These experiments motivate testing how much a calibration on one pair can predict about two pairs.

**The closest physical comparison** is [Jaschke et al. (2024)](https://arxiv.org/abs/2210.03763). They explicitly identify the four extra interactions between simultaneous CZ gates. Their [Figs. 2 and 4 and discussion of Eq. (5)](https://arxiv.org/pdf/2210.03763#page=6) connect spacing, circuit depth, state fidelity, integrated excitation and final Rydberg population. [Li, Peng and Wang (2026)](https://arxiv.org/abs/2608.17331) study residual interactions at spacings allowed by a compiler, including scheduling and error-correction consequences. Here the positions stay fixed during the timing scan. The observable is a signed first-order phase coefficient. It can pass through zero while appreciable leakage remains.

Two other effects can complicate that scan.

- [Warttmann et al. (2026)](https://arxiv.org/abs/2507.10356) study addressing light reaching a third atom and design an echo to suppress the resulting error. The interaction here acts between atoms on two driven pairs even with perfect optical addressing.
- [Bluvstein et al. (2026)](https://www.nature.com/articles/s41586-025-09848-5), Methods on decay to Rydberg P states and Extended Data Fig. 6g, discuss a dependence on the wait between repeated gates. Long-lived decay products can perturb later gates. The coherent calculation assumes no such population. The [experiment](../science/experiment.md) therefore needs to distinguish relative start time within a layer from the waiting time between trials.

## Three different uses of a population history

**Exposure.** [Zhao et al. (2026)](https://arxiv.org/abs/2611.07388) bound the Rydberg exposure of an exact globally driven CZ under perfect blockade. With a dark zero state, one active input gives excitation probability p₁ and two active inputs give p₂. Averaging over the four computational inputs gives the time integral of (2p₁ + p₂)/4. That sum counts time at risk of decay.

**Detuning sensitivity.** [Jandura, Thompson and Pupillo (2023)](https://arxiv.org/abs/2210.06879) analyze the first-order response to detuning and the restrictions on robust pulses. [Jia et al. (2026)](https://arxiv.org/abs/2608.26446) separate leakage from phase response in [Eqs. (12)–(15)](https://arxiv.org/pdf/2608.26446#page=3). For a common positive energy shift of the Rydberg level, the derivative of the conditional phase is the negative integral of the contrast p₂ − 2p₁. Their [Eq. (A4)](https://arxiv.org/pdf/2608.26446#page=7) counts a double excitation twice at finite blockade.

**Simultaneous phase.** In this project the leading four-bit phase for identical simultaneous gates is proportional to the integral of the **square** of that contrast. A zero signed area can coexist with a strictly positive integral of the square. The [obstruction](../science/obstruction.md) explains why the contrast cannot vanish throughout the specified driven evolution. A relative delay replaces the square by a product of values at different times.

## Pulse design and the measurement

[Jandura and Pupillo (2022)](https://arxiv.org/abs/2202.00903) optimize gate duration, and [Fromonteil, Bluvstein and Pichler (2023)](https://arxiv.org/abs/2210.08824) construct robust sequences of resonant global pulses. The [two examples here](../science/pulses.md) test a different objective, cancellation of one phase coefficient at a nonzero overlap. In particular, Jia et al. flip both atoms in an echo to remove single-qubit phases. Flipping **one** atom between closed blocks reverses the input parity of the pair. This sign change and a conjugated second block give the echoed example its correlation zero. The phase-only example needs no intermediate flips.

[Tsai et al. (2025)](https://arxiv.org/abs/2407.20184) use frequency-dependent fidelity response functions to connect noise spectra to gate errors. The correlation here predicts a signed phase from a deterministic coupling. Its zero need not optimize the gate's fidelity, as the [numerical comparison](../verification/README.md) illustrates.

[Deng (2026)](https://arxiv.org/abs/2609.27629) uses Ramsey phase differences and a Walsh transform to recover coefficients of a diagonal error generator on a chosen phase branch. The four-atom test uses the same principle for a single coefficient near zero coupling. It needs both quadratures for eight spectator strings and an isolated reference. These measurements alone cannot characterize a general noisy channel.

For the underlying two-level dynamics and interference, the [learning guide](../learning/bridge.md) follows [Daniel A. Steck, *Quantum and Atom Optics*, revision 0.16.11](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/quantum-optics/quantum-optics-notes.pdf), §§5.2.2 and 5.4.

[Structured bibliography](works.bib) · [Scientific account](../science/README.md)

The comparison covers selected sources. It establishes neither priority nor an experimental improvement in parallel gate performance.
