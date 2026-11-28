# Revisión del Lema σ0. Enumeración propia.
# 1) Catálogo de 4 a 9 puntos: todo peso, toda recta L0 con U_e par.
#    Compara sigma (fórmula DG), sigma de PU (Prop. 9.1) y la fórmula de área. Controla el lema.
# 2) PG(2,2) y PG(2,3): todo conjunto de unidades y toda recta L0 (sigma sólo depende de U y L0).
# 3) PG(2,5) y PG(2,7): conjuntos de unidades al azar.
import sys, json, random, itertools
from collections import Counter
from geo import catalogo, pg

def tau(w):
    m = w // 2
    return m * (m - 1) if w % 2 == 0 else m * m

def lema(U, L0, lines):
    """Lado derecho del lema: (a) U en L0, o (b) U en una recta L1 != L0."""
    if U <= L0:
        return True
    return any(U <= L for L in lines if L != L0)

st = Counter()
# 1) catálogo
for m, gi, Ls in catalogo(4, 9):
    pts = range(m)
    for bits in range(1 << m):
        w = {p: 1 + ((bits >> p) & 1) for p in pts}
        U = frozenset(p for p in pts if w[p] == 1)
        n = sum(w.values())
        t = m - len(U)
        for L0 in Ls:
            Ue = len(U - L0)
            if Ue % 2:
                continue
            st["cat casos"] += 1
            s_dg = sum(len(L & U) // 2 for L in Ls if L != L0) - Ue // 2
            K = sum(w[p] for p in L0); H = n - K; hh = H // 2
            s_pu = t + sum(len(L & U) // 2 for L in Ls) - K // 2 - hh
            area = 2 * (sum(n - 2 * j for j in range(1, hh + 1)) - sum(tau(sum(w[p] for p in L)) for L in Ls if L != L0))
            if not (s_dg == s_pu == area):
                st["cat sigma distintas"] += 1
            if (s_dg == 0) != lema(U, L0, Ls):
                st["cat FALLA del lema"] += 1
            st["cat sigma=0"] += s_dg == 0
            if s_dg < 0:
                st["cat sigma negativa"] += 1
# 2) y 3) planos
def plano(q, todos, N, rng):
    P, lines = pg(q)
    allpts = range(len(P))
    def casos():
        if todos:
            for r in range(len(P) + 1):
                for U in itertools.combinations(allpts, r):
                    yield frozenset(U)
        else:
            for _ in range(N):
                modo = rng.random()
                if modo < 0.4:  # unidades casi colineales
                    L = rng.choice(lines); k = rng.randint(2, len(L))
                    U = set(rng.sample(sorted(L), k))
                    U |= set(rng.sample(range(len(P)), rng.randint(0, 2)))
                else:
                    U = set(rng.sample(range(len(P)), rng.randint(0, min(14, len(P)))))
                yield frozenset(U)
    for U in casos():
        for L0 in lines:
            Ue = len(U - L0)
            if Ue % 2:
                continue
            st["PG%d casos" % q] += 1
            s = sum(len(L & U) // 2 for L in lines if L != L0) - Ue // 2
            st["PG%d sigma=0" % q] += s == 0
            if (s == 0) != lema(U, L0, lines):
                st["PG%d FALLA del lema" % q] += 1
            if s < 0:
                st["PG%d sigma negativa" % q] += 1
rng = random.Random(5)
plano(2, True, 0, rng)
plano(3, True, 0, rng)
plano(5, False, 20000, rng)
plano(7, False, 5000, rng)
print(json.dumps(st, sort_keys=True))
