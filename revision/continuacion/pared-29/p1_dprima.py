"""Implementación propia del algoritmo D' (sección 2 de INF) y de los pisos (sección 4).
Forma numérica: datos K, k, lista de m_L >= 2 (rectas secundarias de 3 o más puntos), b por la identidad de áreas.
"""
from math import comb
import random


def Rvals(ms, J):
    return [None] + [sum(max(m - i, 0) for m in ms) for i in range(1, J + 1)]


def betas(ms, J, b):
    return [b] + [sum(1 for m in ms if m >= i + 1) for i in range(1, J + 1)]


def lemma1_props(K, k, ms):
    """Devuelve (ok, J, b, detalle). ms: m_L de las secundarias con m_L>=2."""
    if not ms:
        return True, 0, None, 'J=0'
    J = max(ms) - 1
    R = Rvals(ms, J)
    A = K * k + comb(k, 2)
    b = A - 2 * R[1] - sum(R[2:])
    det = []
    if not (J <= K - 2 and J <= k - 1):
        det.append('J')
    beta = betas(ms, J, b)
    for i in range(1, J + 1):
        B = beta[i]
        if R[i] - k > comb(B, 2) - i * B:
            det.append('(1) i=%d' % i)
            break
    if b < k // 2 + comb(J, 2) + J:
        det.append('(2)')
    return (not det), J, b, ','.join(det)


def dprima(K, k, ms):
    """Corre D'. Devuelve (chains, None) o (None, motivo)."""
    if not ms:
        return [], None
    J = max(ms) - 1
    R = Rvals(ms, J)
    free = [(k, ('K', j)) for j in range(K)] + [(l, ('r', l)) for l in range(1, k)]
    nu = R[:]
    p = J
    chains = []
    rounds = 0
    while True:
        rounds += 1
        if rounds > 10000:
            return None, 'no termina'
        if all(nu[i] == 0 for i in range(1, p + 1)):
            break
        F = sorted(free, key=lambda r: (-r[0], r[1]))
        if len(F) < p + 1:
            return None, 'falta f_p'
        fp = F[p][0]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        chain = {}
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                chain[i] = u[i]
            for r in F[:q + 1]:
                free.remove(r)
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                v = nu[i]
                chain[i] = v
                nu[i] = 0
                need = 2 if i == 1 else 1
                for _ in range(need):
                    cand = sorted([r for r in free if r[0] >= v], key=lambda r: (r[0], r[1]))
                    if not cand:
                        return None, 'salida sin fila (nivel %d, v=%d)' % (i, v)
                    free.remove(cand[0])
        if chain:
            chains.append(chain)
        p = q
        if p == 0:
            break
    if any(nu[i] != 0 for i in range(1, J + 1)):
        return None, 'necesidad residual'
    return chains, None


def check_chains(K, k, ms, chains):
    J = max(ms) - 1
    R = Rvals(ms, J)
    for i in range(1, J + 1):
        if sum(c.get(i, 0) for c in chains) != R[i]:
            return 'suma nivel %d' % i
    for c in chains:
        lv = sorted(c)
        if lv != list(range(1, len(lv) + 1)):
            return 'cadena no empieza en 1 o tiene huecos %s' % c
        for i in lv[:-1]:
            if not (c[i] > c[i + 1] or c[i] == c[i + 1] == k):
                return 'no decrece %s' % c
    n = K + k
    for s in range(1, k + 1):
        need = sum((1 + sum(1 for v in c.values() if v >= s)) for c in chains if c.get(1, 0) >= s)
        if need > n - s:
            return 'piso %d desborda' % s
    return None


def floors(K, k, chains, order='bricks_first', rng=None):
    """Pisos s=1..k de la sección 4 de INF. Composición = lista de (tamaño, id_cadena o None)."""
    n = K + k
    def size(c, s):
        return 1 + sum(1 for v in c.values() if v >= s)
    act = [(size(c, 1), ci) for ci, c in enumerate(chains) if c.get(1, 0) >= 1]
    tot = sum(w for w, _ in act)
    units = n - 1 - tot
    assert units >= 0
    comp = act + [(1, None)] * units
    if order == 'units_first':
        comp = [(1, None)] * units + act
    elif order == 'random':
        comp = comp[:]
        rng.shuffle(comp)
    res = [comp]
    for s in range(1, k):
        new = []
        aff = [idx for idx, (w, ci) in enumerate(comp) if ci is not None and size(chains[ci], s + 1) < w]
        for idx, (w, ci) in enumerate(comp):
            if ci is not None:
                nw = size(chains[ci], s + 1)
                assert w - nw in (0, 1), 'pierde más de uno'
            if idx in aff:
                last = (idx == aff[-1])
                part = (w - 1, ci if w - 1 >= 2 else None)
                new.append(part if part[0] >= 2 else (1, None))
                if not last:
                    new.append((1, None))
            else:
                if ci is not None and w < 2:
                    new.append((1, None))
                else:
                    new.append((w, ci))
        if not aff:
            # quitar una unidad suelta (la última)
            for idx in range(len(new) - 1, -1, -1):
                if new[idx][1] is None:
                    del new[idx]
                    break
            else:
                raise AssertionError('no hay unidad suelta')
        # bricks de tamaño 1 pasan a unidad
        new = [(w, ci) if (ci is not None and w >= 2) else (w, None) for (w, ci) in new]
        assert sum(w for w, _ in new) == n - s - 1, (s, new)
        comp = new
        res.append(comp)
    return res


def cuts(comp):
    c = set(); s = 0
    for w, _ in comp[:-1]:
        s += w; c.add(s)
    return c


def window_ok(fl):
    for s in range(len(fl) - 1):
        A = cuts(fl[s]); B = cuts(fl[s + 1])
        for l in B:
            if l not in A and l + 1 not in A:
                return s
    return None
