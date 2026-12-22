# Why identical simultaneous drives leave a phase

At zero delay the [linear coefficient](phase.md) is the integral of a square divided by 16. Can a pulse keep the conditional excitation contrast identically zero? In two common idealizations the answer is no.

A logical zero is dark. A common complex Rabi frequency $`\Omega(t)`$ couples each logical one to a single Rydberg level, with real energy shift $`\Delta(t)`$. Start with a symmetric driven block on computational basis states. A later ideal bit flip between closed blocks can reverse the sign of the contrast. It cannot subtract an earlier contribution to the square when both pairs run the same sequence simultaneously.

## Perfect blockade

Exclude double excitation within a pair. For $`n=1,2`$ active ones, the drive connects the initial state to the normalized symmetric single excitation of the active atoms. The coupling gains a factor $`\sqrt n`$ because each excitation path has the same amplitude. Write the sector amplitudes as $`(a_n,b_n)`$, initially $`(1,0)`$. The Hamiltonian is

```math
H_n=\begin{pmatrix}
0&\sqrt n\,\Omega^*/2\\
\sqrt n\,\Omega/2&\Delta
\end{pmatrix}.
```

Assume bounded piecewise continuous controls. Set $`p_n=|b_n|^2`$ and $`c_n=a_n^* b_n/\sqrt n`$. These sector populations give $`d=p_2-2p_1`$. The Schrödinger equation yields

```math
\begin{aligned}
\dot c_n&=-i\Delta c_n-i\Omega(1-2p_n)/2,\\
\dot p_n&=-n\,\mathrm{Im}(\Omega^*c_n).
\end{aligned}
```

If the integral of the square vanished, continuity would force $`d=0`$ everywhere. Its derivative would then imply $`\mathrm{Im}(\Omega^*r)=0`$ almost everywhere, with $`r=c_2-c_1`$. Subtracting the coherence equations gives

```math
\frac{d}{dt}|r|^2
=2(p_2-p_1)\,\mathrm{Im}(\Omega^*r)=0 .
```

Initially $`r=0`$, so $`c_2=c_1`$. But normalization implies $`|c_n|^2=p_n(1-p_n)/n`$. With $`p_2=2p_1`$ this would require $`p_1(1-p_1)=p_1(1-2p_1)`$. Hence $`p_1=0`$ throughout and the coherence equation forces $`\Omega=0`$ almost everywhere. Any nontrivial drive in this model therefore produces a positive simultaneous coefficient.

## Finite blockade for square segments

Let double excitation have an additional real energy $`B\ne0`$. Take the first constant segment with nonzero drive and duration, set time zero at its beginning, and choose the excited-state phase so $`\Omega`$ is real. The single-active Hamiltonian is as above. For two active atoms the three levels are the initial state, the normalized symmetric single excitation and the double excitation. Now use

```math
H=\begin{pmatrix}
0&\Omega/\sqrt2&0\\
\Omega/\sqrt2&\Delta&\Omega/\sqrt2\\
0&\Omega/\sqrt2&2\Delta+B
\end{pmatrix},\qquad N=\mathrm{diag}(0,1,2).
```

The double excitation contributes **twice** to $`N`$. In this section $`d`$ is the expectation of this number minus twice the single-active population. Its first possibly nonzero coefficient is

```math
d(t)=-\frac{B\Omega^4(4B+9\Delta)}{1440}t^6+O(t^8).
```

At the exceptional shift $`\Delta=-4B/9`$ the leading term becomes

```math
d(t)=\frac{B^2\Omega^4(4B^2+81\Omega^2)}{4354560}t^8+O(t^{10}).
```

This coefficient is strictly positive. Thus any such nonzero first segment rules out identically zero contrast at finite nonzero blockade.

**Derivation and exact check.** For either real Hamiltonian let $`v_0`$ be the ground basis vector, $`v_j=(2H)^j v_0`$, and take the corresponding excitation number. Odd coefficients vanish by complex conjugation under time reversal. For even $`k`$ the coefficient of the expected number multiplied by $`2^k k!`$ is

```math
\sum_{j=0}^k(-1)^{j+k/2}\binom{k}{j}
v_j^{\mathsf T}N v_{k-j}.
```

This is the product of the two exponential series. Subtract twice the single-atom expression. The coefficients at orders zero, two and four cancel. [An integer check](../verification/check_onset.py) verifies these cancellations and the two displayed identities. It uses the unnormalized middle vector, so its squared-amplitude weight is two and the doubled Hamiltonian has integer polynomial entries. Each tested polynomial has degree at most eight in each variable. Agreement at nine distinct values of every variable on a Cartesian grid proves the identities by successive univariate interpolation. For order eight substitute $`B=9j,\ \Delta=-4j`$ first.

## Scope

The finite-blockade conclusion concerns the onset of piecewise constant drives. The [phase formula](phase.md) at finite blockade also requires isolated gates that close at that blockade. The [worked pulse timings](pulses.md) assume perfect blockade. Nothing here sets a pulse-independent minimum magnitude, rules out dissimilar pulses or guarantees a performance gain. A nonzero mean bond is essential for the first-order simultaneous phase itself.
