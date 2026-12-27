"""Exact anchored counts with independent finite checks. No external packages."""

from math import factorial, log, sqrt, exp
from fractions import Fraction as F
from itertools import product


def scales(n, a=0):
    s = [1]
    for j in range(1, n + 1):
        s.append(
            (2 * j + a) * s[-1]
            - sum(
                (j - 2 - 2 * i) ** 2 * s[i] * s[j - 2 - i] for i in range((j - 1) // 2)
            )
        )
    return s


def gap_dp(m, L, a=0, omit_clip=False):
    # Use rank multiplicities 1+a at rank one and 1-a at rank m.
    # A0l = total weight for all N failures between two fixed anchors.
    # tail[N][j] = weight of words ending with j failures and a real survivor
    # before them, or j=N for a single completely failed gap.
    tail = [[1]]
    empty = [1]
    for n in range(1, L + 1):
        row = []
        for j in range(n):

            def hold(i):
                val = m - 2 - i - j - a
                if i + j >= m - 2 and not omit_clip:
                    return 0
                return val

            row.append(
                empty[j] * sum(v * hold(i) for i, v in enumerate(tail[n - 1 - j]))
            )
        e = m**n - sum(row)
        tail.append(row + [e])
        empty.append(e)
    return empty


def breakable(word):
    survivors = list(range(len(word)))
    while survivors:
        ext = [-1] + survivors + [len(word)]
        batch = {i for j, i in enumerate(survivors) if word[i] <= ext[j + 2] - ext[j]}
        if not batch:
            return False
        survivors = [i for i in survivors if i not in batch]
    return True


def brute(m, n, a):
    hit = 0
    for w in product(range(1, m + 1), repeat=n):
        if breakable(w):
            hit += (1 + a) ** w.count(1) * (1 - a) ** w.count(m)
    return hit


def test():
    cases = 0
    for m in range(4, 8):
        for a in [F(-1, 4), F(0), F(1, 4)]:
            S = gap_dp(m, 7, a)
            assert S[: m - 1] == scales(m - 2, a)
            n = 6 if m <= 5 else 5
            assert S[n] == brute(m, n, a)
            cases += 1
    print("anchored comparisons and exhaustive tests", cases)
    for a in [F(0), F(1, 4)]:
        actual = gap_dp(5, 6, a)[-1]
        bad = gap_dp(5, 6, a, True)[-1]
        assert actual != bad
        print("rejected missing cutoff", a, actual, bad)
    assert scales(6) == gap_dp(10, 6)
    print("first integers", scales(10))
    s = scales(900)
    for m in [16, 32, 64, 128, 256, 512, 900]:
        ratio = s[m] / s[m - 1] / m
        amp = exp(log(s[m]) - log(factorial(m)) - 2 * sqrt(m) - 0.75 * log(m))
        print(
            "length",
            m,
            "b",
            round((ratio - 1 - 1 / sqrt(m)) * m, 7),
            "amplitude",
            round(amp, 8),
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    test()
