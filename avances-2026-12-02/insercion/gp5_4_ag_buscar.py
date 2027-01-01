"""gp5_4_ag_buscar: búsqueda exhaustiva de pilas en 1 eje con (P1).

Trabajo de una IA. Ningún humano revisó este código.
(P1): solo se borran los puntos de R. El resto final es L.
Para cada orden de borrado sigma se recorre hacia atrás:
la etapa k es libre; cada etapa anterior debe cubrir los cortes
de la siguiente (Lema 4). Se memorizan los conjuntos de cortes que fallan.
La búsqueda es exacta: si devuelve None, no hay pila con (P1).
"""
from itertools import permutations
from gp5_4_ag_lib import Geo, check_1axis


def stage_classes(geo, sigma):
    Q = set(geo.points)
    out = []
    for q in sigma:
        out.append(geo.classes(Q, q))
        Q.discard(q)
    return out


def _covering_seqs(ws, needs, a):
    """Órdenes (como secuencias de pesos, sin repetir multiconjuntos) cuyos
    cortes cubren cada l' de needs con un corte en [l', l'+a]."""
    needs = sorted(set(needs))
    m = len(needs)
    counts = {}
    for w in ws:
        counts[w] = counts.get(w, 0) + 1
    total_left = len(ws)
    seq = []

    def rec(p, i, left):
        if left == 1:
            # el último elemento no da corte
            if i == m:
                last = [w for w, c in counts.items() if c > 0][0]
                yield tuple(seq + [last])
            return
        for w in list(counts):
            if counts[w] == 0:
                continue
            c = p + w
            j = i
            if j < m and needs[j] < c - a:
                continue
            while j < m and needs[j] <= c:
                j += 1
            counts[w] -= 1
            seq.append(w)
            yield from rec(c, j, left - 1)
            seq.pop()
            counts[w] += 1
    yield from rec(0, 0, total_left)


def _cuts(seq):
    out, s = [], 0
    for w in seq[:-1]:
        s += w
        out.append(s)
    return out


def search_sigma(geo, a, sigma, fail=None):
    """fail: memo compartida entre órdenes. La clave incluye sigma[:s+1],
    que determina las clases de las etapas 0..s."""
    cls = stage_classes(geo, sigma)
    k = len(sigma)
    W = [[sum(a[p] for p in c) for c in cl] for cl in cls]
    if fail is None:
        fail = set()

    def rec(s, seq):
        # seq: secuencia de pesos de la etapa s (índice 0..k-1). Busca etapas < s.
        if s == 0:
            return [seq]
        key = (tuple(sigma[:s + 1]), frozenset(_cuts(seq)))
        if key in fail:
            return None
        aj = a[sigma[s]]
        for prev in _covering_seqs(W[s - 1], _cuts(seq), aj):
            r = rec(s - 1, prev)
            if r is not None:
                return r + [seq]
        fail.add(key)
        return None

    for last in _covering_seqs(W[k - 1], [], 0):
        r = rec(k - 1, last)
        if r is not None:
            return to_stack(cls, a, sigma, r)
    return None


def to_stack(cls, a, sigma, seqs):
    stages = []
    for q, cl, seq in zip(sigma, cls, seqs):
        pool = list(cl)
        pi = []
        for w in seq:
            for c in pool:
                if sum(a[p] for p in c) == w:
                    pi.append(c)
                    pool.remove(c)
                    break
        stages.append((q, pi))
    return stages


def search(geo, a, sigmas=None, first=True):
    """Devuelve lista de (sigma, pila) encontradas. first=True corta en la primera."""
    found = []
    if sigmas is None:
        sigmas = permutations(geo.R)
    fail = set()
    for sigma in sigmas:
        st = search_sigma(geo, a, sigma, fail)
        if st is not None:
            ok, msg = check_1axis(geo, a, st)
            assert ok, msg
            found.append((sigma, st))
            if first:
                break
    return found


if __name__ == "__main__":
    import random
    import time
    random.seed(1)
    t0 = time.time()
    g = Geo({"A", "B", "C", "h1", "h2"}, 1)
    a = {p: random.randint(1, 6) for p in g.points}
    print(a)
    res = search(g, a, first=False)
    print(len(res), "órdenes con pila", time.time() - t0)
    for s, st in res[:3]:
        print(s)
        for q, pi in st:
            print("  ", q, [sorted(c) for c in pi])
