"""Exact finite version of the two-forced-site criterion. Exponential storage."""

import numpy as np
from math import log, sqrt, ceil
from itertools import combinations


def table(m, n):
    # Any nonempty internally stable survivor set prevents full failure.
    f = np.ones((m,) * n, dtype=np.bool_)
    for mask in range(1, 2**n):
        keep = [-1] + [j for j in range(n) if mask >> j & 1] + [n]
        key = [slice(None)] * n
        for i, j in enumerate(keep[1:-1]):
            key[j] = slice(keep[i + 2] - keep[i], None)
        f[tuple(key)] = False
    return f


def count(f):
    n = f.ndim
    den = alt = sat = 0
    for i, j in combinations(range(n), 2):
        v = np.moveaxis(f, (i, j), (0, 1))
        ok = v[0, 0]
        cap = v[-1, 0] | v[0, -1]
        whole = v[:, 0].sum(axis=0) * v[0, :].sum(axis=0)
        area = v.sum(axis=(0, 1))
        assert (area <= whole).all()
        den += ok.sum()
        sat += cap.sum()
        alt += ((~cap) & (area < whole)).sum()
    return int(den), int(alt), int(sat)


def check(m, n):
    f = table(m, n)
    den, alt, sat = count(f)
    assert 0 <= alt <= den - sat
    print(
        "ranks, length, failing words, eligible unordered backgrounds, strict, saturated",
        m,
        n,
        f.sum(),
        den,
        alt,
        sat,
    )
    if n <= 7:
        # Independent sequential deletion and all mixed corner differences.
        from overlap import events

        truth = events(m, n)
        assert np.array_equal(f, truth)
        check3 = 0
        for i, j in combinations(range(n), 2):
            d = np.diff(np.diff(truth, axis=i), axis=j)
            check3 += np.count_nonzero(np.abs(d).sum(axis=(i, j)) == 3)
        assert alt == check3
        print("terminal test and three-corner count matched")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for m in (4, 5, 6):
        check(m, ceil(m * sqrt(log(m))))
    for m in (7, 8, 9):
        check(m, 6)
