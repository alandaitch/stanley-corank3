"""Ejemplos de hueco: ni el presupuesto (B) ni el pegado los cubren; el algoritmo T termina.

Construccion. Tres rayos de g puntos (g primo) y c rayos de un punto, con c <= g - 2.
Bloques B(r, s) = {(0, r), (1, s), (2, r + s)} sobre Z_g: un diseno transversal TD(3, g).
El bloque B(0, 0) recibe los c puntos chicos. El punto chico a recibe ademas los bloques B(r, a r), r != 0.
Es un espacio lineal: dos puntos chicos comparten solo B(0, 0).
Uso: python3 hueco.py
"""
import itertools
from collections import Counter

import rayos as R
import mixto as M
from cobertura import hipotesis


def construir(g, c):
    assert c <= g - 2
    idx = {}
    def pt(a, r):
        return idx.setdefault((a, r), len(idx) + 1)       # el punto 0 es p
    for a in range(3):
        for r in range(g):
            pt(a, r)
    chicos = [3 * g + 1 + a for a in range(c)]
    m = 3 * g + c + 1
    rectas = []
    for a in range(3):
        rectas.append(tuple([0] + [pt(a, r) for r in range(g)]))
    for x in chicos:
        rectas.append((0, x))
    for r in range(g):
        for s in range(g):
            B = [pt(0, r), pt(1, s), pt(2, (r + s) % g)]
            if r == 0 and s == 0:
                B += chicos
            else:
                for a in range(1, c + 1):
                    if s == (a * r) % g and r != 0:
                        B.append(chicos[a - 1])
            rectas.append(tuple(sorted(B)))
    # control: cada par de puntos esta en exactamente una recta
    cuenta = Counter()
    for L in rectas:
        for pq in itertools.combinations(sorted(L), 2):
            cuenta[pq] += 1
    assert len(cuenta) == m * (m - 1) // 2 and set(cuenta.values()) == {1}
    return m, rectas


def construir_doble(g, c, r0=1, s0=None, c2=None):
    """Como construir, con dos rectas largas M1 y M2.

    M1 = B(0,0) con x_1..x_c (pendientes 1..c). M2 = B(r0,s0) con y_1..y_c2 (pendientes c+1..c+c2).
    Cada par (x_a, y_b) queda en un unico bloque, que pasa a tener 5 puntos.
    """
    if c2 is None:
        c2 = c
    assert c + c2 <= g - 2
    if s0 is None:
        s0 = next(s for s in range(g) if all((s - b * r0) % g != 0 for b in range(1, c + c2 + 1)))
    m = 3 * g + c + c2 + 1
    def pt(a, r):
        return 1 + a * g + (r % g)
    xs = [3 * g + 1 + a for a in range(c)]
    ys = [3 * g + 1 + c + b for b in range(c2)]
    rectas = [tuple([0] + [pt(a, r) for r in range(g)]) for a in range(3)]
    rectas += [(0, x) for x in xs + ys]
    for r in range(g):
        for s in range(g):
            B = [pt(0, r), pt(1, s), pt(2, r + s)]
            if (r, s) == (0, 0):
                B += xs
            else:
                for a in range(1, c + 1):
                    if r != 0 and s == (a * r) % g:
                        B.append(xs[a - 1])
            if (r, s) == (r0 % g, s0 % g):
                B += ys
            else:
                for b in range(c + 1, c + c2 + 1):
                    rp = (r - r0) % g
                    if rp != 0 and s == (s0 + b * rp) % g:
                        B.append(ys[b - c - 1])
            rectas.append(tuple(sorted(B)))
    cuenta = Counter()
    for L in rectas:
        for pq in itertools.combinations(sorted(L), 2):
            cuenta[pq] += 1
    assert len(cuenta) == m * (m - 1) // 2 and set(cuenta.values()) == {1}, "no es un espacio lineal"
    return m, rectas


def informe(nombre, m, rectas):
    import forzada as F
    rayos = tuple(sorted((len(L) - 1 for L in rectas if 0 in L), reverse=True))
    exts = tuple(sorted((len(L) for L in rectas if 0 not in L), reverse=True))
    est = {}
    T = R.tablero_rayos(rayos[0], rayos[1:], exts, "comprimido", est)
    B = hipotesis(rayos[0], rayos[1:], exts)[0]
    P1 = M.probar_perfil(rayos, exts, True)
    P2 = M.probar_perfil(rayos, exts, False)
    qs = [q for q in range(1, max(exts) - 2) if F.hipotesis(rayos, exts, q)] if rayos[0] >= max(exts) else []
    desp = est.get("desp_u0", 0) + est.get("desp_reg", 0) + est.get("desp_sal", 0)
    print("%s | %d puntos | (B) %s | pegado L0 maxima %s | pegado L0 exterior %s | forzada, q con hipotesis %s | algoritmo T %s | desperdicio %d de %d | exteriores %s" % (
        nombre, m, B, P1, P2, qs if qs else "ninguno", "termina" if T else "falla", desp, len(exts),
        dict(sorted(Counter(exts).items(), reverse=True))))


if __name__ == "__main__":
    import forzada as F
    print("Una exterior aislada:")
    for g, c in [(7, 4), (11, 7), (13, 8), (13, 9), (17, 11), (17, 12), (17, 13)]:
        m, rectas = construir(g, c)
        informe("g=%d c=%d" % (g, c), m, rectas)
    print("Dos exteriores aisladas:")
    for g, c1, c2 in [(13, 7, 4), (17, 10, 5), (17, 11, 4), (19, 12, 5), (19, 13, 4), (23, 16, 5), (29, 20, 7), (29, 22, 4)]:
        m, rectas = construir_doble(g, c1, c2=c2)
        informe("g=%d c1=%d c2=%d" % (g, c1, c2), m, rectas)
    print("Ideales pegados verificados contra h, para a = 1 y 2:")
    for g, c, sm in [(7, 4, True), (11, 7, False), (13, 8, False), (17, 11, False)]:
        m, rectas = construir(g, c)
        est, det = M.probar(rectas, m, 0, pesos=(1, 2), verifica=True, solo_maxima=sm)
        print("g=%d c=%d | %d puntos | L0 %s | %s (plan, umbral, |L0|, rayo final) = %s" % (
            g, c, m, "maxima" if sm else "exterior", est, det))
    m, rectas = construir_doble(17, 11, c2=4)
    for q in (1, 2):
        print("g=17 c1=11 c2=4 | %d puntos | cadena forzada con q=%d | ideal verificado: %s" % (m, q, F.probar(rectas, m, 0, q)))
