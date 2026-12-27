"""Longer anchored intervals. Prefix sums, exact integer weights."""

from math import sqrt
from gaps import scales


def count(m, L, d, k):
    # Weight d+k at rank 1, d-k at rank m, d elsewhere.
    # For each length store all possible continuation weights for a
    # survivor to its right, indexed by the next gap.
    g = m - 3
    cap = m * d
    empty = []
    cont = []
    for n in range(L + 1):
        row = [empty[j] * cont[n - 1 - j][j] for j in range(min(n, g + 1))]
        rem = cap**n - sum(row)
        assert 0 < rem <= cap**n
        if n <= g:
            row.append(rem)
        empty.append(rem)
        a = b = 0
        rc = [0] * (g + 1)
        for i in range(g + 1):
            if i < len(row):
                a += row[i]
                b += i * row[i]
            rc[g - i] = ((1 + i) * d - k) * a - d * b
        cont.append(rc)
    return empty


def check(m):
    L = 4 * m
    g = m - 3
    unit = scales(g)[-1]
    for k in (-1, 0, 1):
        d = 4
        a = count(m, L, d, k)
        rate = (a[L] * m**g) / ((m * d) ** L * unit * (L - g)) * sqrt(m)
        ratio = rate / m ** (k / d)
        print(
            "m, shift, scaled hazard, divided by m^shift",
            m,
            k / d,
            round(rate, 7),
            round(ratio, 7),
        )
        if k == 0:
            assert a[g] == unit * d**g
            print(
                "fraction at doubled length",
                round(
                    (a[L] / (a[L // 2] * (m * d) ** (L // 2))) * (L // 2 - g) / (L - g),
                    6,
                ),
            )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for y in (12, 24, 48, 96, 192):
        check(y)
