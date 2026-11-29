"""Experimentos dirigidos contra la Conjetura T fuerte. Un proceso de un hilo, con hora de corte.

Uso: python3 trop_exp.py <modo> <semilla> <segundos totales> [segundos por palabra]
modos:
  separa   palabras que separan las copias de un punto pesado (catálogos de 5 a 7 puntos).
  fano     Fano y AG(2,3) con pesos dispares; palabras al azar y por clases.
  reglas   PALOMAR m = 2 y 3, RESTO_FANO con U = 2 y 3; palabras al azar.
  colinas  ascenso sobre palabras: maximiza nodos de búsqueda; para si halla 'no'.
Cada palabra se decide con trop.Buscador (búsqueda completa con plazo).
Estados: si (hallada y verificada), no (búsqueda completa sin pila), limite (sin decidir).
"""
import json
import os
import random
import sys
import time

from trop import Buscador, Geometria, verificar_camino

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia"))
from geom import catalogo  # noqa: E402
from palomar import palomar  # noqa: E402

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def ag23():
    import itertools
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    R = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        R.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return 9, sorted(R)


def palabra_azar(g, a, rng):
    w = [p for p in range(g.m) for _ in range(a[p])]
    for _ in range(1000):
        rng.shuffle(w)
        if len(set(w[:3])) == 3 and not g.colineal(w[:3]):
            return list(w)
    return None


def palabra_separada(g, a, p, rng):
    """Base sin p; después las copias de p repartidas a distancia máxima entre los demás elementos."""
    otros = [q for q in range(g.m) if q != p for _ in range(a[q])]
    for _ in range(1000):
        rng.shuffle(otros)
        if len(set(otros[:3])) == 3 and not g.colineal(otros[:3]):
            break
    else:
        return None
    w = otros[:3]
    resto = otros[3:]
    k = a[p]
    paso = max(1, len(resto) // k)
    out = list(w)
    for i, q in enumerate(resto):
        if i % paso == 0 and k > 0:
            out.append(p)
            k -= 1
        out.append(q)
    out += [p] * k
    return out


def palabra_clases(g, a, orden):
    w = []
    for p in orden:
        w += [p] * a[p]
    # la base: los tres primeros puntos distintos al frente
    b = []
    for p in orden:
        if p not in b:
            b.append(p)
        if len(b) == 3:
            break
    rest = list(w)
    for p in b:
        rest.remove(p)
    return b + rest


def decidir(g, w, seg):
    B = Buscador(g, segundos=seg)
    e, cam = B.buscar(w)
    v = verificar_camino(g, w, cam) if cam else None
    return e, B.nodos, v


def main():
    modo, sem, total = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    seg = float(sys.argv[4]) if len(sys.argv) > 4 else 20.0
    rng = random.Random(sem)
    fin = time.time() + total
    fo = open(os.path.join(AQUI, "registros", "trop_%s_%d.jsonl" % (modo, sem)), "a")
    cuenta = {"si": 0, "no": 0, "limite": 0, "invalida": 0}
    peor = None

    def anotar(nombre, m, R, a, w, e, nodos, v):
        nonlocal peor
        cuenta[e] += 1
        reg = {"caso": nombre, "m": m, "R": R, "a": a, "palabra": w, "estado": e, "nodos": nodos,
               "verificacion": v}
        fo.write(json.dumps(reg) + "\n")
        fo.flush()
        if e == "no":
            print("SIN PILA", json.dumps(reg), flush=True)
        if peor is None or nodos > peor["nodos"]:
            peor = reg

    if modo == "colinas":
        while time.time() < fin:
            m = rng.choice([5, 6, 7])
            R = rng.choice(catalogo(m))
            g = Geometria(m, R)
            a = [rng.choice([1, 1, 2, 3, 4]) for _ in range(m)]
            w = palabra_azar(g, a, rng)
            if w is None:
                continue
            e, nodos, v = decidir(g, w, seg)
            anotar("colinas", m, R, a, w, e, nodos, v)
            for _ in range(40):
                if time.time() > fin or e != "si":
                    break
                w2 = list(w)
                i = rng.randrange(3, len(w2) - 1) if len(w2) > 4 else 3
                j = min(len(w2) - 1, i + rng.randint(1, 3))
                w2[i], w2[j] = w2[j], w2[i]
                e2, n2, v2 = decidir(g, w2, seg)
                if e2 != "si" or n2 >= nodos:
                    w, e, nodos, v = w2, e2, n2, v2
                    anotar("colinas", m, R, a, w, e, nodos, v)
    else:
        while time.time() < fin:
            if modo == "separa":
                m = rng.choice([5, 6, 7])
                R = rng.choice(catalogo(m))
                g = Geometria(m, R)
                a = [rng.randint(1, 2) for _ in range(m)]
                p = rng.randrange(m)
                a[p] = rng.randint(4, 7)
                w = palabra_separada(g, a, p, rng)
                nombre = "separa"
            elif modo == "fano":
                if rng.random() < 0.5:
                    m, R = 7, FANO
                    a = rng.choice([[5, 10, 20, 1, 2, 3, 4], [11, 22, 44, 1, 2, 3, 4],
                                    [16, 14, 11, 9, 10, 6, 5], [8, 1, 1, 1, 1, 1, 6],
                                    [rng.randint(1, 12) for _ in range(7)]])
                    nombre = "fano"
                else:
                    m, R = ag23()
                    a = [rng.choice([1, 1, 2, 3, 6, 9]) for _ in range(9)]
                    nombre = "ag23"
                g = Geometria(m, R)
                if rng.random() < 0.5:
                    orden = list(range(m))
                    rng.shuffle(orden)
                    w = palabra_clases(g, a, orden)
                    if g.colineal(w[:3]):
                        w = palabra_azar(g, a, rng)
                else:
                    w = palabra_azar(g, a, rng)
            elif modo == "reglas":
                t = rng.choice(["palomar2", "palomar3", "fanoU2", "fanoU3"])
                if t.startswith("palomar"):
                    m, R, a, _ = palomar(int(t[-1]))
                else:
                    U = int(t[-1])
                    m, R, a = 7, FANO, [U, 2 * U, 4 * U, 1, 2, 3, 4]
                g = Geometria(m, R)
                w = palabra_azar(g, a, rng)
                nombre = t
            else:
                raise ValueError(modo)
            if w is None:
                continue
            e, nodos, v = decidir(g, w, seg)
            anotar(nombre, m, R, a, w, e, nodos, v)
    res = {"resumen": True, "modo": modo, "semilla": sem, "cuenta": cuenta,
           "mas_dura": {k: peor[k] for k in ("caso", "m", "a", "palabra", "estado", "nodos")} if peor else None}
    fo.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
