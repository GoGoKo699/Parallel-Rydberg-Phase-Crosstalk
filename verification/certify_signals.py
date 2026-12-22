"""Direct interval propagation at finite coupling for the phase-only pulse.

Run with Python 3.10+ in the same directory as certify_crossing.py. No
third-party libraries are needed. All input strings and spectator levels
are retained. Each invariant block has at most nine states.
"""

from itertools import product
from math import factorial

from certify_crossing import (DELTA, Q, Interval, add, bar, gate_interval,
                              mul, phase_factors, real, require, scale)

ONE = (real(1), real(0))
ZERO = (real(0), real(0))
# Labels 0 and 1 refer to computational levels, 2 to Rydberg.
BONDS = ((10, 8), (7, 15))  # divide by 10,000 for the physical couplings
DEGREE = 80


def block(pair):
    """Dark zeros are fixed. Only one active atom per pair can be raised."""
    return [pair] + [pair[:k]+(2,)+pair[k+1:] for k in (0, 1) if pair[k]]


def generator(states, drives, dt):
    """Sparse rows of -i H dt. A missing drive also switches off its shift."""
    rows = []
    for z in states:
        energy = real(0)
        edges = []
        for k, w in enumerate(drives):
            if w is None:
                continue
            for i in (2*k, 2*k+1):
                if z[i] == 0:
                    continue
                if z[i] == 2:
                    energy += DELTA
                target = z[:i]+(3-z[i],)+z[i+1:]
                if target in states:
                    entry = w if z[i] == 2 else bar(w)
                    edges.append((states.index(target), scale(entry, dt/2)))
        if 2 in z[:2] and 2 in z[2:]:
            energy += real(BONDS[z[:2].index(2)][z[2:].index(2)])/10000
        edges.append((states.index(z), (energy*dt, real(0))))
        rows.append([(j, (b, -a)) for j, (a, b) in edges])
    return rows


def advance(rows, state):
    # Hermiticity and the row sum bound give ||H dt||_2 < 8. On a true
    # unit input the integral Taylor remainder is at most 8^81/81!.
    result = state
    term = state
    for k in range(1, DEGREE+1):
        step = []
        for row in rows:
            total = ZERO
            for j, entry in row:
                total = add(total, mul(entry, term[j]))
            step.append((total[0]/k, total[1]/k))
        result = [add(u, v) for u, v in zip(result, step)]
        term = step
    pad = Interval(-1, 1)
    return [add(z, (pad, pad)) for z in result]


def branches(ell, delay):
    """Map each input to its output after removing its ideal sign."""
    waves = phase_factors(ell)
    require(0 < delay.lo <= delay.hi < ell.lo and ell.hi < 3*Q, "segment order")
    # Each pair runs four pieces. There are nine constant joint pieces.
    steps = []
    for i, w in enumerate(waves):
        steps.append(((w, waves[i-1] if i else None), delay))
        steps.append(((w, w), ell-delay))
    steps.append(((None, waves[-1]), delay))
    out = {}
    for z in product(range(2), repeat=4):
        x, y = z[:2], z[2:]
        if not any(x) or not any(y):
            out[z] = {z: ONE}
            continue
        basis = [a+b for a in block(x) for b in block(y)]
        state = [ONE]+[ZERO]*(len(basis)-1)
        # Each driven pair contributes -1 to the isolated amplitude.
        for drives, width in steps:
            state = advance(generator(basis, drives, width), state)
        out[z] = dict(zip(basis, state))
    return out


def signed_products(out):
    """Arguments of the products are 16 times the corresponding phases."""
    returns, fringes = ONE, ONE
    for z, state in out.items():
        amp = state[z]
        returns = mul(returns, amp if sum(z) % 2 else bar(amp))
        if z[0]:
            continue
        other = out[(1,)+z[1:]]
        q = ZERO
        for y, v in state.items():
            q = add(q, mul(bar(v), other.get((1,)+y[1:], ZERO)))
        fringes = mul(fringes, bar(q) if sum(z) % 2 else q)
    return returns, fringes


def main():
    require(8**(DEGREE+1)*Q < factorial(DEGREE+1), "Taylor precision")
    ell = gate_interval()
    # The second derivative of either imaginary product in the delay
    # fraction is bounded by 2430^2. See science/finite.md. Thus the
    # interpolation error in each 1e-7 bracket is at most this margin.
    require(4*ell.hi*9*26015 < 270*10000*Q, "time derivative bound")
    margin = real(2430**2)/(8*10**14)
    print("interpolation bound", margin.show(14))
    for at, signs in ((1607020, (1, 1)), (1607021, (1, -1)),
                      (1607025, (1, -1)), (1607026, (-1, -1))):
        frac = real(at)/10**7
        vals = signed_products(branches(ell, 4*ell*frac))
        print("delay", frac.show(7))
        for name, (re, im), sign in zip(("return", "Ramsey"), vals, signs):
            print("  ", name, "imaginary part", im.show(13))
            require(re.lo > 0 and (sign*im).lo > 0, "unresolved product sign")
        other = vals[0][1] if at < 1607025 else -vals[1][1]
        require(other.lo > margin.hi, "other signal may cross inside bracket")
    print("Separate finite-coupling sign brackets certified.")


if __name__ == "__main__":
    main()
