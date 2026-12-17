"""Independent Bell-transform and collective-test constants."""

import numpy as np

from fractions import Fraction as F


def sign(i):
    return (-1) ** i.bit_count()


def check(k):
    d = 2**k
    q = d * d
    # Rows = vec(X^x Z^z) as Bell amplitudes indexed by (Alice,Bob).
    M = np.zeros((q, q), dtype=np.int64)
    for h in range(q):
        for i in range(d):
            M[h, i * d + (i ^ (h // d))] = sign(i & (h % d))
    assert np.array_equal(M @ M.T, d * np.eye(q, dtype=int))
    for w in range(q):
        P = np.array(
            [
                int(j == i ^ (w % d)) * sign(i & (w // d))
                for j in range(d)
                for i in range(d)
            ]
        ).reshape(d, d)
        # Transpose on Bob implemented by explicit axis reordering.
        T = np.zeros((q, q), dtype=np.int64)
        for h in range(q):
            j = np.flatnonzero(M[h])
            a = M[h, j]
            T[np.ix_(j, j)] += sign(w & h) * np.outer(a, a)
        T = T.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(q, q)
        assert np.array_equal(T, d * np.kron(P, P.T))
        assert np.all(np.abs(T).sum(axis=0) == d)
    print("Bell transform: d", d, "verified", q, "characters")


def run():
    for k in range(1, 5):
        check(k)
    gamma = F(79, 128)
    # m=32k: d^4 gamma^(9m/50) < d^(-1/100); m=40k: < d^(-1).
    assert 2**401 * gamma**576 < 1
    assert 2**250 * gamma**360 < 1
    assert 2**401 * gamma ** (31 * 18) > 1
    assert 1600 * 23 > 293 * 123
    print("rate: 32k and 40k block margins verified, 31k control rejected")


if __name__ == "__main__":
    run()
