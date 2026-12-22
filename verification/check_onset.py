"""Exact polynomial identity check of finite blockade onset through degree 8.

Uses only integer arithmetic. Work with powers of twice the Hamiltonian.
The symmetric one-excitation vector is unnormalized, with norm sqrt(2).
"""

from itertools import product
from math import comb, factorial


def powers(matrix):
    rows = [(1,) + (0,)*(len(matrix)-1)]
    for _ in range(8):
        rows.append(tuple(sum(x*y for x, y in zip(row, rows[-1])) for row in matrix))
    return rows


def scaled_moment(rows, weights, k):
    # k! 2^k times coefficient k of <N>. The conjugate coefficient carries i^j.
    return sum((-1)**(j + k//2)*comb(k, j) *
               sum(w*x*y for w, x, y in zip(weights, rows[j], rows[k-j]))
               for j in range(k+1))


def contrast(omega, shift, blockade, orders):
    o, d, b = omega, shift, blockade
    one = powers(((0, o), (o, 2*d)))
    two = powers(((0, 2*o, 0), (o, 2*d, o), (0, 2*o, 4*d+2*b)))
    return [scaled_moment(two, (0, 2, 2), k) - 2*scaled_moment(one, (0, 1), k)
            for k in orders]


def main():
    # Nine independent samples per variable determine a polynomial of
    # degree at most eight in each variable. No approximate comparisons.
    grid = range(-4, 5)
    for o, d, b in product(grid, repeat=3):
        low = contrast(o, d, b, (0, 2, 4, 6))
        rhs = -b*o**4*(4*b+9*d)
        if low[:3] != [0, 0, 0] or low[3]*1440 != rhs*factorial(6)*2**6:
            raise ArithmeticError((o, d, b, low))
    for o, j in product(grid, repeat=2):
        b, d = 9*j, -4*j
        c8, = contrast(o, d, b, (8,))
        rhs = b*b*o**4*(4*b*b+81*o*o)
        if c8*4354560 != rhs*factorial(8)*2**8:
            raise ArithmeticError((o, d, b, c8))
    print("Finite blockade polynomial identities passed on 729 + 81 interpolation nodes.")


if __name__ == "__main__":
    main()
