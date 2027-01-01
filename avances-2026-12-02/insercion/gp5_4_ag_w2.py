"""gp5_4_ag_w2: búsqueda exhaustiva de certificados del Teorema W2.

Trabajo de una IA. Ningún humano revisó este código.
W2 (RESULTADO_2 §1): se pela p1 en el eje z, p2 en el eje x, y se apila
una pila Γ'' de N'' = N - {p1, p2} en el eje y (con (P1) en N'').
Condiciones: (W2-x) con los rayos de p2 (K_0 último) y la primera clase f_s
de Γ''; (W2-z) con los rayos de p1 ({p2} ∪ K_0 último) y la última clase u_s.
Todo certificado hallado se verifica construyendo Γ y chequeando ideal,
pureza y conteo (full_check_3axis). La búsqueda es exacta para (P1) en Γ''.
"""
from itertools import permutations
from gp5_4_ag_lib import Geo, full_check_3axis
from gp5_4_ag_buscar import _cuts


def _seqs(ws):
    """Secuencias de pesos distintas (multiconjunto)."""
    return set(permutations(ws))


def _cover_seqs(ws, needs, a, fmin, umin):
    """Como _covering_seqs, con primera clase >= fmin y última >= umin."""
    needs = sorted(set(needs))
    m = len(needs)
    counts = {}
    for w in ws:
        counts[w] = counts.get(w, 0) + 1
    seq = []

    def rec(p, i, left):
        if left == 1:
            if i == m:
                last = [w for w, c in counts.items() if c > 0][0]
                if last >= umin:
                    yield tuple(seq + [last])
            return
        for w in list(counts):
            if counts[w] == 0:
                continue
            if not seq and w < fmin:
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
    yield from rec(0, 0, len(ws))


def search_gamma2(geo, a, Q, sigma, F, U):
    """Pila de N''=Q con orden sigma, primera clase >= F[s], última >= U[s]."""
    cls = []
    QQ = set(Q)
    for q in sigma:
        cls.append(geo.classes(QQ, q))
        QQ.discard(q)
    if geo.rank3(QQ):
        return None
    k = len(sigma)
    W = [[sum(a[p] for p in c) for c in cl] for cl in cls]
    fail = set()

    def rec(s, seq):
        if s == 0:
            return [seq]
        key = (s, frozenset(_cuts(seq)))
        if key in fail:
            return None
        for prev in _cover_seqs(W[s - 1], _cuts(seq), a[sigma[s]], F[s - 1], U[s - 1]):
            r = rec(s - 1, prev)
            if r is not None:
                return r + [seq]
        fail.add(key)
        return None

    for last in _cover_seqs(W[k - 1], [], 0, F[k - 1], U[k - 1]):
        r = rec(k - 1, last)
        if r is not None:
            out = []
            for q, cl, sq in zip(sigma, cls, r):
                pool = list(cl)
                pi = []
                for w in sq:
                    c = next(c for c in pool if sum(a[p] for p in c) == w)
                    pool.remove(c)
                    pi.append(c)
                out.append((q, pi))
            return out
    return None


def _order_from_seq(classes, a, seq):
    pool = list(classes)
    pi = []
    for w in seq:
        c = next(c for c in pool if sum(a[p] for p in c) == w)
        pool.remove(c)
        pi.append(c)
    return pi


def search_w2(geo, a, pairs=None, verify=True):
    N = set(geo.points)
    out = None
    if pairs is None:
        pairs = [(p, q) for p in geo.R for q in geo.R if p != q]
    for p1, p2 in pairs:
        line = geo.line_of(p1, p2)
        K0 = frozenset(line - {p1, p2})
        Npp = N - {p1, p2}
        if not geo.rank3(Npp):
            continue
        # rayos de p2 en N - p1, K0 último
        c2 = geo.classes(N - {p1}, p2)
        c2_rest = [c for c in c2 if c != K0]
        # rayos de p1 en N, {p2} ∪ K0 último
        c1 = geo.classes(N, p1)
        last1 = frozenset({p2} | K0)
        c1_rest = [c for c in c1 if c != last1]
        sums2 = {}
        for sq in _seqs([sum(a[p] for p in c) for c in c2_rest]):
            ps = _cuts(sq) + ([sum(sq)] if K0 else [])
            sums2[tuple(sorted(ps))] = sq
        sums1 = {}
        for sq in _seqs([sum(a[p] for p in c) for c in c1_rest]):
            ps = _cuts(sq) + [sum(sq)]
            sums1[tuple(sorted(ps))] = sq
        Rpp = [r for r in geo.R if r not in (p1, p2)]
        for sigma in permutations(Rpp):
            C, acc = [], 0
            for q in sigma:
                acc += a[q]
                C.append(acc)

            def need(ps, Cs):
                ge = [M - Cs for M in ps if M >= Cs]
                return min(ge) if ge else None
            Fopts = {}
            for ps, sq in sums2.items():
                F = tuple(need(ps, Cs) for Cs in C)
                if None not in F:
                    Fopts.setdefault(F, sq)
            Uopts = {}
            for ps, sq in sums1.items():
                U = tuple(need(ps, Cs) for Cs in C)
                if None not in U:
                    Uopts.setdefault(U, sq)
            Fl = _pareto(Fopts)
            Ul = _pareto(Uopts)
            for F in Fl:
                for U in Ul:
                    g2 = search_gamma2(geo, a, Npp, sigma, F, U)
                    if g2 is None:
                        continue
                    pi1 = _order_from_seq(c1_rest, a, Uopts[U]) + [last1]
                    pi2 = _order_from_seq(c2_rest, a, Fopts[F]) + ([K0] if K0 else [])
                    st = [(p1, 2, (0, 1), pi1), (p2, 0, (2, 1), pi2)]
                    st += [(q, 1, (2, 0), pi) for q, pi in g2]
                    if verify:
                        ok, msg = full_check_3axis(geo, a, st)
                        assert ok, ("W2 hallado pero Γ falla", msg, st)
                    return st
    return out


def _pareto(d):
    keys = list(d)
    res = []
    for k in keys:
        if not any(o != k and all(x <= y for x, y in zip(o, k)) for o in keys):
            res.append(k)
    return res


if __name__ == "__main__":
    g = Geo({"A", "B", "C"}, 0, with_e=False)
    a = {"r1": 6, "r2": 3, "r3": 2, "r4": 1, "A": 5, "B": 19, "C": 12}
    st = search_w2(g, a)
    print("cuadrángulo duro, W2:", st is not None)
    if st:
        for x in st:
            print(x[0], x[1], x[2], [sorted(c) for c in x[3]])
