"""Enclose a phase-only CZ and certify three four-atom phase zeros.

Run with Python 3.10+ and the standard library. All decisions use integer
arithmetic with outward rounding. The delays bracket a first-order zero, a
finite-coupling return-phase zero and an unconditional Ramsey phase zero.
Times are in inverse Rabi units and delay fractions refer to one gate duration.
"""

from dataclasses import dataclass
from math import factorial, isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


Q = 10**35


@dataclass(frozen=True)
class Interval:
    """Endpoints in units of 1/Q. Operators also accept plain integers."""

    lo: int
    hi: int

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        b = real(other)
        return Interval(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-real(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = real(other)
        vals = [s*t for s in (self.lo, self.hi) for t in (b.lo, b.hi)]
        return Interval(min(vals)//Q, -((-max(vals))//Q))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = real(other)
        require(b.lo*b.hi > 0, "divisor contains zero")
        return self * Interval(Q**2//b.hi, -((-Q**2)//b.lo))

    def show(self, places=15):
        scale = 10**places

        def fmt(n):
            a, b = divmod(abs(n), scale)
            sign = "-" if n < 0 else ""
            return f"{sign}{a}.{b:0{places}d}"

        return f"[{fmt(self.lo*scale//Q)}, {fmt(-((-self.hi*scale)//Q))}]"


def real(x):
    if isinstance(x, Interval):
        return x
    require(isinstance(x, int), "only integer scalars allowed")
    return Interval(x*Q, x*Q)


def sqrt(x):
    x = real(x)
    return Interval(isqrt(x.lo*Q), isqrt(x.hi*Q)+1)


def cis(x):
    """Enclose (cos x, sin x) by Taylor polynomials through degree 78."""
    require(-9*Q <= x.lo and x.hi <= 9*Q, "Taylor argument out of range")
    c, s = real(1), real(1)
    x2 = x*x
    for k in range(78, 1, -2):
        c = 1 - x2*c/(k*(k-1))
        if k < 78:  # sine has no degree 78 term
            s = 1 - x2*s/(k*(k+1))
    return c+Interval(-1, 1), x*s+Interval(-1, 1)


# Complex intervals are pairs of real intervals.
def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def scale(x, a):
    return a*x[0], a*x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def bar(x):
    return x[0], -x[1]


def norm(x):
    return x[0]*x[0]+x[1]*x[1]


DELTA = real(3)/10
FREQ = {n: sqrt(n+DELTA*DELTA) for n in (1, 2)}
FREQ.update({-n: -FREQ[n] for n in (1, 2)})
FREQ[0] = real(0)


def terms(n, ell):
    """Segment SU(2) parameters and the scalar gate equation."""
    r = FREQ[n]
    c, s = cis(r*ell/2)
    a = c, DELTA*s/r
    b = sqrt(n)*s/r
    f = mul(cis(-DELTA*ell), mul(a, a))[0]/(b*b)
    return a, b, f


def phase_factors(ell):
    """Compute exp(i times each laser phase) using only positive roots."""
    e = cis(DELTA*ell)
    f = terms(1, ell)[2]
    z = mul(bar(e), (f, sqrt(1-f*f)))  # exp(2ih)
    require(z[1].lo > 0, "half-angle branch ambiguous")
    h = sqrt((1+z[0])/2), sqrt((1-z[0])/2)
    a, b = mul(e, bar(h)), mul(e, h)
    return a, b, bar(b), bar(a)


def coefficients(ell):
    """Four finite Fourier series, each using time from its segment start."""
    phases = phase_factors(ell)
    segments = [{0: (real(0), real(0))} for _ in range(4)]
    for n, weight in ((1, -2), (2, 1)):
        c, s, _ = terms(n, ell)
        a, b = (real(1), real(0)), (real(0), real(0))
        for d, w in zip(segments, phases):
            # Within the segment the excited amplitude, up to a common phase,
            # is u cos(R t/2) + v sin(R t/2). Expand its squared modulus.
            u = b
            m = add(scale(mul(w, a), sqrt(n)), scale(b, DELTA))
            v = mul((0, -1), scale(m, real(1)/FREQ[n]))
            d[0] = add(d[0], (weight*(norm(u)+norm(v))/2, 0))
            d[n] = scale(((norm(u)-norm(v))/4, -mul(bar(u), v)[0]/2), weight)
            d[-n] = bar(d[n])
            # Advance by the stripped SU(2) propagator.
            a, b = (add(mul(c, a), scale(mul((0, -1), mul(bar(w), b)), s)),
                    add(mul(bar(c), b), scale(mul((0, -1), mul(w, a)), s)))
    return segments


def product_integral(i, h, u, v, width):
    """Integrate exp(i*(omega_i*(u+t) + omega_h*(v+t))) over 0..width."""
    start = FREQ[i]*u+FREQ[h]*v
    if i == -h:
        return scale(cis(start), width)
    fsum = FREQ[i]+FREQ[h]
    e0, e1 = cis(start), cis(start+fsum*width)
    return (e1[1]-e0[1])/fsum, (e0[0]-e1[0])/fsum


def correlation(ell, segments, x):
    require(0 < x.lo and x.hi < Q//4, "delay must be less than one segment")
    lag = 4*x*ell
    total = real(0)
    for k in range(4):
        # In segment k of the first pair, the delayed gate is either at the
        # end of segment k-1 or at the start of segment k.
        for j in range(max(0, k-1), k+1):
            u, v, width = (lag, 0, ell-lag) if k == j else (0, ell-lag, lag)
            for i, ci in segments[k].items():
                for h, ch in segments[j].items():
                    integral = product_integral(i, h, u, v, width)
                    total += mul(mul(ci, ch), integral)[0]
    return total/16


def angle_bound(u):
    """A disk centered at one with radius u has angle at most arcsin(u)."""
    require(0 <= u.lo and u.hi < Q, "disk may contain zero")
    return u/sqrt(1-u*u)  # Integrate the increasing derivative of arcsin.


def phase_radii(ell, x):
    """Bounds for perfect blockade and bonds 0.001 times (1,0.8,0.7,1.5)."""
    # Perfect blockade permits at most one nonzero bond at a time. Half the
    # spectral diameter times the overlap bounds the integrated deviation.
    diameter = real(15)/10000
    overlap = 4*ell*(1-x)
    s = diameter*overlap/2
    # Seven branches with a dark 00 pair are exactly unaffected.
    branch = angle_bound(s*s/2)
    diagonal = 9*branch/16
    # For each spectator string, the product of the two return amplitudes
    # has modulus at least 1-s^2. Only 101, 110 and 111 can add a nonzero
    # overlap of leakage components, bounded in modulus by s^2.
    leakage = angle_bound(s*s/(1-s*s))
    ramsey = diagonal + 3*leakage/16
    return branch, diagonal, ramsey


def gate_interval():
    require(9**79*Q < factorial(79), "Taylor remainder bound too large")
    left = 28401967906726093142704569728 * 10**7
    ell = Interval(left, left + 10**7)
    print("segment length", ell.show(28))
    for endpoint, sign in ((ell.lo, 1), (ell.hi, -1)):
        point = Interval(endpoint, endpoint)
        diff = terms(1, point)[2]-terms(2, point)[2]
        print("f1 - f2", diff.show(32))
        require((sign*diff).lo > 0, "inconclusive gate sign")
    return ell


def main():
    ell = gate_interval()
    segments = coefficients(ell)
    for numerator, sign in ((16078275018, 1), (16078275020, -1)):
        x = real(numerator)/10**11
        value = correlation(ell, segments, x)
        print("delay", x.show(11), "coefficient", value.show())
        require((sign*value).lo > 0, "inconclusive coefficient sign")
    mean_bond = real(1)/1000
    for numerator, sign in ((14, 1), (18, -1), (15, 1), (17, -1)):
        x = real(numerator)/100
        value = correlation(ell, segments, x)
        print("delay", x.show(2), "coefficient", value.show())
        branch, diagonal, ramsey = phase_radii(ell, x)
        if numerator in (14, 18):
            checks = [("return, coarse bound", branch), ("unconditional Ramsey", ramsey)]
        else:
            checks = [("return, dark-pair bound", diagonal)]
        for label, radius in checks:
            phase = mean_bond*value + Interval(-radius.hi, radius.hi)
            print("  ", label, phase.show())
            require((sign*phase).lo > 0, "inconclusive " + label + " sign")
    print("Opposite endpoint signs certified. No uniqueness claim.")


if __name__ == "__main__":
    main()
