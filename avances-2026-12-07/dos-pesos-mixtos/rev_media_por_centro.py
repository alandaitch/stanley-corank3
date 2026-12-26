"""Revisión de Media por centro sobre palabras abstractas con masas enteras.

Ningún humano revisó este texto. Cada bloque es (masa, cantidad de centros).
Las comparaciones con promedios se multiplican por los denominadores.
"""
from collections import Counter
from random import Random

rng = Random(48921)
counts = Counter()
K = 12
M = 10


def check_step(old, new, W):
    """Buscar directamente el primer corte que alcanza cada corte antiguo."""
    assert sum(a for a, _ in old) + W == sum(a for a, _ in new)
    s = t = j = 0
    for x, _ in old:
        t += x
        while s < t:
            s += new[j][0]
            j += 1
        assert t <= s <= t + W
        counts['cortes positivos'] += 1
    counts['ventanas'] += 1


def test(D, spread, mode):
    d = 4*spread + 12*K
    p = 2*spread + 3*K
    B = 7*d
    m0 = max(0, (D-p)//d)
    assert m0 < M
    weights = sorted([B, B+spread] + [B+rng.randint(0, spread) for _ in range(M-2)])

    def draw(limit):
        choices = [0, 1, limit, limit, rng.randint(0, limit)]
        return min(choices[mode] if mode < 3 else rng.choice(choices), limit)

    def split(z):
        while z:
            t = min(z, K if mode == 0 else K-1 if mode == 1 else rng.randint(1, K))
            yield t, 0
            z -= t

    def row(m, incoming, reserve, tail, blocks):
        if m == 1:
            if m0 == 0:
                return reserve + tail + [incoming]
            return [incoming] + tail + reserve
        if m <= m0:
            # La lectura actual es desde el lado bajo. La del paso siguiente
            # se invertirá, por lo que el bloque reservado queda en el otro lado.
            rng.shuffle(blocks)
            low = [incoming] + blocks[:(m-1)//2]
            high = blocks[(m-1)//2:]
            mean_numer = sum(weights[:m])+m*d

            def fill(lst, sector, offset):
                z = sum(a for a, _ in lst)
                for j, (a, _) in enumerate(sector):
                    target = offset*m + j*mean_numer
                    while tail and (z+tail[-1][0])*m <= target:
                        z += tail[-1][0]
                        lst.append(tail.pop())
                    assert target-K*m <= z*m <= target
                    lst.append((a, 1))
                    z += a
                return lst
            left = fill([], low, 0)
            right = fill(reserve[:], high, 2*d)
            return left + tail + right[::-1]

        # En filas tardías multiplicamos todos los desvíos por un denominador
        # común, sin operaciones de punto flotante.
        r = marks[m]
        yn = D + sum(weights[:m]) - r
        zn = D + sum(weights[:m-1]) - marks[m-1] - r
        fixed = zn*m > yn*(m-1)
        counts['reserva final' if fixed else 'sin reserva final'] += 1
        if fixed:
            num, den = zn, m-1
        else:
            num, den = yn, m
            blocks.append(incoming)
        blocks += tail
        rng.shuffle(blocks)
        neg, pos, zero = [], [], []
        for a, k in blocks:
            v = den*a - num*k
            (neg if v < 0 else pos if v > 0 else zero).append((a, k))
        z = 0
        res = reserve[:]
        while neg or pos or zero:
            if zero and (not (neg or pos) or rng.randrange(4) == 0):
                source = zero
            elif (z < num-B*den and pos) or not neg:
                source = pos
            else:
                source = neg
            a, k = source.pop()
            z += den*a - num*k
            assert 0 <= z <= num-B*den + (spread+K)*den
            res.append((a, k))
        assert z == 0
        return res + ([incoming] if fixed else [])

    marks = [draw(K)]
    for j in range(M):
        marks.append(draw(min(K, D-marks[-1])) if j+1 < M else 0)
    old = ([(marks[0], 0)] if marks[0] else []) + list(split(D-marks[0]))
    # old y new se leen desde el lado bajo en la etapa inicial. Al salir
    # de m0, la lectura nueva coincide con el lado bajo de m0.
    if m0 == 0:
        old.reverse()
    for m, W in enumerate(weights, 1):
        r, prev = marks[m], marks[m-1]
        z = D-r-prev
        reserve = [(r, 0)] if r else []
        blocks = []
        for u in weights[:m-1]:
            value = draw(min(K, z))
            blocks.append((u+value, 1))
            z -= value
        tail = list(split(z))
        requested = sorted(blocks+tail+reserve+[(W+prev, 1)])
        new = row(m, (W+prev, 1), reserve, tail, blocks)
        assert sorted(new) == requested
        check_step(old, new, W)

        if m >= m0:
            if m == m0:
                counts['enlaces'] += 1
            total = sum(weights[:m])+D
            t = k = 0
            for a, j in new[::-1] if m == m0 else new:
                if j and m > m0 and m > 1:
                    e = t*(m-1) - k*(total-W-prev)
                    assert 0 <= e <= (3*d-K)*(m-1)
                    counts['inicios (4)'] += 1
                t += a
                k += j
                e = (t-r)*m - k*(total-r)
                assert 0 <= e <= 4*d*m
                counts['cortes (3)'] += 1
        old = new if m == m0 else new[::-1]
    counts['sucesiones'] += 1


for spread in [0, 1, 6, 24]:
    d, p = 4*spread + 12*K, 2*spread + 3*K
    for D in [K, K+1, 2*K] + [j*d+p+e for j in range(1, 8) for e in (-1, 0, 1)]:
        for mode in range(6):
            test(D, spread, mode)
for name, number in sorted(counts.items()):
    print(name, number)
