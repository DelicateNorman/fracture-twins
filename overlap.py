"""Checks for the adjacent-rank noise operator and two possible triggers."""

import numpy as np
from itertools import product
from math import log, prod


def events(m, n):
    # Evaluate full failure using a sequence of individual deletions.
    # Walls are permanent at indices -1 and n.
    def run(x):
        live = [-1] + list(range(n)) + [n]
        while len(live) > 2:
            for j in range(len(live) - 2, 0, -1):
                if x[live[j]] <= live[j + 1] - live[j - 1]:
                    live.pop(j)
                    break
            else:
                return 0
        return 1

    return np.fromiter(
        (run(w) for w in product(range(1, m + 1), repeat=n)), dtype=np.int64
    ).reshape((m,) * n)


def apply(A, F, dim):
    return np.moveaxis(np.tensordot(A, F, axes=([1], [dim])), 0, dim)


def check(m, n):
    f = events(m, n)
    D = np.diff(np.eye(m, dtype=np.int64), axis=0)
    L = D.T @ D
    sample = f.sum()
    lap = sum(apply(L, f, j) for j in range(n))
    m1 = sum((np.diff(f, axis=j) ** 2).sum() for j in range(n))
    shift1 = sum(
        (np.take(f, 0, axis=j) - np.take(f, m - 1, axis=j)).sum() for j in range(n)
    )
    assert m1 == shift1 == (f * lap).sum()
    score = 0
    pos = neg = 0
    for i in range(n):
        for j in range(i):
            mixed = np.diff(np.diff(f, axis=i), axis=j)
            H = np.moveaxis(mixed, (i, j), (0, 1))
            assert (abs(H).sum(axis=(0, 1)) <= 3).all()
            pos += (H == 1).sum()
            neg += (H == -1).sum()
            score += 2 * (H**2).sum()
    repeat = sum((apply(L, f, j) ** 2).sum() for j in range(n))
    assert score + repeat == (lap**2).sum()
    assert score == 2 * (pos + neg)
    # Common denominator 8 per site; product's total weight fits int64 here.
    Q = 8 * np.eye(m, dtype=np.int64) - L
    g = f
    for i in range(n):
        g = apply(Q, g, i)
    mass = (f * g).sum()
    strong = [7] + [8] * (m - 2) + [9]
    low = sum(prod(strong[j] for j in idx) for idx in zip(*np.nonzero(f)))
    assert low <= mass <= sample * 8**n
    if m == 4 and n == 4:
        total = 0
        good = list(zip(*np.nonzero(f)))
        for x in good:
            for y in good:
                total += prod(int(Q[a, b]) for a, b in zip(x, y))
        assert total == mass
        print("explicit pair weight", mass, "strong-only weight", low)
    # Independent diagonalization of the entire product calculation.
    vals, U = np.linalg.eigh(L)
    v = f.astype(float)
    energy = np.zeros_like(v)
    for j in range(n):
        v = apply(U.T, v, j)
        energy += vals.reshape([m if j == i else 1 for i in range(n)])
    assert abs((v * v * energy).sum() - m1) < 1e-7
    assert abs((v * v * energy**2).sum() - score - repeat) < 1e-7
    print(
        "m length hits",
        m,
        n,
        sample,
        "mixed signs",
        pos,
        neg,
        "mean, second",
        round(m1 / (sample * log(m)), 5),
        round((score + repeat) / (sample * log(m) ** 2), 5),
        "joint and strong fractions",
        round(mass / (sample * 8**n), 6),
        round(low / (sample * 8**n), 6),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for dim in [(4, 4), (4, 7), (5, 6), (6, 6), (7, 6), (8, 6), (9, 7)]:
        check(*dim)
