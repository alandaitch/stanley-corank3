# Teorema W: todas las unidades en L0.
#   (a) L0 ∩ D recta máxima de los dobles y u0 >= 4|D| + 1.
#   (b) sin condición sobre los dobles y u0 >= 7|D| + 4.
# Construcción de la prueba, sin programa entero:
#   1. D′ sobre el espacio simple de los dobles (tablero de a0 filas completas y x pisos).
#   2. Marcas por prefijos de mesetas (Lema V2).
#   3. Pisos gruesos por el Lema M: los ladrillos pierden celdas a su derecha; se borran dos celdas de la cola.
#   4. Treses y doses: los forzados por ladrillos que mueren, y el resto en la cola, repartidos parejo.
#      Toda otra celda libre es un uno.
import sys, os, itertools
from base import RAIZ
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains
from alg_v import marcar, Falla


def construir_w(a0, x, u0, dobles_por_recta, general=False):
    """dobles_por_recta: lista de (d_L, tiene_unidad) para cada recta L != L0 con d_L >= 1 dobles.
    general=False: parte (a), tablero de a0 filas completas (pide a0 >= d_L).
    general=True: parte (b), tablero de a0 + t filas completas; t pares de unidades de L0 hacen de filas.
    Devuelve los pisos gruesos (espesor 2, composición)."""
    D = a0 + x
    n = 2*D + u0
    W = lambda j: n - 2*j
    masas = [d for d, _ in dobles_por_recta if d >= 3]
    if masas:
        Kst = a0
        if general:
            J = max(masas) - 2
            t = max(J, J + 2 - a0)
            if 2*t > u0:
                raise Falla("faltan unidades para prestar filas")
            Kst = a0 + t
        ch, why = dprime_chains(Kst + x, Kst, masas)
        if ch is None:
            raise Falla("D′: " + why)
    else:
        ch = []
    cB = lambda b, j: 1 + sum(1 for l in ch[b] if l >= j)
    O = lambda c: sum(1 for d, u in dobles_por_recta if u and d >= c + 1)
    E = lambda c: sum(1 for d, u in dobles_por_recta if not u and d >= c + 1)
    libres0 = {j: W(j) - sum(2*cB(b, j) for b in range(len(ch)) if cB(b, j) >= 2) for j in range(1, x + 1)}
    marca = marcar(ch, x, O, libres0)
    T = lambda b, j: 2*cB(b, j) + marca[(b, j)]
    # estado: lista de ["B", b], ["F", tamaño], ["U", celdas sueltas como unos], y la cola al final
    estado = [["B", b] for b in range(len(ch)) if cB(b, 1) >= 2]
    cola = W(1) - sum(T(b, 1) for _, b in estado)
    pisos = [([list(e) for e in estado], cola)]
    for j in range(1, x):
        nuevo = []
        ult = max([i for i, e in enumerate(estado) if e[0] == "B"], default=None)
        for i, (tipo, v) in enumerate(estado):
            if tipo == "U":
                nuevo.append(["U", v])
            elif tipo == "F":
                nuevo.append(["U", v])
            else:
                b = v
                if cB(b, j + 1) >= 2:
                    perd = T(b, j) - T(b, j + 1)
                    assert 0 <= perd <= 2
                    nuevo.append(["B", b])
                else:
                    perd = 2
                    nuevo.append(["F", T(b, j) - 2])
                if perd:
                    if i == ult and all(e[0] != "B" for e in estado[i + 1:]) and not estado[i + 1:]:
                        cola += perd          # el último elemento: sus celdas caen en la cola
                    else:
                        nuevo.append(["U", perd])
        cola -= 2
        if cola < 2:
            raise Falla("cola corta")
        estado = nuevo
        pisos.append(([list(e) for e in estado], cola))
    F3 = sum(1 for st, _ in pisos for e in st if e[0] == "F" and e[1] == 3)
    F2 = sum(1 for st, _ in pisos for e in st if e[0] == "F" and e[1] == 2)
    tres, dos = O(1) - F3, E(1) - F2
    if tres < 0 or dos < 0:
        raise Falla("partes forzadas de más")
    out = []
    for j, (st, cola) in enumerate(pisos):
        t = tres//x + (1 if j < tres % x else 0)
        s = dos//x + (1 if j < dos % x else 0)
        if 3*t + 2*s > cola:
            raise Falla("la cola no alcanza")
        comp = []
        for tipo, v in st:
            if tipo == "B":
                comp.append(T(v, j + 1))
            elif tipo == "F":
                comp.append(v)
            else:
                comp += [1]*v
        comp += [3]*t + [2]*s + [1]*(cola - 3*t - 2*s)
        assert sum(comp) == W(j + 1)
        out.append((2, comp))
    return out
