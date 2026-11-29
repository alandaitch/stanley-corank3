# Una N de la construcción 10.4 de DG (unidades en L0, rectas de unidad de masa <= 5, L0° máxima, u0 >= 4)
# donde el criterio del Teorema 10.7 falla: suma_j min(r°_j, r°_{j-1}) < Z = E + t*x.
# Muestra que el Teorema C necesita una cota inferior de rectas pares (hipótesis H4).
# X = recta M de 19 puntos + 12 puntos Z; 17 rectas de cuatro puntos (terna de Z más un punto de M);
# 12 rectas de tres puntos (par de Z más un punto de M). L0 sólo tiene unidades (a0 = 0): u0 = 38, t = 19.
# Cada recta de dos puntos de X es traza de una secante. D' y pisos: código del autor y código propio.
import sys, os, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor
from base import dprima, pisos

def construir(JM=17, z=12, n4=17, n3=12, semilla=1):
    rng = random.Random(semilla)
    M = list(range(JM + 2))
    Z = list(range(JM + 2, JM + 2 + z))
    while True:
        # ternas de Z con pares disjuntos, luego pares sueltos
        usados = set()
        bloques = []
        ternas = list(itertools.combinations(Z, 3))
        rng.shuffle(ternas)
        for T in ternas:
            ps = {frozenset(c) for c in itertools.combinations(T, 2)}
            if not (ps & usados):
                bloques.append(list(T))
                usados |= ps
                if len(bloques) == n4:
                    break
        if len(bloques) < n4:
            continue
        pares = [c for c in itertools.combinations(Z, 2) if frozenset(c) not in usados]
        if len(pares) < n3:
            continue
        rng.shuffle(pares)
        bloques += [list(c) for c in pares[:n3]]
        # un punto de M por bloque: bloques que comparten un punto de Z reciben puntos distintos
        color = {}
        ok = True
        for i, B in enumerate(bloques):
            prohibidos = {color[j] for j in range(i) if set(bloques[j]) & set(B)}
            libres = [m for m in M if m not in prohibidos]
            if not libres:
                ok = False
                break
            color[i] = rng.choice(libres)
        if ok:
            break
    largas = [frozenset(M)] + [frozenset(B + [color[i]]) for i, B in enumerate(bloques)]
    m = JM + 2 + z
    cub = set()
    for y in largas:
        for c in itertools.combinations(sorted(y), 2):
            assert c not in cub
            cub.add(c)
    dos = [frozenset(c) for c in itertools.combinations(range(m), 2) if c not in cub]
    return m, largas, dos

