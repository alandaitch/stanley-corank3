# Contraejemplos chicos a la Conjetura 10.2: plano proyectivo de orden q más t puntos genéricos.
# El plano se arma con un conjunto de diferencias cíclico (se verifica). Cada punto nuevo sólo tiene rectas de dos puntos.
# D' y colas con el código del autor. Mide también la versión con b2_ext (rectas exteriores de dos puntos).
import sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor

DIF = {2: [0, 1, 3], 3: [0, 1, 3, 9], 4: [0, 1, 4, 14, 16], 5: [0, 1, 3, 8, 12, 18],
       7: [0, 1, 3, 13, 32, 36, 43, 52], 8: [0, 1, 3, 7, 15, 31, 36, 54, 63], 9: [0, 1, 3, 9, 27, 49, 56, 61, 77, 81]}

def plano(q):
    v = q*q + q + 1
    D = DIF[q]
    difs = sorted((a - b) % v for a in D for b in D if a != b)
    assert difs == list(range(1, v)), "no es conjunto de diferencias"
    return v, [frozenset((d + i) % v for d in D) for i in range(v)]

def espacio(q, t):
    v, L = plano(q)
    L = list(L)
    for i in range(t):
        y = v + i
        for zz in range(v + i):
            L.append(frozenset((zz, y)))
    m = v + t
    cuenta = {}
    for y in L:
        for c in itertools.combinations(sorted(y), 2):
            cuenta[c] = cuenta.get(c, 0) + 1
    assert len(cuenta) == m*(m - 1)//2 and all(c == 1 for c in cuenta.values())
    return m, L

def peor(m, L):
    big = max(len(y) for y in L)
    res = None
    L0 = [y for y in L if len(y) == big][0]      # todas las rectas máximas son equivalentes aquí
    x = m - big
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    bext = sum(1 for y in L if not (y & L0))
    bext2 = sum(1 for y in L if not (y & L0) and len(y) == 2)
    for orden in (False, True):
        fl = pisos_con_cola(m, big, ch, orden=orden)
        for u0 in range(1, x + 2):
            A = 0
            rp = 10**9
            for comp, r in fl:
                A += min(r, rp, u0)
                rp = r
            B = sum(min(u0, i) for i in range(x))
            C = u0*(x//2)
            for nombre, obj in (("10.2", min(B, C, bext)), ("10.2 con b2_ext", min(B, C, bext2))):
                if res is None or A - obj < res[0]:
                    res = (A - obj, nombre, u0, A, B, C, bext, bext2, big, x, orden)
    return res

if __name__ == "__main__":
    for q in (2, 3, 4, 5, 7, 8, 9):
        for t in (1, 2, 3):
            m, L = espacio(q, t)
            r = peor(m, L)
            print("orden %d más %d puntos: %d puntos. Peor: holgura %d en %s, u0=%d, A=%d, B=%d, C=%d, b_ext=%d, b2_ext=%d, K=%d, x=%d, regla 10.3=%s%s"
                  % ((q, t, m) + r + ("  CONTRAEJEMPLO" if r[0] < 0 else "",)))
