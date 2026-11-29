"""Alcance del Corolario 2.1: pilas finas de N(a), a>=W, con masa final distinta de a+g_i.

Para cada k posible enumera pilas finas con ideal h(N(a)^*) (poda por (C), verificación directa).
Reporta las masas finales que aparecen y si alguna no es la de un rayo.
Uso: python3 p1_otras.py mmin mmax delta   (a = W + delta)
"""
import sys, os, pickle
from p1_lib import *
from p1_teo12 import enumerar

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
mmin, mmax, delta = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
st = dict(espacios=0, pilas=0, final_no_rayo=0, no_generalizada=0)
from collections import Counter


def forma_generalizada(rectas, p, a, pila, n, k):
    """Torre virtual: multiconjunto U{0..g_i-1} (todos los rayos) menos {0..g-1}, g = n-k-a."""
    gs = [len(R) - 1 for R in rectas if p in R]
    ext = [len(R) for R in rectas if p not in R]
    g = n - k - a
    if not (1 <= g <= max(gs)):
        return "g fuera de rango"
    J, I, D = [], [], []
    for comp in pila:
        gr = [i for i, w in enumerate(comp) if w >= a]
        if len(gr) != 1:
            return "partes grandes"
        i = gr[0]
        J.append(comp[i] - a); I.append(comp[:i]); D.append(tuple(reversed(comp[i + 1:])))
    want = Counter(x for gi in gs for x in range(gi)) - Counter(range(g))
    if Counter(J) != want:
        return "torre"
    def ps(c):
        s, o = 0, set()
        for w in c:
            s += w; o.add(s)
        return o
    for side in (I, D):
        for s in range(len(side) - 1):
            A = ps(side[s])
            if any(l not in A and l + 1 not in A for l in ps(side[s + 1])):
                return "P2"
    cnt = Counter(w for side in (I, D) for c in side for w in c if w >= 2)
    for mu in range(2, max(ext) + 3):
        if cnt.get(mu, 0) != sum(1 for l in ext if l > mu):
            return "P3"
    return None
for m in range(mmin, mmax + 1):
    for big in cat[m]:
        if any(len(L) == m for L in big):
            continue
        rectas = completar(m, [list(L) for L in big])
        W = m - 1
        a = W + delta
        n = W + a
        for p in range(m):
            st["espacios"] += 1
            masas_rayo = {a + len(R) - 1 for R in rectas if p in R}
            hc = {}
            for k in range(1, n - 1):
                for pila in enumerar(m, rectas, p, a, k, 2000):
                    ok, msg = verificar_pila(m, rectas, p, a, pila, hc)
                    assert ok, msg
                    st["pilas"] += 1
                    fg = forma_generalizada(rectas, p, a, pila, n, k)
                    if fg:
                        st["no_generalizada"] += 1
                        print("NO GENERALIZADA", m, big, p, a, pila, fg)
                    if n - k not in masas_rayo:
                        st["final_no_rayo"] += 1
                        if st["final_no_rayo"] <= 5:
                            print("FINAL NO RAYO", m, big, p, a, pila)
    print(m, st, flush=True)
