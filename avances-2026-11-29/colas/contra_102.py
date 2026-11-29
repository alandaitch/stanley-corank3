# Contraejemplo a la Conjetura 10.2: PG(2,q) menos c rectas en posición general.
# Usa el código del autor (g0b.pisos_con_cola y dprima.dprime_chains) para D' y las colas.
# Uso: python3 contra_102.py q c
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor
from nucleo import pg_lines, restrict   # código del autor

def espacio(q, c):
    P, lines = pg_lines(q)
    con = [(1, t, t*t % q) for t in range(q)] + [(0, 0, 1)]   # puntos de una cónica dual
    quita = set()
    for u in con[:c]:
        for i, p in enumerate(P):
            if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0:
                quita.add(i)
    sub = [i for i in range(len(P)) if i not in quita]
    idx = {p: i for i, p in enumerate(sub)}
    L = [frozenset(idx[p] for p in y) for y in restrict(sub, lines)]
    return len(sub), L

def verificar_espacio(m, L):
    """Comprueba que L es un espacio lineal: cada par de puntos está en exactamente una recta."""
    from itertools import combinations
    cuenta = {}
    for y in L:
        for a, b in combinations(sorted(y), 2):
            cuenta[(a, b)] = cuenta.get((a, b), 0) + 1
    assert len(cuenta) == m*(m - 1)//2 and all(v == 1 for v in cuenta.values())
    assert all(len(y) < m for y in L)

if __name__ == "__main__":
    q, c = int(sys.argv[1]), int(sys.argv[2])
    m, L = espacio(q, c)
    verificar_espacio(m, L)
    big = max(len(y) for y in L)
    peor = None
    for L0 in L:
        if len(L0) != big:
            continue
        x = m - len(L0)
        sec = [len(y) for y in L if y != L0 and len(y) >= 3]
        ch, why = dprime_chains(m, len(L0), sec)
        assert ch is not None
        bext = sum(1 for y in L if not (y & L0))
        bext2 = sum(1 for y in L if not (y & L0) and len(y) == 2)
        for orden in (False, True):
            fl = pisos_con_cola(m, len(L0), ch, orden=orden)
            assert fl is not None
            for u0 in range(1, x + 2):
                A = 0
                rp = 10**9
                for comp, r in fl:
                    A += min(r, rp, u0)
                    rp = r
                B = sum(min(u0, i) for i in range(x))
                C = u0*(x//2)
                obj = min(B, C, bext)
                if peor is None or A - obj < peor[0]:
                    peor = (A - obj, u0, A, B, C, bext, bext2, len(L0), x, len(L) - 1, orden, sorted(L0))
    print("PG(2,%d) menos %d rectas: puntos %d" % (q, c, m))
    print("peor caso: holgura %d, u0 %d, A %d, B %d, C %d, b_ext %d, b2_ext %d, K %d, x %d, b %d, regla de orden 10.3: %s"
          % peor[:11])
    print("recta L0:", peor[11])
    print("CONTRAEJEMPLO" if peor[0] < 0 else "sin falla")
