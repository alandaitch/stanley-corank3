"""Pilas anidadas por dominancia respecto de un orden total de los puntos.

Puntos numerados por rango: 0 = el mas pesado. Un conjunto A domina a B (B <= A) si
para todo k, |B en los k mas pesados| <= |A en los k mas pesados|.
Corte (L', U') de la etapa nueva se anida en (L, U) de la anterior si L' <= L y U' <= U.
Si existe tal pila, sirve para TODOS los pesos compatibles con el orden.
"""
import itertools
import random
import sys
from activity import CATALOG, line_table
from nested import classes_through, collinear


def dominated(B, A, m):
    """True si B <=_dom A. Conjuntos como mascaras de bits; bit 0 = mas pesado."""
    cb = ca = 0
    for k in range(m):
        if B >> k & 1:
            cb += 1
        if A >> k & 1:
            ca += 1
        if cb > ca:
            return False
    return True


def mask(pts):
    r = 0
    for p in pts:
        r |= 1 << p
    return r


def search_dom(m, lines, limit=10**6, first=None, seqfilter=None):
    """Busca una pila anidada por dominancia. Devuelve la traza o None."""
    tab = line_table(m, lines)
    nodes = [0]

    def rec(Q, prev, trace):
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        cands = sorted(Q)
        if first is not None and prev is None:
            cands = first
        for j in cands:
            if seqfilter is not None and not seqfilter(trace, j, Q):
                continue
            cls = classes_through(Q, j, tab)
            if len(cls) < 2:
                continue
            Q2 = Q - {j}
            full = mask(Q2)
            cm = [mask(c) for c in cls]
            seen = set()
            for od in itertools.permutations(range(len(cls))):
                cuts, low = [], 0
                for i in od[:-1]:
                    low |= cm[i]
                    cuts.append(low)
                key = tuple(cuts)
                if key in seen:
                    continue
                seen.add(key)
                if prev is not None:
                    ok = True
                    for Lp in cuts:
                        Up = full & ~Lp
                        if not any(dominated(Lp, L, m) and dominated(Up, U, m) for (L, U) in prev):
                            ok = False
                            break
                    if not ok:
                        continue
                step = (j, [tuple(cls[i]) for i in od])
                if collinear(Q2, tab):
                    return trace + [step]
                r = rec(Q2, [(L, full & ~L) for L in cuts], trace + [step])
                if r is not None:
                    return r
        return None

    return rec(frozenset(range(m)), None, [])


def relabel(m, lines, sigma):
    """Renombra los puntos: sigma[k] pasa a ser el punto k (rango k)."""
    rank = {p: k for k, p in enumerate(sigma)}
    return m, [tuple(sorted(rank[p] for p in H)) for H in lines]


if __name__ == "__main__":
    from canon2 import instance
    mmax, trials, seed = (int(v) for v in sys.argv[1:4])
    kind = sys.argv[4] if len(sys.argv) > 4 else "rand"
    rng = random.Random(seed)
    bad = lim = shown = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        sigma = list(range(m))
        rng.shuffle(sigma)
        m, lines = relabel(m, lines, sigma)
        try:
            r = search_dom(m, lines)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            if shown < 5:
                shown += 1
                print("SIN PILA POR DOMINANCIA", m, [H for H in lines if len(H) > 2])
    print(kind, "mmax", mmax, "pruebas", trials, "sin pila:", bad, "limite:", lim)
