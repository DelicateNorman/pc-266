"""Enumerate nonzeros after partial transpose, independently of the order-nine proof."""

import numpy as np
from itertools import product


def multiply(x, y):
    # carry-less product then polynomial long division
    z = 0
    for i in range(3):
        if (x >> i) & 1:
            z ^= y << i
    for i in (1, 0):
        if (z >> (i + 3)) & 1:
            z ^= 11 << i
    return z


def matrix(a, b):
    def action(i):
        s, t, u = i // 64, i // 8 % 8, i % 8
        return 64 * multiply(b, multiply(u, u)) + 8 * multiply(a, s) + multiply(a, t)

    return np.array(list(map(action, range(512))), dtype=np.int64)


def pt_check(delta, active):
    n = len(delta)
    ind = np.arange(n * n, dtype=np.int64)
    i, j = ind // n, ind % n
    d = delta[i ^ j]
    r = (i ^ d) * n + j
    c = i * n + (j ^ d)
    # K is real symmetric: replacing (i,j) by (i+d,j+d) reverses each edge.
    assert np.array_equal(delta[(i ^ d) ^ (j ^ d)], d)
    count = np.bincount(r, minlength=n * n)
    if not active:
        assert np.all(count == 1)
        return 1
    assert np.all((count == 0) | (count == 2))
    support = np.flatnonzero(count)
    assert len(support) * 2 == n * n
    adj = np.full((n * n, 2), -1, dtype=np.int64)
    adj[support] = np.sort(c[np.argsort(r, kind="stable")].reshape(-1, 2), axis=1)
    a, b = adj[support].T
    assert np.all(a < b) and np.array_equal(adj[a], adj[b])

    # K^2/2 on active rows is the 0-1 adjacency of disjoint two-element
    # equivalence classes, i.e. a PSD matrix with nonzero eigenvalue 2.
    f = adj[a]
    assert np.all((f[:, 0] == support) | (f[:, 1] == support))
    assert np.array_equal(adj[f[:, 0]], adj[f[:, 1]])
    # |K|^Gamma: interchange the two Bob indices in every edge of f.
    row = np.repeat(support, 2)
    col = f.ravel()
    r2 = row // n * n + col % n
    c2 = col // n * n + row % n
    return max(np.bincount(r2).max(), np.bincount(c2).max())


def run():
    for a, b in product(range(8), repeat=2):
        assert pt_check(matrix(a, b), bool(a and b)) == 1
    print(
        "sparse: 64 partial transposes,",
        64 * 512**2,
        "entries; all reverse abs-PTs are permutations",
    )
    # Control: two binary limbs, linear swap (01 <-> 10), non-semisimple.
    bad = pt_check(np.array([0, 2, 1, 3]), True)
    assert bad == 2
    print("defective two-limb control: reversed row sum", bad, "(not 1)")


if __name__ == "__main__":
    run()
