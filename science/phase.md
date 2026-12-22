# From an isolated gate to a four-atom phase

Two calibrated gates can acquire a phase together. Is there a contribution involving **all four inputs**, even after removing every phase involving three or fewer? We can predict its leading coefficient from the isolated gates.

## Assumptions and observable

Label the pairs A and B. The isolated evolution is a tensor product of two closed-system gates. Each returns each computational basis state to itself up to phase. The examples implement controlled-Z (CZ) up to known local phases. No intermediate closure is required unless a bit flip is inserted.

Use angular frequencies with $`\hbar=1`$. Keep the atoms fixed. Pair A starts at zero, B at delay $`\tau`$. Each has duration $`T`$ with no Rydberg excitation outside its own window on the ideal input trajectories. Add only the inter-pair interaction

```math
V=\sum_{i\in A,\,j\in B}J_{ij}n_i n_j,\qquad
J=\tfrac14\sum_{i,j}J_{ij}.
```

Here $`n_i`$ projects onto the Rydberg state of atom $`i`$. The four real bonds may differ. Let $`U`$ be the resulting unitary and $`U_0`$ the unitary with the cross interaction switched off, evaluated after both gates. For four-bit input $`z=(x,y)`$ define

```math
a_z=\langle z|U_0^\dagger U|z\rangle,\qquad
g_z=-\arg a_z,\qquad
g_4=\tfrac1{16}\sum_z(-1)^{|z|}g_z .
```

Use the phase continuous from zero coupling and $`|z|`$ for Hamming weight. The returns are nonzero sufficiently near zero coupling. The minus sign makes a positive energy shift contribute positively. Any phase independent of one bit cancels by summing over that bit. Thus $`g_4`$ is the coefficient of $`Z\otimes Z\otimes Z\otimes Z`$ in the diagonal table of negative return phases. With leakage the table still makes sense while returns remain nonzero. It need not describe a unitary on the computational space.

## Isolated measurements

Let $`p_i(x,t)`$ be the excitation probability on atom $`i`$ of an isolated pair given input $`x`$ at the **start** of the sequence. Use its local clock. Define

```math
\begin{aligned}
d_i(t)&=\sum_x(-1)^{|x|}p_i(x,t),\\
N(x,t)&=\sum_i p_i(x,t),\\
d(t)&=N(11,t)-N(10,t)-N(01,t)+N(00,t).
\end{aligned}
```

Here $`N`$ counts both excitations in a doubly excited pair. Extend the contrasts by zero outside the gate. Exchange symmetry gives $`d_1=d_2=d/2`$. The equality also holds for closed symmetric blocks separated by computational bit flips. Each single flip at a block boundary permutes the input labels of the next block, reversing the sign of both contrasts. Two flips preserve both signs.

## Response theorem

When both pairs use the same waveform with equal single-site contrasts, the response is

```math
\begin{aligned}
g_4(\tau)&=J C(\tau)+O((J_{\max}T)^2),\\
C(\tau)&=\tfrac1{16}\int_{\mathbb R} d(t)d(t-\tau)\,dt .
\end{aligned}
```

Here $`J_{\max}=\max_{ij}|J_{ij}|`$. The slope with respect to the mean bond assumes fixed bond ratios with nonzero mean. The integral has units of time. If the mean vanishes the linear term vanishes.

**Proof.** Put $`V_I(t)=U_0(t)^\dagger VU_0(t)`$ in the interaction picture. To first order, $`a_z=1-i\alpha_z+O((J_{\max}T)^2)`$ for fixed relative delay, where

```math
\begin{aligned}
\alpha_z
&=\int \langle z|V_I(t)|z\rangle\,dt\\
&=\sum_{ij}J_{ij}\int p_i^A(x,t)p_j^B(y,t-\tau)\,dt .
\end{aligned}
```

This factorization uses only the tensor product of the two isolated evolutions. Taking the negative phase gives the same real integral at first order. The parity sum factors over $`x,y`$, so for distinct or asymmetric pulses the linear term is exactly

```math
\tfrac1{16}\sum_{ij}J_{ij}
\int d_i^A(t)d_j^B(t-\tau)\,dt .
```

Substituting $`d/2`$ for each site gives the claimed formula. The [finite-coupling bound](finite.md) controls the remainder.

## Timing consequences

- **Synchronized starts.** $`C(0)=\int d(t)^2\,dt/16`$. It is positive whenever the contrast is nonzero on a set of positive measure. Cauchy–Schwarz gives $`|C(\tau)|\le C(0)`$. The [obstruction proof](obstruction.md) identifies pulse classes that cannot avoid this term by shaping two identical synchronized drives.
- **Signed area.** A uniform extra Rydberg energy shift probes $`-\int d(t)\,dt`$ through the first variation of the isolated conditional phase, as in [Jia et al.](../references/README.md). This follows from the same first-order calculation with the pair excitation number in place of $`V`$. Cancellation of this integral still allows a positive integral of the square.
- **An overlapping zero.** For nonzero contrast with zero signed area, exchanging the time and delay integrals gives $`\int C(\tau)\,d\tau=(\int d(t)\,dt)^2/16=0`$. The autocorrelation is continuous by continuity of translations in mean square. It is even, positive at zero and vanishes for $`|\tau|\ge T`$. It must therefore be negative somewhere in $`(0,T)`$ and pass through zero before then.

This last condition is sufficient. The [two constructions](pulses.md) give concrete crossings. An overlap of execution windows alone says nothing about activity at every instant or the size of other errors. The [Ramsey protocol](experiment.md) separates the phase question from an overall gate benchmark.
