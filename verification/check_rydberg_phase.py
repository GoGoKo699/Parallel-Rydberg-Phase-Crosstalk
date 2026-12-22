"""Check timing-dependent ZZZZ phases for two Rydberg gate designs.

Use angular frequencies in units of the Rabi frequency and times in its inverse.
Each pair has perfect internal blockade. The CLI and prediction() take delays
as fractions of the gate duration. zero() returns such a fraction. No hardware
data are used.
"""

import argparse
from dataclasses import dataclass
from functools import cached_property
from itertools import product
from math import cos, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply


def _segment(n, phase, shift, length):
    """Ground and bright states for an input with n active ones."""
    g = sqrt(n) * np.exp(1j * phase) / 2
    h = np.array([[0, g.conjugate()], [g, shift]])
    return expm(-1j * length * h)


def _half_gate(d):
    """Two square segments producing a closed conditional phase."""
    length = 2 * pi / sqrt(2 + d*d)
    u = _segment(1, 0, -d, length)
    jump = np.angle(-u[1, 1] / u[0, 0])
    amps = []
    for n in (1, 2):
        pair = _segment(n, jump, -d, length) @ _segment(n, 0, -d, length)
        np.testing.assert_allclose(pair[1, 0], 0, atol=1e-12)
        amps.append(pair[0, 0])
    return np.angle(amps[1] / amps[0]**2), float(jump), length


def _scalar(n, length):
    """Scalar closure equation for the four-phase construction."""
    r = sqrt(n + 0.3**2)
    a = cos(r*length/2) + 0.3j * sin(r*length/2) / r
    b = sqrt(n) * sin(r*length/2) / r
    return (np.exp(-0.3j*length) * a*a).real / b**2


@dataclass(frozen=True)
class Pulse:
    name: str
    length: float
    phases: tuple[float, ...]
    shifts: tuple[float, ...]

    @property
    def duration(self):
        return 4 * self.length

    @cached_property
    def _starts(self):
        """Isolated two-level amplitudes before each square segment."""
        rows = []
        for n in (1, 2):
            state = np.array([1, 0], dtype=complex)
            starts = []
            for k, (phase, shift) in enumerate(zip(self.phases, self.shifts)):
                if k == 2 and self.name == "echoed":
                    # The first half closed. Track the relabeled inputs afresh.
                    np.testing.assert_allclose(state[1], 0, atol=1e-12)
                    state = np.array([1, 0], dtype=complex)
                starts.append(tuple(state))
                state = _segment(n, phase, shift, self.length) @ state
            np.testing.assert_allclose(state[1], 0, atol=1e-12)
            rows.append(starts)
        return rows

    def response(self, t):
        """Signed Rydberg population contrast d(t) at absolute time t."""
        if t < 0 or t >= self.duration:
            return 0.0
        i = min(int(t / self.length), 3)
        shift = self.shifts[i]
        drive = np.exp(1j * self.phases[i])

        def population(n):
            a, b = self._starts[n-1][i]
            freq = sqrt(n + shift**2)
            arg = freq * (t - i*self.length) / 2
            z = sqrt(n)*drive*a + shift*b
            return abs(cos(arg)*b - 1j*sin(arg)*z/freq)**2

        # One X between closed halves reverses the input parity.
        sign = -1 if self.name == "echoed" and i >= 2 else 1
        return sign * (population(2) - 2*population(1))


def make_pulse(name):
    """Solve pulse parameters from closure and conditional-phase constraints."""
    if name == "echoed":
        d = brentq(lambda x: _half_gate(x)[0] - pi/2, 0.65, 0.90, xtol=1e-14)
        angle, jump, length = _half_gate(d)
        np.testing.assert_allclose(angle, pi/2, atol=1e-12, rtol=0)
        return Pulse(name, length, (0, jump, 0, -jump), (-d, -d, d, d))
    if name == "phase-only":
        length = brentq(lambda t: _scalar(1, t) - _scalar(2, t), 2.840, 2.841,
                        xtol=1e-14)
        v = 0.3 * length
        h = (float(np.arccos(_scalar(1, length))) - v) / 2
        a, b = v - h, v + h
        return Pulse(name, length, (a, b, -b, -a), (0.3,)*4)
    raise ValueError("Choose 'echoed' or 'phase-only'.")


def prediction(pulse, fraction):
    """Return the phase slope C at lag fraction * T per unit mean coupling."""
    if not 0 <= fraction <= 1:
        raise ValueError("Delay fractions must lie in [0, 1].")
    lag = fraction * pulse.duration
    if fraction == 1:
        return 0.0
    points = sorted({k*pulse.length + offset for k in range(1, 4)
                     for offset in (0, lag) if lag < k*pulse.length + offset < pulse.duration})
    d = pulse.response
    return quad(lambda t: d(t)*d(t-lag), lag, pulse.duration, points=points,
                epsabs=1e-12, epsrel=1e-12)[0] / 16


