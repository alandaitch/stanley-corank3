"""Revisión de CONO.md, §3.5, Lema C. Búsqueda propia de bloques genéricos. No importa bloques.py.

Reglas, escritas desde MEZCLA.md §1 y el docstring de bloques.py:
  tipos 0, a, w, w+a, 2w como formas (A, B) = A w + B a.
  horizontal: d(j) - d(j+1) <= w para todo w >= a >= 0.
  vertical:   d(i) - d(i+1) <= a para todo w >= a >= 0.
  pureza: d > 0 pide derecha = d - w o abajo = d - a. Una w de la fila de abajo es pura (R3').
  fila de abajo en {0, w, 2w}. Última columna en {0, a, w}; su pureza no mira a la derecha.
  n genérico: ninguna altura es cero.

Uso: python3 bloques_rev.py MMAX [KMAX_SOLO_MAXIMOS]
Escribe contenidos_rev.json con los conteos (#2w, #(w+a), #a, #w) para 2 <= m <= MMAX, k <= 4.
"""
import os
import sys, json, itertools, time

F = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]   # 0, a, w, w+a, 2w
Z, A_, W_, WA, WW = range(5)


def nopos(A, B):
    return A <= 0 and A + B <= 0


def hor(s, t):
    return nopos(F[s][0] - F[t][0] - 1, F[s][1] - F[t][1])


def ver(s, t):
    return nopos(F[s][0] - F[t][0], F[s][1] - F[t][1] - 1)


def menos(t, A, B):
    x = (F[t][0] - A, F[t][1] - B)
    return F.index(x) if x in F else None


def pura(t, der, abajo, es_abajo):
    """der y abajo: tipo vecino o None si no hay (o no se mira)."""
    if t == Z:
        return True
    if der is not None and menos(t, 1, 0) == der:
        return True
    if abajo is not None and menos(t, 0, 1) == abajo:
        return True
    return es_abajo and t == W_


def valido(g, k, m):
    """Control celda por celda de un bloque g[i][j] (fila 0 arriba)."""
    for i in range(m):
        for j in range(k):
            t = g[i][j]
            if i == m - 1 and t not in (Z, W_, WW):
                return False
            if j == k - 1 and t not in (Z, A_, W_):
                return False
            if j + 1 < k and not hor(t, g[i][j + 1]):
                return False
            if i + 1 < m and not ver(t, g[i + 1][j]):
                return False
            der = g[i][j + 1] if j + 1 < k else None
            ab = g[i + 1][j] if i + 1 < m else None
            if not pura(t, der, ab, i == m - 1):
                return False
    return True


def cuenta(r):
    return (r.count(WW), r.count(WA), r.count(A_), r.count(W_))


def filas(k, abajo):
    out = []
    for r in itertools.product(range(5), repeat=k):
        if r[-1] not in (Z, A_, W_):
            continue
        if abajo and any(t not in (Z, W_, WW) for t in r):
            continue
        if all(hor(r[j], r[j + 1]) for j in range(k - 1)):
            out.append(r)
    return out


def fila_pura(r, s, es_abajo):
    k = len(r)
    return all(pura(r[j], r[j + 1] if j + 1 < k else None, None if s is None else s[j], es_abajo) for j in range(k))


def compat(k):
    """Pares (fila r arriba, fila s abajo) admitidos, para s no última y s última."""
    med, bot = filas(k, False), filas(k, True)
    ok = lambda r, s: all(ver(r[j], s[j]) for j in range(k)) and fila_pura(r, s, False)
    cm = {r: [s for s in med if ok(r, s)] for r in med}
    cb = {r: [s for s in bot if ok(r, s) and fila_pura(s, None, True)] for r in med}
    return med, bot, cm, cb


def conteos(k, m, C=None):
    """Conjunto de conteos de todos los bloques válidos de ancho k y alto m (m >= 2). DP por filas."""
    med, bot, cm, cb = C or compat(k)
    est = {r: {cuenta(r)} for r in med}
    for i in range(1, m - 1):
        nuevo = {}
        for r, cs in est.items():
            for s in cm[r]:
                c = cuenta(s)
                d = nuevo.setdefault(s, set())
                d.update(tuple(x + y for x, y in zip(e, c)) for e in cs)
        est = nuevo
    fin = set()
    for r, cs in est.items():
        for s in cb[r]:
            c = cuenta(s)
            fin.update(tuple(x + y for x, y in zip(e, c)) for e in cs)
    return fin


