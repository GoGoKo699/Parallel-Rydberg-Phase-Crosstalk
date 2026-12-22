# Two overlapping CZ constructions

Both examples use [perfect blockade](obstruction.md), a dark logical zero, and unit Rabi magnitude on a driven segment. Time is in inverse Rabi units and laser phases are in radians. The diagonal shift $`\Delta`$ is the energy of a Rydberg excitation in the rotating frame. Pair A and pair B require separately timed controls. The examples cancel a four-atom coefficient. Neither waveform was optimized for speed or robustness.

## A common building block

For a square segment of length $`\ell`$ and phase $`\phi`$ take $`\Omega=e^{i\phi}`$. In sector $`n=1,2`$ define

```math
\begin{aligned}
R_n&=\sqrt{n+\Delta^2},\qquad
B_n=\sqrt n\,\sin(R_n\ell/2)/R_n,\\
A_n&=\cos(R_n\ell/2)+i\Delta\sin(R_n\ell/2)/R_n .
\end{aligned}
```

Subtract half the trace from the two-level Hamiltonian and square it to get $`R_n^2 I/4`$. Its propagator including the common phase is

```math
U_n(\phi)=e^{-i\Delta\ell/2}
\begin{pmatrix}
A_n&-iB_n e^{-i\phi}\\
-iB_n e^{i\phi}&A_n^*
\end{pmatrix}.
```

Write the isolated logical phases as $`\theta_{00},\theta_{01},\theta_{10},\theta_{11}`$. A conditional phase $`\theta_{11}-\theta_{10}-\theta_{01}+\theta_{00}=\pi`$ modulo $`2\pi`$ is CZ up to a global phase and local Z rotations. Apply or track those corrections separately.

## Echoed gate

Adapt the [two-pulse construction of Levine et al.](../references/README.md) to a conditional phase of $`\pi/2`$. Set

```math
\Delta=-D,\qquad
\ell=\frac{2\pi}{\sqrt{2+D^2}},\qquad
e^{i\xi}=-A_1^*/A_1 .
```

Use phases zero and $`\xi`$. In sector two each segment makes a complete cycle. In sector one the return condition follows from $`e^{i\xi}A_1+A_1^*=0`$. Multiplication gives the sector-one and sector-two return amplitudes $`e^{iD\ell} A_1/A_1^*`$ and $`e^{iD\ell}`$.

For $`0.65\le D\le0.90`$ the angle $`R_1\ell/2`$ lies between $`\pi/2`$ and $`\pi`$, so $`\beta=\arg(-A_1)`$ lies in the first quadrant. Choose a solution of

```math
D\ell+4\beta=3\pi/2 .
```

The continuous left side is between 4.45 and 4.46 at 0.65 and between 5.15 and 5.16 at 0.90. These loose bounds follow by substitution, for example using the sine and cosine series through degree 16 and the alternating arctangent series through degree 15 for the ratio of imaginary to real parts of $`-A_1`$. Thus a solution exists, and the conditional phase factor $`e^{-iD\ell}(A_1^*/A_1)^2`$ is $`i`$.

| Segment | Phase | Shift | Operation immediately after |
| --- | ---: | ---: | --- |
| 1 | 0 | −D | None |
| 2 | ξ | −D | X on the first atom |
| 3 | 0 | D | None |
| 4 | −ξ | D | X on the first atom |

The X swaps the computational levels and fixes the Rydberg level. It is instantaneous in this model. Changing the signs of shift and laser phase complex-conjugates each propagator up to conjugation by the diagonal matrix with entries 1 and −1. The second block therefore has the same excitation histories and opposite logical phases for the same starting input. The single X at the midpoint relabels the input and reverses its parity. Consequently the conditional phases add to $`\pi`$ while the contrast satisfies $`d(t+T/2)=-d(t)`$ in the first half, where $`T=4\ell`$.

The [autocorrelation](phase.md) now gives $`C(T/2)=-C(0)/2`$. A zero must occur between simultaneous and half-delayed starts. Solving gives approximately $`D=0.728149148058`$, $`\xi=2.223510100877`$, $`\ell=3.950047710185`$, with one zero near $`0.263684394381T`$.

## Phase-only gate

Fix $`\Delta=0.3`$ throughout. Use four equal segments with laser phases $`(a,b,-b,-a)`$ and no local flips. Define

```math
v=\Delta\ell,\qquad
f_n=\frac{\mathrm{Re}(e^{-iv}A_n^2)}{B_n^2}.
```

Take any root of $`f_1=f_2`$ in the closed interval

```math
[2.8401967906726093142704569728,\,
 2.8401967906726093142704569729].
```

[Integer interval arithmetic](../verification/certify_crossing.py) gives opposite signs for the difference at the endpoints, positive first. It checks the nonzero denominators and real square roots throughout the interval. Define

```math
2h=\arccos(f_1)-v,\qquad a=v-h,\qquad b=v+h.
```

Here $`0\lt 2h\lt\pi`$. The phases are approximately 0.486703495681 and 1.217414578723. Use the defining equations for precision work.

**Why it closes.** Drop the common phase $`e^{-iv}`$ from the first two segments and call the remaining propagator $`W`$. The first column of $`W`$ is

```math
\begin{pmatrix}
A_n^2-B_n^2 e^{-2ih}\\
-2i B_n e^{iv}\mathrm{Re}(A_n e^{ih})
\end{pmatrix}.
```

After multiplying the column by $`e^{-iv}`$ the lower entry is purely imaginary. The real part of the upper entry vanishes since $`\cos(v+2h)=f_n`$. The last two segments implement the transpose of the first two because $`U_n(-\phi)=U_n(\phi)^{\mathsf T}`$. The return amplitude is the sum of the **squares** of two purely imaginary entries of a unit vector. It equals −1. Both sectors close, giving the logical diagonal $`(1,-1,-1,-1)`$. A Z on each atom completes the CZ.

## Certifying the correlation integral

Within a segment write the excited amplitude after removing its common phase as $`u\cos(R_n t/2)+w\sin(R_n t/2)`$, with time measured from the segment start. For starting amplitudes $`(a_0,b_0)`$ the propagator gives

```math
u=b_0,\qquad w=-i(\sqrt n\, e^{i\phi}a_0+\Delta b_0)/R_n .
```

The squared modulus has a constant term, a cosine coefficient $`(|u|^2-|w|^2)/2`$ and a sine coefficient $`\mathrm{Re}(u^*w)`$ at frequency $`R_n`$. Thus the contrast uses frequencies $`0,\pm R_1,\pm R_2`$. A positive delay shorter than one segment splits the overlap into seven pieces. On each piece the program integrates the 25 products of complex exponentials by their endpoint differences, or by multiplication by length for a zero frequency sum.

The code uses integers in units of $`10^{-35}`$, rounding each endpoint outward. It encloses roots by integer square root and computes phase factors with the positive half-angle formulas. For sine and cosine it checks $`|x|\le9`$ and adds one unit of uncertainty after the degree-78 Taylor polynomial, since $`9^{79}/79!\lt10^{-35}`$. It verifies opposite signs at delays $`0.16078275018T`$ and $`0.16078275020T`$. This proves existence of a zero in that particular interval for the exact pulse.

The [finite-coupling proof](finite.md) shows how the zeros move when the cross interaction is nonzero. The [experiment](experiment.md) explains what an actual timing scan would measure.