def zero(pulse):
    """One bracketed crossing as a fraction of T. No uniqueness assumption."""
    bracket = (0.15, 0.17) if pulse.name == "phase-only" else (0.25, 0.30)
    return brentq(lambda f: prediction(pulse, f), *bracket, xtol=1e-14)


class FourAtoms:
    """Direct propagation on every allowed four-atom state, including leakage."""

    def __init__(self, pulse):
        self.pulse = pulse
        # Each site is 0, 1 or 2 (Rydberg). Hard blockade excludes only 22.
        pair = [x for x in product(range(3), repeat=2) if x != (2, 2)]
        self.states = [x + y for x in pair for y in pair]
        self.inputs = [i for i, x in enumerate(self.states) if 2 not in x]
        self.parity = np.array([(-1)**sum(self.states[i]) for i in self.inputs])
        self.initial = np.eye(64, dtype=complex)[:, self.inputs]
        x_rows = [pair.index(((1-i if i < 2 else 2), j)) for i, j in pair]
        x = np.eye(8)[x_rows]
        self.flip = (np.kron(x, np.eye(8)), np.kron(np.eye(8), x))

        # Assemble individual site drives without using the two-level reduction.
        self.blocks = []
        for shift, phase in zip(pulse.shifts, pulse.phases):
            h = np.zeros((8, 8), dtype=complex)
            for k, bits in enumerate(pair):
                h[k, k] = shift * bits.count(2)
                for i in range(2):
                    if bits[i] == 1 and 2 not in bits:
                        raised = list(bits)
                        raised[i] = 2
                        j = pair.index(tuple(raised))
                        h[j, k] = np.exp(1j*phase) / 2
                        h[k, j] = h[j, k].conjugate()
            self.blocks.append(h)

    def propagate(self, fraction, coupling, bonds):
        """Evolve 16 basis inputs with the given four relative bond weights."""
        if not 0 <= fraction <= 1:
            raise ValueError("Delay fractions must lie in [0, 1].")
        interaction = np.diag([
            coupling * sum(bonds[i][j] for i, j in product(range(2), repeat=2)
                           if x[i] == 2 and x[j+2] == 2)
            for x in self.states
        ])
        # The clock counts segment lengths, so coincident boundaries are shared.
        offset = 4 * fraction
        times = sorted({k + start for k in range(5) for start in (0, offset)})

        def block(u):
            return self.blocks[int(u)] if 0 <= u < 4 else np.zeros((8, 8))

        state = self.initial
        for a, b in zip(times, times[1:]):
            mid = (a+b)/2
            h = (np.kron(block(mid), np.eye(8)) + np.kron(np.eye(8), block(mid-offset))
                 + interaction)
            dt = (b-a) * self.pulse.length
            state = expm_multiply(csr_matrix(-1j*dt*h), state)
            if self.pulse.name == "echoed":
                for start, flip in zip((0, offset), self.flip):
                    if b in (start+2, start+4):
                        state = flip @ state
        return state

    def reference(self, fraction):
        """Verify closure, tensor factorization and both isolated CZ phases."""
        ref = self.propagate(fraction, 0, UNEQUAL)
        amps = np.diag(ref[self.inputs, :])
        np.testing.assert_allclose(ref, self.initial*amps, atol=1e-11, rtol=0)
        grid = amps.reshape(4, 4)
        np.testing.assert_allclose(abs(grid), 1, atol=1e-11, rtol=0)
        separable = np.outer(grid[:, 0], grid[0, :]) / grid[0, 0]
        np.testing.assert_allclose(grid, separable, atol=1e-11, rtol=0)
        for q in (grid[:, 0], grid[0, :]):
            np.testing.assert_allclose(q[3]*q[0] / (q[1]*q[2]), -1, atol=1e-11, rtol=0)
            if self.pulse.name == "phase-only":
                np.testing.assert_allclose(q, [1, -1, -1, -1], atol=1e-11, rtol=0)
        return ref

    @staticmethod
    def coherence(out):
        """Simulate all eight Ramsey settings on atom 1, summing over spectators."""
        # The computational columns are ordered 0000 through 1111.
        plus = (out[:, :8] + out[:, 8:]) / sqrt(2)
        # Rows 0:24 and 24:48 have the same spectator basis for atom 1 in 0 and 1.
        # Level 2 of atom 1 contributes zero to both measured quadratures.
        return 2 * np.sum(plus[:24].conj() * plus[24:48], axis=0)

    def phases(self, ref, out):
        """Signed generator phase and the Ramsey estimate near zero coupling."""
        returns = np.sum(ref.conj()*out, axis=0)
        phase = -self.parity @ np.angle(returns) / 16
        relative = self.coherence(out) * self.coherence(ref).conj()
        ramsey = self.parity[:8] @ np.angle(relative) / 16
        return np.array([phase, ramsey])

    def slopes(self, fraction, ref, bonds, h=1e-5):
        """Check both first derivatives against the predicted bond-mean law."""
        plus = self.phases(ref, self.propagate(fraction, h, bonds))
        minus = self.phases(ref, self.propagate(fraction, -h, bonds))
        slopes = (plus - minus) / (2*h)
        expected = np.mean(bonds) * prediction(self.pulse, fraction)
        np.testing.assert_allclose(slopes, expected, rtol=0, atol=1e-8)
        return slopes

    def metrics(self, fraction, ref, bonds, coupling=1e-3):
        """Four-body return phase, mean leakage and entanglement infidelity."""
        out = self.propagate(fraction, coupling, bonds)
        phase = self.phases(ref, out)[0]
        leak = np.delete(out, self.inputs, axis=0)
        # For isometries this residual norm equals 1 - |Tr(ref† out)/16|².
        # Evaluating it directly avoids cancellation near a perfect gate.
        overlap = np.vdot(ref, out) / 16
        leakage = np.linalg.norm(leak)**2/16
        infidelity = np.linalg.norm(out-overlap*ref)**2/16
        np.testing.assert_allclose(
            [leakage, infidelity],
            [1 - np.linalg.norm(out[self.inputs, :])**2/16, 1 - abs(overlap)**2],
            atol=1e-11, rtol=0,
        )
        return phase, leakage, infidelity

    def finite_zeros(self, bonds, coupling=1e-3):
        """Return (fraction, other phase) for the direct and Ramsey zeros."""
        def signals(f):
            ref = self.reference(f)
            return self.phases(ref, self.propagate(f, coupling, bonds))

        bracket = (0.14, 0.18) if self.pulse.name == "phase-only" else (0.25, 0.30)
        results = []
        for i in (0, 1):
            f = brentq(lambda y: signals(y)[i], *bracket, xtol=1e-13)
            phases = signals(f)
            np.testing.assert_allclose(phases[i], 0, atol=1e-12)
            results.append((f, phases[1-i]))
        return results