def maximos_dp(k, m, C):
    """Solo máximos de L1 y L2, con DP de máximo (para k grande)."""
    med, bot, cm, cb = C
    l1 = lambda r: r.count(WW) + 2 * r.count(W_) + 2 * r.count(A_)
    l2 = lambda r: r.count(WW) + 2 * r.count(W_) + 2 * r.count(WA)
    est = {r: (l1(r), l2(r)) for r in med}
    for i in range(1, m - 1):
        nuevo = {}
        for r, (x, y) in est.items():
            for s in cm[r]:
                p = nuevo.get(s, (-1, -1))
                nuevo[s] = (max(p[0], x + l1(s)), max(p[1], y + l2(s)))
        est = nuevo
    b1 = b2 = -1
    for r, (x, y) in est.items():
        for s in cb[r]:
            b1, b2 = max(b1, x + l1(s)), max(b2, y + l2(s))
    return b1, b2


def bruto(k, m):
    out = set()
    for cel in itertools.product(range(5), repeat=k * m):
        g = [cel[i * k:(i + 1) * k] for i in range(m)]
        if valido(g, k, m):
            out.add(tuple(sum(x) for x in zip(*[cuenta(r) for r in g])))
    return out


if __name__ == '__main__':
    t0 = time.time()
    MMAX = int(sys.argv[1])
    KX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    R = (None, 0, 2, 3, 4)
    # control de la DP con fuerza bruta (todas las 5^(km) cuadrículas)
    for (k, m) in [(1, 2), (1, 5), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (2, 5), (5, 2)]:
        a, b = bruto(k, m), conteos(k, m)
        print(f'bruto k={k} m={m}: {len(a)} conteos; DP igual: {a == b}', flush=True)
        assert a == b
    sal, malos = {}, 0
    comp = {k: compat(k) for k in range(1, 5)}
    for m in range(2, MMAX + 1):
        lin = []
        for k in range(1, 5):
            cs = conteos(k, m, comp[k])
            sal[f'{m},{k}'] = sorted(cs)
            L1 = max(D + 2 * w + 2 * a for (D, Wc, a, w) in cs)
            L2 = max(D + 2 * w + 2 * Wc for (D, Wc, a, w) in cs)
            c1 = {1: m + 1, 2: 2 * m + 2}.get(k)
            c2 = (m - 2) * R[k] + 4 * k - 2
            ex1 = {1: m + m % 2, 2: 2 * m + 2}.get(k)
            ex2 = {1: 2, 2: 2 * m + 2, 3: 3 * m + 2 if m >= 4 else None, 4: 4 * m + 6}[k]
            ok = (c1 is None or L1 <= c1) and L2 <= c2 and (ex1 is None or L1 == ex1) and (ex2 is None or L2 == ex2)
            malos += not ok
            lin.append(f'k={k}: {len(cs)} conteos, L1={L1} (cota {c1}) L2={L2} (cota {c2}) {"ok" if ok else "MAL"}')
        print(f'm={m}: ' + ' | '.join(lin) + f' ({time.time() - t0:.0f} s)', flush=True)
    json.dump(sal, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contenidos_rev.json'), 'w'))
    print('filas con cota o valor exacto en desacuerdo:', malos, flush=True)
    # anchos mayores: solo máximos. Cota general propuesta: L2_k <= km + 2k - 2.
    for k in range(5, KX + 1):
        C = compat(k)
        for m in range(2, 9):
            L1, L2 = maximos_dp(k, m, C)
            print(f'ancho k={k} m={m}: L1={L1} L2={L2}; km+2k-2={k * m + 2 * k - 2}; '
                  f'L2 <= km+2k-2: {L2 <= k * m + 2 * k - 2} ({time.time() - t0:.0f} s)', flush=True)
