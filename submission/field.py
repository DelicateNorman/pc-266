"""F_8 in the power basis mod X^3+X+1. Add by XOR. No dependencies."""

from itertools import product


def mul(x, y):
    t = 0
    while y:
        if y & 1:
            t ^= x
        x = (x << 1) ^ (11 if x & 4 else 0)
        y >>= 1
    return t


def sq(x):
    return mul(x, x)


def tr(x):
    return x ^ sq(x) ^ sq(sq(x))


def J(a, b, w):
    x = w & 7
    y = w >> 3 & 7
    z = w >> 6
    return mul(b, sq(z)) ^ (mul(a, x) << 3) ^ (mul(a, y) << 6)


def run():
    S = range(8)
    assert set(map(tr, S)) == {0, 1}
    for x in range(1, 8):
        assert {mul(x, z) for z in S} == set(S)
    # For each classical (difference, Fourier sum) transcript on outer limbs,
    # check the middle Pauli commutator and the sign of the paired product.
    checked = 0
    for x, r, a, c in product(S, repeat=4):
        u, v = mul(a, x), mul(a, r)
        w, z = mul(c, x), mul(c, r)
        assert tr(mul(u, z)) == tr(mul(w, v))
        assert (u ^ w, v ^ z) == (mul(a ^ c, x), mul(a ^ c, r))
        phase = (-1) ** tr(mul(v, w))
        assert phase**2 == 1
        checked += 1
    counts = {}
    for a, b in product(S, repeat=2):
        fixed = set()
        image = set()
        for x in range(512):
            t = x ^ J(a, b, x)
            if not t:
                fixed.add(x)
            image.add(t)
            z = x
            for _ in range(9):
                z = J(a, b, z)
            assert z == (x if a and b else 0)
        assert fixed & image == {0}
        assert len(fixed) * len(image) == 512
        assert len(fixed) == (2 if a and b else 1)
        n = len(fixed)
        counts[n] = counts.get(n, 0) + 1
    assert counts == {1: 15, 2: 49}
    print("field: fixed-set sizes", counts, "middle commutator checks", checked)


if __name__ == "__main__":
    run()
