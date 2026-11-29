# Una N de la construcción 10.4 donde el criterio del Teorema 10.7 falla con TODO orden de ladrillos.
# X = recta M de 46 puntos + los 16 puntos del plano afín AG(2,4). Cada una de las 20 rectas afines
# se alarga con un punto propio de M: 20 rectas de cinco puntos. No hay más rectas largas.
# L0 sólo tiene unidades: a0 = 0, t = 46, u0 = 92. Cada recta de dos puntos de X es traza de una secante.
# D' y pisos: código del autor, propio y de la revisión. Órdenes de ladrillos: todos.
import sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "revision", "continuacion", "dprima-grueso-2"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor
from geo import Esp                     # código de la revisión
from t_teo import datos, colas          # código de la revisión
from dp2 import dprima as dprima_rev, pisos_finos
from base import dprima
from orden import pisos_orden, perdida

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]     # producto en GF(4); la suma es el xor

def plano_afin_4():
    pts = [(a, b) for a in range(4) for b in range(4)]
    idx = {p: i for i, p in enumerate(pts)}
    rectas = []
    for s in range(4):
        for c in range(4):
            rectas.append([idx[(a, MUL[s][a] ^ c)] for a in range(4)])
    for c in range(4):
        rectas.append([idx[(c, b)] for b in range(4)])
    return 16, rectas

def construir(JM=44):
    nM = JM + 2
    M = list(range(nM))
    z, rectas = plano_afin_4()
    Z = list(range(nM, nM + z))
    largas = [frozenset(M)] + [frozenset([Z[i] for i in r] + [M[k]]) for k, r in enumerate(rectas)]
    m = nM + z
    cub = set()
    for y in largas:
        for c in itertools.combinations(sorted(y), 2):
            assert c not in cub, "par repetido"
            cub.add(c)
    dos = [frozenset(c) for c in itertools.combinations(range(m), 2) if c not in cub]
    return m, largas, dos

def emparejar(dos, u0):
    clases = [[] for _ in range(u0)]
    usados = [set() for _ in range(u0)]
    for par in sorted(dos, key=sorted):
        for i in range(u0):
            if not (par & usados[i]):
                clases[i].append(par)
                usados[i] |= par
                break
        else:
            return None
    return clases

if __name__ == "__main__":
    JM = int(sys.argv[1]) if len(sys.argv) > 1 else 44
    m, largas, dos = construir(JM)
    x = m
    t = JM + 2
    u0 = 2*t
    clases = emparejar(dos, u0)
    assert clases is not None
    E = len(dos)
    Npar = len(largas)
    J = max(len(y) for y in largas) - 2
    Z = E + t*x
    sec = [len(y) for y in largas]
    b2 = Npar + E + t*x
    print("X: %d puntos; rectas largas: una de %d puntos y %d de cinco" % (m, JM + 2, len(largas) - 1))
    print("N: %d dobles, u0 = %d unidades, masa %d; a0 = 0, t = %d, J = %d" % (m, u0, 2*m + u0, t, J))
    print("E = %d secantes, N_par = %d, x - 1 = %d, Z = %d, b(S°) = %d" % (E, Npar, x - 1, Z, b2))
    # N como espacio ponderado; Esp comprueba que ningún par se repite
    U = list(range(m, m + u0))
    bloques = [sorted(y) for y in largas] + [U]
    for u, C in zip(U, clases):
        vistos = set()
        for par in C:
            assert not (par & vistos)
            vistos |= par
            bloques.append([u] + sorted(par))
    N = Esp(m + u0, bloques, [2]*m + [1]*u0)
    L0 = next(y for y in N.lines if y == frozenset(U))
    d = datos(N, L0)
    assert d is not None and d["E"] == E and d["pares"] == Npar and d["a0"] == 0 and d["x"] == x
    print("revisión: N cumple las hipótesis; u0 = %d, a0 = %d, x = %d, E = %d, rectas pares = %d" % (d["u0"], d["a0"], d["x"], d["E"], d["pares"]))
    n2, K2 = x + t, t
    cha, why = dprime_chains(n2, K2, sec)
    fa = pisos_con_cola(n2, K2, cha, orden=True)
    ra = [r for c, r in fa]
    va = [min(a, c) for a, c in zip(ra, [10**9] + ra[:-1])]
    print("código del autor: cadenas %s ..." % [c[:5] for c in cha])
    print("   suma_j min(r_j, r_{j-1}) = %d < Z = %d: faltan %d" % (sum(va), Z, Z - sum(va)))
    tam2 = [len(T) for T in d["traz"]] + [2]*(t*x)
    chr_ = dprima_rev(n2, K2, tam2)
    vr = colas(pisos_finos(n2, K2, chr_, orden10=True))
    print("código de la revisión: suma = %d, Z = %d, criterio: %s" % (sum(vr), Z, sum(vr) >= Z))
    for var in ("literal", "recorte"):
        ch = dprima(n2, K2, sec, variante=var)
        for p in itertools.permutations(range(len(ch))):
            fl = pisos_orden(n2, K2, ch, list(p))
            rs = [r for c, r, U_ in fl]
            vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
            print("código propio, variante %s, orden de ladrillos %s: pérdida %d, suma %d, Z %d, criterio: %s"
                  % (var, list(p), perdida(fl), sum(vs), Z, sum(vs) >= Z))
