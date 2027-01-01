"""Revisión independiente del coloreo. Requiere Python 3.10 o posterior."""

from collections import defaultdict
from itertools import combinations_with_replacement
from math import comb, gcd


def divisors(m):
    return [a for a in range(1, m + 1) if m % a == 0]


def counts(c, max_degree):
    # Contar primero con todos los residuos. Quitar la última variable.
    k = c + 1
    divs = divisors(k)
    mobius = {1: 1}
    for d in divs[1:]:
        mobius[d] = -sum(mobius[b] for b in divisors(d) if b < d)
    coeff = {m: [sum(b * mobius[m // b] for b in divisors(gcd(m, s)))
                 for s in range(k)] for m in divs}
    previous = [0] * k
    rows = []
    for d in range(max_degree + 1):
        vector = [0] * k
        for m in divs:
            if d % m == 0:
                scale = comb(k // m + d // m - 1, d // m)
                vector = [a + scale * b for a, b in zip(vector, coeff[m])]
        assert all(not a % k for a in vector)
        vector = [a // k for a in vector]
        row = [v - previous[(s + 1) % k] for s, v in enumerate(vector)]
        assert min(row) >= 0 and sum(row) == comb(c + d - 1, d)
        rows.append(row)
        previous = vector
    return rows


def worst(c, r):
    n = c + r
    limit = comb(n, c - 1)
    q = comb(c + 1, 2)
    cap = 0 if r == 1 else 1 if r <= 3 else comb(n, r - 3) // comb(r - 1, 2)
    p = min(limit // q, cap, comb(n, r - 1))
    lam = min((limit - p * q) // c, (comb(n, r - 1) - p) // r)
    return p, lam


def test_colors():
    tested = ok_all = 0
    misses = []
    for c in range(3, 129):
        rows = counts(c, 256)
        for r in range(1, len(rows)):
            p, lam = worst(c, r)
            top = rows[r]
            low = rows[r - 1]
            total = sum(top)
            lost = lam + (c - 1) * p
            assert p <= (sum(low) + c) // (c + 1)
            if r >= 2:
                assert 2 * lost <= total
                assert max(top) * (c + 1) <= 2 * total
                assert max(x + top[s - 1] for s, x in enumerate(top)) <= (total + 1) // 2
            n2 = total - lost
            good = {i for i, q in enumerate(low)
                    if q >= p and top[i] + top[i - 1] <= n2}
            assert good, (c, r, p, lam)
            ok_all += len(good) == len(low)
            if any(j not in good and x == max(low) for j, x in enumerate(low)):
                misses.append((c, r))
            tested += 1
    print("Rectángulo 3 <= c <= 128, 1 <= r <= 256.")
    print("Pares con algún residuo válido", tested)
    print("Pares con todos los residuos válidos", ok_all)
    assert not misses
    print("Pares con algún máximo inválido", len(misses))
    print("Cotas intermedias correctas.")


def direct(c, r, p, lam):
    # Construir el ideal de orden desde los generadores de grado r.
    def multiples(m):
        return {tuple(sorted(m + (i,))) for i in range(c)}

    def parents(m):
        return {m[:i] + m[i + 1:] for i in range(len(m))}

    rows = counts(c, r)
    levels = [set(combinations_with_replacement(range(c), d))
              for d in range(r + 1)]
    buckets = []
    for row, level in zip(rows, levels):
        colors = defaultdict(set)
        for m in level:
            colors[sum(m) % (c + 1)].add(m)
        assert row == [len(colors[s]) for s in range(c + 1)]
        buckets.append(colors)
    checked = 0
    for t in range(c + 1):
        pool = sorted(buckets[-2][t])
        if len(pool) < p:
            continue
        removed = set(pool[:p])
        shadow = set().union(*(multiples(m) for m in removed))
        assert len(shadow) == c * p
        allowed = levels[-1] - shadow - buckets[-1][t] - buckets[-1][(t - 1) % (c + 1)]
        if len(allowed) < lam:
            continue
        left = levels[-1] - shadow - set(sorted(allowed)[-lam:] if lam else [])
        assert len(left) == len(levels[-1]) - lam - c * p
        for d in reversed(range(r)):
            left = set().union(*(parents(m) for m in left))
            assert left == levels[d] - (removed if d == r - 1 else set())
        checked += 1
    assert checked
    return checked


def test_ideals():
    pairs = ideals = 0
    for c in range(3, 8):
        for r in range(1, 7):
            p, lam = worst(c, r)
            for x, y in sorted({(p, lam), (p, 0), (0, 0),
                                (0, min(comb(c + r, c - 1) // c,
                                        comb(c + r, r - 1) // r))}):
                ideals += direct(c, r, x, y)
                pairs += 1
    print("Ideales con 3 <= c <= 7, 1 <= r <= 6.")
    print("Cuádruplas distintas", pairs)
    print("Comprobaciones de ideales de orden", ideals)


def test_h():
    # Familias etiquetadas de hiperplanos grandes. Cálculo directo del h-vector.
    checked = 0
    for n in range(4, 8):
        full = (1 << n) - 1
        for c in range(3, n):
            r = n - c
            choices = [a for a in range(full) if a.bit_count() in (c, c + 1)]
            bases = [b for b in range(full) if b.bit_count() == r]

            def families(seq, valid, p, lam):
                f = [0] * (r + 1)
                for mask in range(full + 1):
                    if not any(mask & b == mask for b in valid):
                        continue
                    f[mask.bit_count()] += 1
                assert valid
                h = [sum((-1) ** (j - i) * comb(r - i, j - i) * f[i]
                         for i in range(j + 1)) for j in range(r + 1)]
                expected = [comb(c + j - 1, j) for j in range(r + 1)]
                expected[-2] -= p
                expected[-1] -= c * p + lam
                assert h == expected
                count = 1
                for i, a in enumerate(seq):
                    rest = [b for b in seq[i + 1:] if (a & b).bit_count() <= c - 2]
                    next_bases = [b for b in valid if (full ^ b) & a != (full ^ b)]
                    count += families(rest, next_bases, p + (a.bit_count() > c),
                                      lam + (a.bit_count() == c))
                return count

            checked += families(choices, bases, 0, 0)
    print("Familias etiquetadas con 4 <= n <= 7, 3 <= c < n", checked)


if __name__ == "__main__":
    test_colors()
    test_ideals()
    test_h()
