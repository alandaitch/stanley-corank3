"""Experimento 2: regla de muescas sobre D' (p en una recta maxima).

Modo cat m: compara la busqueda de muescas con el control exacto de (C1) y seccion, y verifica
  T^(a-1) contra el conteo de bases (a = 1..5).
Modo grandes: planos, Steiner, redes, grillas. Verifica T^(a-1) contra la formula de rectas.
"""
import itertools
import random
import sys
import time
from collections import Counter
from base import (filas_dprima, ideal_pila, hilb, rango2, camino, prueba, verificar, rayos, caminos,
                  inflar, RAIZ)
import geom
from muescas import buscar, palabra, hilb_rapido, h_formula
sys.path.insert(0, RAIZ + "/avances-2026-11-29/rayos")
import grandes as GR  # noqa: E402


def todas_rectas(m, big):
    cov = set()
    for L in big:
        cov.update(itertools.combinations(sorted(L), 2))
    return [tuple(L) for L in big] + [pq for pq in itertools.combinations(range(m), 2) if pq not in cov]


def rayos_de(m, rectas, p):
    return sorted((len(L) - 1 for L in rectas if p in L), reverse=True)


def modo_cat(m):
    cat = geom.catalogo(m)
    c = Counter()
    for gi, big in enumerate(cat):
        rows = filas_dprima(m, big)
        G = ideal_pila(rows)
        T = [x for x in G if sum(x) == m - 3]
        K = max([len(L) for L in big], default=2)
        for p in range(m):
            ry = rayos(m, big, p)
            if (K - 1) not in ry:
                continue
            c["p en recta maxima"] += 1
            r = buscar(rows, ry)
            hc = rango2(ry)
            exacto = any(prueba(camino(w, 2), G, T, hc) for w in caminos(G, 2))
            c["camino_xy exacto"] += exacto
            if isinstance(r, list):
                c["muescas"] += 1
                P = camino(palabra(rows, r), 2)
                if not prueba(P, G, T, hc):
                    c["MUESCAS SIN C1/SECCION"] += 1
                if not verificar(P, T, m, big, p):
                    c["MUESCAS FALLA VERIFICACION"] += 1
            elif exacto:
                c["exacto sin muescas"] += 1
                print("  exacto sin muescas:", gi, p, ry, rows)
    print("m", m, dict(c), flush=True)


def espacios(rng):
    for q in (2, 3, 4, 5, 7):
        yield "PG(2,%d)" % q, GR.plano_proyectivo(q)
    for q in (3, 4, 5, 7):
        for inf in sorted(set([0, 1, 2, q // 2, q, q + 1])):
            yield "AG(2,%d)+%d inf" % (q, inf), GR.plano_afin(q, inf)
    for q in (5, 7):
        for cl in (2, 3, 4):
            yield "red q=%d clases=%d" % (q, cl), GR.red(rng, q, cl)
    # grillas a x b dentro de PG(2,q) con puntos del infinito
    for q, a, b in ((5, 4, 5), (7, 5, 7), (7, 6, 6), (7, 7, 7), (7, 4, 7)):
        mm, R = GR.plano_proyectivo(q)
        pts = [x * q + y for x in range(a) for y in range(b)]
        for inf in ([], [q * q], [q * q, q * q + q], [q * q, q * q + 1, q * q + q]):
            yield "grilla %dx%d en PG(2,%d) +%d inf" % (a, b, q, len(inf)), GR.restringir(R, pts + inf)
    # Steiner
    for v, base in ((13, [(0, 1, 4), (0, 2, 7)]), (19, [(0, 1, 4), (0, 2, 9), (0, 5, 11)])):
        bl = set()
        for B in base:
            for s in range(v):
                bl.add(tuple(sorted((x + s) % v for x in B)))
        pares = Counter(pq for B in bl for pq in itertools.combinations(B, 2))
        if len(pares) == v * (v - 1) // 2 and max(pares.values()) == 1:
            yield "STS(%d)" % v, (v, sorted(bl))
        else:
            print("  base de STS(%d) invalida" % v)
    for n in (12, 16, 20, 25):
        for _ in range(3):
            yield "azar n=%d" % n, GR.azar_lineal(rng, n, smax=6)


def modo_grandes(i0=0, i1=10**9, amax=5, verificar_hasta=60):
    rng = random.Random(7)
    tot = Counter()
    for idx, (nombre, (m, R)) in enumerate(espacios(rng)):
        if not (i0 <= idx < i1):
            continue
        big = [L for L in R if len(L) >= 3]
        rectas = todas_rectas(m, big)
        if not GR.no_colineal(m, rectas):
            continue
        t0 = time.time()
        rows = filas_dprima(m, big)
        if rows is None:
            print(nombre, "D' no termina", flush=True)
            continue
        K = max([len(L) for L in big], default=2)
        perf = {}
        for p in range(m):
            ry = tuple(rayos_de(m, rectas, p))
            perf.setdefault(ry, p)
        res = Counter()
        for ry, p in perf.items():
            rws = rows
            if (K - 1) not in ry:
                r = None
            else:
                r = buscar(rws, list(ry))
            if not isinstance(r, list):
                # regla B: pila real fina con recta final por p (limite de nodos)
                from regla import pila_real
                g = geom.Geo(m, big, [1] * m)
                for L in sorted([tuple(sorted(L)) for L in g.lines if p in L], key=len, reverse=True)[:2]:
                    rb = pila_real(g, p, L, "B", limite=3000)
                    if rb is not None:
                        rws, r = rb
                        break
                if isinstance(r, list):
                    res["regla B"] += 1
            if not isinstance(r, list):
                res["sin muescas" if r is None else "limite"] += 1
                print("   ", nombre, "p", p, "rayos", ry, "->", r, flush=True)
                continue
            res["con regla"] += 1
            if m <= verificar_hasta:
                G = ideal_pila(rws)
                T = [x for x in G if sum(x) == m - 3]
                P = camino(palabra(rws, r), 2)
                ok = True
                for a in range(1, amax + 1):
                    pes = [1] * m
                    pes[p] = a
                    if hilb_rapido(inflar(P, T, a - 1)) != h_formula(m, rectas, pes):
                        ok = False
                res["verificado" if ok else "FALLA"] += 1
        for kk, v in res.items():
            tot[kk] += v
        print(nombre, "n", m, "K", K, "perfiles", len(perf), dict(res), "seg", round(time.time() - t0, 1), flush=True)
    print("TOTAL", dict(tot))


if __name__ == "__main__":
    if sys.argv[1] == "cat":
        for m in sys.argv[2:]:
            modo_cat(int(m))
    else:
        modo_grandes(int(sys.argv[2]), int(sys.argv[3]))