UNEQUAL = ((1.0, 0.8), (0.7, 1.5))  # unit mean


def verify(pulse, delays=None):
    """Run the delay scan and bond controls. Tolerances are absolute."""
    model = FourAtoms(pulse)
    crossing = zero(pulse)
    np.testing.assert_allclose(prediction(pulse, crossing), 0, atol=1e-11)
    if pulse.name == "echoed":
        np.testing.assert_allclose(prediction(pulse, 0.5), -prediction(pulse, 0)/2,
                                   atol=1e-11, rtol=0)
    print(f"\n{pulse.name}  segment={pulse.length:.12f}  T={pulse.duration:.12f}")
    print("phases", pulse.phases, "shifts", pulse.shifts)
    print(f"zero/T={crossing:.12f}  overlap={1-crossing:.12f}")
    print("delay/T      predicted      direct slope   Ramsey slope   "
          "g4 (rad)         leakage          infidelity")
    if delays is None:
        delays = (0, 0.1, crossing, 0.35, 0.5, 0.75, 1)
    for f in delays:
        ref = model.reference(f)
        direct, ramsey = model.slopes(f, ref, UNEQUAL)
        values = model.metrics(f, ref, UNEQUAL)
        print(f"{f:.9f} {prediction(pulse, f): .10f} {direct: .10f} {ramsey: .10f}",
              "  ".join(f"{value: .8e}" for value in values))

    # A single bond has mean 1/4. The signed zero-mean control is algebraic.
    ref = model.reference(0)
    for bonds in [((1, 1), (1, 1)), ((0, 0), (1, 0)), ((1, -1), (0.7, -0.7))]:
        direct, ramsey = model.slopes(0, ref, bonds)
        print(f"control at zero delay  mean={np.mean(bonds):.2f}  "
              f"direct={direct:.10f}  Ramsey={ramsey:.10f}")

    (f, ramsey), (g, direct) = model.finite_zeros(UNEQUAL)
    print(f"return-phase zero at J=0.001  delay/T={f:.10f}  Ramsey={ramsey:.6e} rad")
    print(f"Ramsey zero at J=0.001        delay/T={g:.10f}  g4={direct:.6e} rad")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group()
    choices.add_argument("--pulse", choices=["echoed", "phase-only"], help="default: both")
    choices.add_argument("--phase-only", dest="pulse", action="store_const", const="phase-only")
    parser.add_argument("--delays", type=float, nargs="+", help="replace scan by fractions in [0, 1]")
    args = parser.parse_args()
    if args.delays and any(not 0 <= f <= 1 for f in args.delays):
        parser.error("delay fractions must lie in [0, 1]")
    for name in ([args.pulse] if args.pulse else ["echoed", "phase-only"]):
        verify(make_pulse(name), args.delays)
    print("All closure, slope, Ramsey, bond and finite-coupling checks passed.")


if __name__ == "__main__":
    main()
