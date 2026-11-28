"""Lema T: construccion de los dos ordenes de una transicion aislada.

Rectas de 3 puntos como maximo. q tiene peso maximo en el piso inferior.
Uso: python3 transicion.py pruebas semilla
"""
import random
import sys

from bloques import cortes, orden_r1, pisos_de_orden
from nucleo import MODOS, ag23, azar_triples, fano, pesos, rango3, sts13, sts15, sts19


def ordenes_lema_T(a, inf, sup, q):
    """Devuelve (orden inferior, orden superior) segun la prueba del Lema T."""
    G = [b for b in inf if q in b][0]
    x0 = [x for x in G if x != q]
    par_inf, par_sup = {}, {}
    for b in inf:
        if len(b) == 2 and q not in b:
            par_inf[b[0]], par_inf[b[1]] = b[1], b[0]
    for b in sup:
        if len(b) == 2:
            par_sup[b[0]], par_sup[b[1]] = b[1], b[0]
    puntos = sorted(x for b in sup for x in b)
    visto = set(x0)
    orden = list(x0)
    ciclos = []  # (y_1, ..., y_2c) de cada ciclo
    for v in puntos:
        if v in visto:
            continue
        # componente de v: recorrer hasta una punta
        comp = [v]
        visto_c = {v}
        # extender en un sentido alternando emparejamientos
        def extender(inicio, primero):
            cam = []
            x, usa = inicio, primero
            while True:
                y = (par_inf if usa == "inf" else par_sup).get(x)
                if y is None or y in visto_c:
                    return cam, y is not None and y in visto_c and y != x
                cam.append(y)
                visto_c.add(y)
                x, usa = y, ("sup" if usa == "inf" else "inf")
        der, cierra = extender(v, "inf")
        if cierra and len(der) >= 1 and par_sup.get(der[-1]) == v:
            ciclo = [v] + der
            # rotar: y_1 de peso minimo, con {y_1, y_2} par inferior
            i = min(range(len(ciclo)), key=lambda t: (a[ciclo[t]], t))
            y1 = ciclo[i]
            y2 = par_inf[y1]
            sec = [y1, y2]
            while len(sec) < len(ciclo):
                nxt = par_sup[sec[-1]] if len(sec) % 2 == 0 else par_inf[sec[-1]]
                sec.append(nxt)
            ciclos.append(sec)
            orden += sec
            visto.update(sec)
            continue
        izq, _ = extender(v, "sup")
        camino = izq[::-1] + [v] + der
        orden += camino
        visto.update(camino)
    pos = {x: i for i, x in enumerate(orden)}
    o_inf = [G] + sorted((b for b in inf if b != G), key=lambda b: min(pos[x] for x in b))
    clave = {}
    for b in sup:
        clave[b] = min(pos[x] for x in b)
    for sec in ciclos:
        ultimo = tuple(sorted((sec[-1], sec[0])))
        clave[ultimo] = pos[sec[-1]]
    o_sup = sorted(sup, key=lambda b: clave[b])
    return o_inf, o_sup


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = [fano(), ag23(), sts13(), sts15(), sts19()]
    transiciones = ciclos = 0
    for i in range(pruebas):
        if i % 2:
            m, R = rng.choice(base)
        else:
            m, R = azar_triples(rng.randint(7, 18), rng)
            if not rango3(m, R):
                continue
        a = pesos(m, rng, rng.choice(MODOS))
        p = rng.randrange(m)
        pisos = pisos_de_orden(m, R, orden_r1(m, R, a, p))
        for s in range(len(pisos) - 1):
            q = pisos[s + 1][0]
            o_inf, o_sup = ordenes_lema_T(a, pisos[s][1], pisos[s + 1][1], q)
            ci, cs = cortes(a, o_inf), cortes(a, o_sup)
            assert all(any(lp <= l <= lp + a[q] for l in ci) for lp in cs), (m, R, a, p, s, o_inf, o_sup)
            transiciones += 1
    print("transiciones aisladas anidadas por la construccion del Lema T:", transiciones)


if __name__ == "__main__":
    main()