def emparejar(dos, u0):
    """Reparte las rectas de dos puntos en a lo sumo u0 emparejamientos (coloreo voraz de aristas)."""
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
    JM, z, n4, n3 = 17, 12, 17, 12
    m, largas, dos = construir(JM, z, n4, n3)
    x = m                      # todos los puntos de X están fuera de L0
    t = JM + 2                 # puntos virtuales: L0° tiene t puntos, máxima en S°
    u0 = 2*t
    clases = emparejar(dos, u0)
    assert clases is not None, "faltan unidades para usar todas las rectas de dos puntos"
    for C in clases:
        vistos = set()
        for par in C:
            assert not (par & vistos)
            vistos |= par
    E = len(dos)
    Npar = len(largas)         # rectas sin unidades: sólo las de tres o más puntos
    J = max(len(y) for y in largas) - 2
    Z = E + t*x
    sec = [len(y) for y in largas]
    print("X: %d puntos; rectas largas: %d (tamaños %s)" % (m, len(largas), sorted(sec, reverse=True)))
    print("N: %d dobles, u0 = %d unidades, masa %d; a0 = 0, t = %d, J = %d" % (m, u0, 2*m + u0, t, J))
    print("E = %d secantes, N_par = %d, Z = E + t*x = %d" % (E, Npar, Z))
    print("hipótesis (H3): a0 + t = %d >= J + 2 = %d: %s" % (t, J + 2, t >= J + 2))
    from math import comb
    print("hipótesis (H4): N_par >= floor(x/2) + C(J+1,2) = %d: %s" % (x//2 + comb(J + 1, 2), Npar >= x//2 + comb(J + 1, 2)))
    n2, K2 = x + t, t
    b2 = Npar + E + t*x
    for nombre in ("autor", "propio"):
        if nombre == "autor":
            ch, why = dprime_chains(n2, K2, sec)
            fl = pisos_con_cola(n2, K2, ch, orden=True)
            rs = [r for c, r in fl]
            Us = [c.count(1) for c, r in fl]
        else:
            ch = dprima(n2, K2, sec)
            fl = pisos(n2, K2, ch, orden=True)
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
        assert sum(Us) == b2
        vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
        print("código %s: cadenas %s" % (nombre, ch))
        print("   suma de U_j = b(S°) = %d; suma_j min(r_j, r_{j-1}) = %d; pérdida = %d" % (b2, sum(vs), b2 - sum(vs)))
        print("   criterio del Teorema 10.7: suma >= Z ? %s (faltan %d)" % (sum(vs) >= Z, Z - sum(vs)))
    # Tercera comprobación: N como espacio ponderado y D' de la revisión (sólo lectura).
    sys.path.insert(0, os.path.join(AQUI, "..", "..", "revision", "continuacion", "dprima-grueso-2"))
    from geo import Esp
    from t_teo import datos, colas
    from dp2 import dprima as dprima_rev, pisos_finos
    U = list(range(m, m + u0))
    bloques = [sorted(y) for y in largas] + [U]
    for u, C in zip(U, clases):
        for par in C:
            bloques.append([u] + sorted(par))
    N = Esp(m + u0, bloques, [2]*m + [1]*u0)     # Esp comprueba que ningún par se repite
    L0 = next(y for y in N.lines if y == frozenset(U))
    d = datos(N, L0)
    assert d is not None, "N no cumple las hipótesis de la construcción"
    print("revisión: u0 = %d, a0 = %d, x = %d, E = %d, rectas pares = %d" % (d["u0"], d["a0"], d["x"], d["E"], d["pares"]))
    tam2 = [len(T) for T in d["traz"]] + [2]*(t*d["x"])
    ch = dprima_rev(d["x"] + d["a0"] + t, d["a0"] + t, tam2)
    fl = pisos_finos(d["x"] + d["a0"] + t, d["a0"] + t, ch, orden10=True)
    v = colas(fl)
    print("revisión: suma_j min(r_j, r_{j-1}) = %d, Z = %d, criterio: %s" % (sum(v), d["E"] + t*d["x"], sum(v) >= d["E"] + t*d["x"]))
    print("hipótesis del Teorema 10.8 de DG: u0 >= 6: %s; rectas pares >= x - 1: %s; etiquetas menores que x distintas: %s"
          % (u0 >= 6, d["pares"] >= d["x"] - 1, len([l for c in ch for l in c if l < x]) == len(set(l for c in ch for l in c if l < x))))
    # Con otro orden de ladrillos el criterio vale. Regla inversa: entre primeras etiquetas iguales, la ronda tardía va primero.
    from orden import pisos_orden, perdida, orden_inverso
    from geo import h_dual
    from pve import ideal, verificar
    ch = dprima(n2, K2, sec)
    idx = orden_inverso(ch)
    fl = pisos_orden(n2, K2, ch, idx)
    rs = [r for c, r, U in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    print("regla inversa: orden de ladrillos %s; pérdida = %d; suma_j min(r_j, r_{j-1}) = %d >= Z = %d: %s"
          % (idx, perdida(fl), sum(vs), Z, sum(vs) >= Z))
    eps = u0 - 2*t
    c = []
    resto = Z
    for v_ in vs:
        cj = min(v_, resto)
        c.append(cj)
        resto -= cj
    assert resto == 0
    s = []
    resto = E
    for cj in c:
        sj = min((2*cj + eps)//3, resto)
        s.append(sj)
        resto -= sj
    assert resto == 0
    pis = []
    for (comp, r, U_), cj, sj in zip(fl, c, s):
        base = [2*y for y in comp]
        assert all(y == 1 for y in comp[len(comp) - cj:])
        pis.append((2, base[:len(base) - cj] + [3]*sj + [1]*(2*cj + eps - 3*sj)))
    ok = verificar(ideal(N.n, pis), h_dual(N))[1]
    print("pila del Teorema 10.7 con la regla inversa: ideal verificado contra h: %s" % ok)
