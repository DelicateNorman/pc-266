"""Exact greedy conditional expectation (exponential in k; small demonstrations)."""

from fractions import Fraction as F
from itertools import product
import hashlib


def val(h, x):
    return sum(((mask & x).bit_count() % 2) << j for j, mask in enumerate(h))


def prob(h, x):
    if any((mask & x).bit_count() % 2 for mask in h):
        return F(1)
    return 1 - F(1, 2 ** (3 - len(h)))


def design(k, m):
    q = 4**k
    pairs = list(product(range(1, q), repeat=2))
    score = {(x, y): F(1) for x, y in pairs}
    out = []
    for _ in range(m):
        left = []
        right = []

        def potential():
            return sum(
                score[x, y] * (1 - prob(left, x) * prob(right, y) / 2) for x, y in pairs
            )

        prev = potential()
        for side in (left, right):
            for _ in range(3):
                side.append(None)
                options = []
                for i in range(q):
                    side[-1] = i
                    options.append(potential())
                assert sum(options) == q * prev
                prev = min(options)
                side[-1] = options.index(prev)
        for x, y in pairs:
            if val(left, x) and val(right, y):
                score[x, y] /= 2
        assert prev == sum(score.values())
        out.append((left, right))
    # Compute from complete maps only, without using running potentials.
    total = sum(
        F(1, 2 ** sum(bool(val(a, x) and val(b, y)) for a, b in out)) for x, y in pairs
    )
    assert total <= (q - 1) ** 2 * F(79, 128) ** m
    return out, total


if __name__ == "__main__":
    for k, m in [(1, 32), (2, 5)]:
        maps, total = design(k, m)
        print(
            "design",
            k,
            m,
            "weight",
            total,
            "digest",
            hashlib.sha256(str(maps).encode()).hexdigest(),
        )
