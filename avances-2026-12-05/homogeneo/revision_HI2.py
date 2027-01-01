#!/usr/bin/env python3
"""Controles propios de la revision de prueba_HI2_INFORME.md.
Uso: python3 revision_HI2.py <seccion> [semilla] [cantidad]
Secciones: d, a, b, c, extras
No lee ni importa ningun prueba_HI2_*.py."""
import sys
import time
import random
import itertools
from revision_HI2_lib import *


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------------------
# (d) contraejemplo de la version para grafos: fuerza bruta completa
# ---------------------------------------------------------------------------
COLORES = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2), (4, 5)],
           [(0, 4), (3, 5)], [(0, 5), (3, 4)]]


def graph_solutions(colors, nv):
    """Fuerza bruta: todos los sigma de vertices por todos los omega de colores.
    T_s = colores de las aristas existentes (sigma_s, sigma_t), t > s.
    Condicion: para todo segmento inicial P de omega y s = 1..nv-1,
    |T_s cap P| - |T_{s+1} cap P| en {0,1}, con T_nv vacio.
    Devuelve (cantidad de pares (sigma, omega) validos, primer par o None)."""
    col = {}
    for c, edges in enumerate(colors):
        for (i, j) in edges:
            col[(i, j)] = c
            col[(j, i)] = c
    nc = len(colors)
    total = 0
    first = None
    nsig = 0
    for sigma in itertools.permutations(range(nv)):
        nsig += 1
        T = []
        for s in range(nv):
            T.append(set(col[(sigma[s], sigma[t])] for t in range(s + 1, nv)
                         if (sigma[s], sigma[t]) in col))
        T.append(set())
        for omega in itertools.permutations(range(nc)):
            P = set()
            ok = True
            for c in omega:
                P.add(c)
                for s in range(nv):
                    d = len(T[s] & P) - len(T[s + 1] & P)
                    if d not in (0, 1):
                        ok = False
                        break
                if not ok:
                    break
            # el segmento inicial vacio da 0 siempre
            if ok:
                total += 1
                if first is None:
                    first = (sigma, omega)
    return total, first, nsig


def orbit_size(colors, nv):
    base = frozenset(frozenset(frozenset(e) for e in cl) for cl in colors)
    orb = set()
    for perm in itertools.permutations(range(nv)):
        img = frozenset(frozenset(frozenset((perm[i], perm[j])) for (i, j) in cl) for cl in colors)
        orb.add(img)
    return len(orb)


def seccion_d():
    log("== (d) contraejemplo de la version para grafos, fuerza bruta completa ==")
    nv = 6
    alle = set(frozenset(e) for cl in COLORES for e in cl)
    faltan = sorted(tuple(sorted(e)) for e in
                    set(frozenset(p) for p in itertools.combinations(range(nv), 2)) - alle)
    log("aristas presentes:", len(alle), " faltan:", faltan)
    # coloreo propio
    for cl in COLORES:
        vs = [v for e in cl for v in e]
        assert len(vs) == len(set(vs))
    t = time.time()
    total, first, nsig = graph_solutions(COLORES, nv)
    log("sigma recorridos:", nsig, " omega por sigma: 120 -> pares (sigma, omega):", nsig * 120)
    log("pares (sigma, omega) que cumplen la condicion:", total)
    log("tiempo %.1f s" % (time.time() - t))
    log("tamano de la orbita bajo S_6 (colores sin nombre):", orbit_size(COLORES, nv))
    # controles positivos: el checker no rechaza todo
    log("-- control positivo 1: agregar cada arista faltante con un color propio")
    for e in faltan:
        cols = [list(cl) for cl in COLORES] + [[e]]
        tot, fr, _ = graph_solutions(cols, nv)
        log("  + arista", e, "-> pares validos:", tot)
    log("-- control positivo 2: un grafo chico (camino 0-1-2 con colores distintos)")
    tot, fr, _ = graph_solutions([[(0, 1)], [(1, 2)]], 3)
    log("  pares validos:", tot)
    log("-- control positivo 3: el mismo grafo con las 4 aristas faltantes, cada una con color propio")
    cols = [list(cl) for cl in COLORES] + [[e] for e in faltan]
    # 9 colores: 9! = 362880 omegas por sigma; se usa el proceso de particulas (serves_def) en su lugar
    # patron completo con privados: los pares inexistentes pasan a ser lugares privados
    places = [[tuple(e) for e in cl] for cl in cols]
    nsv = 0
    for sigma in itertools.permutations(range(nv)):
        Sl = stage_sets(places, sigma)
        if serves_lemma(Sl, nv):
            nsv += 1
    log("  sigma (de 720) que sirven para el patron completado con privados:", nsv)
    # lo mismo, verificando algunos por definicion
    log("-- control del lema R en este patron: criterio del lema contra definicion en 40 sigma al azar")
    rng = random.Random(7)
    desac = 0
    for _ in range(40):
        sigma = list(range(nv))
        rng.shuffle(sigma)
        Sl = stage_sets(places, sigma)
        if serves_lemma(Sl, nv) != serves_def(Sl, nv):
            desac += 1
    log("  desacuerdos:", desac)
    # patron de 4 puntos tipo Fano dentro de 6 puntos: sigma invalidos
    log("-- cuadrangulo tipo Fano con 6 puntos y todo lo demas privado (afirmacion de la seccion 4.4)")
    fano = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
    have = set(p for pl in fano for p in pl)
    pl = [list(x) for x in fano]
    for i in range(6):
        for j in range(i + 1, 6):
            if (i, j) not in have:
                pl.append([(i, j)])
    bad = 0
    bad_def = 0
    for sigma in itertools.permutations(range(6)):
        Sl = stage_sets(pl, sigma)
        if not serves_lemma(Sl, 6):
            bad += 1
    log("  sigma que NO sirven (criterio del lema):", bad, "de 720")
    rng = random.Random(11)
    dis = 0
    for _ in range(120):
        sigma = list(range(6))
        rng.shuffle(sigma)
        Sl = stage_sets(pl, sigma)
        if serves_lemma(Sl, 6) != serves_def(Sl, 6):
            dis += 1
    log("  control por definicion en 120 sigma al azar: desacuerdos", dis)


# ---------------------------------------------------------------------------
# (a) Lema R
# ---------------------------------------------------------------------------
def seccion_a(seed, total):
    log("== (a) Lema R: definicion (busqueda completa de omega) contra proceso libre ==")
    rng = random.Random(seed)
    plan = {4: 0.10, 5: 0.20, 6: 0.35, 7: 0.35}
    stats = {}
    desac = 0
    t0 = time.time()
    n = 0
    for k, frac in plan.items():
        cnt = int(total * frac)
        for _ in range(cnt):
            places = random_pattern(k, rng)
            sigma = list(range(k))
            rng.shuffle(sigma)
            Sl = stage_sets(places, sigma)
            d = serves_def(Sl, k)
            l = serves_lemma(Sl, k)
            nm = len(merged_family(Sl))
            key = (k, d, l)
            st = stats.setdefault(k, {'casos': 0, 'sirve': 0, 'no_sirve': 0, 'desac': 0,
                                      'sin_fusion': 0, 'con_fusion_y_sirve': 0})
            st['casos'] += 1
            if d:
                st['sirve'] += 1
            else:
                st['no_sirve'] += 1
            if nm == 0:
                st['sin_fusion'] += 1
            elif d:
                st['con_fusion_y_sirve'] += 1
            if d != l:
                st['desac'] += 1
                desac += 1
                if desac <= 5:
                    log("DESACUERDO", k, places, sigma, d, l)
            n += 1
            if n % 5000 == 0:
                log("  ... %d casos, %.0f s" % (n, time.time() - t0))
    log("semilla", seed)
    for k in sorted(stats):
        log("k=%d: %s" % (k, stats[k]))
    log("TOTAL casos:", n, " desacuerdos:", desac)


# ---------------------------------------------------------------------------
# (b) Teorema U1 (y U1+)
# ---------------------------------------------------------------------------
def seccion_b(seed, objetivo):
    log("== (b) Teorema U1 sobre patrones (hipotesis: finales de tramo distintos) ==")
    rng = random.Random(seed)
    t0 = time.time()
    hits = 0
    tried = 0
    stat = {'definicion_ok': 0, 'definicion_falla': 0, 'lema_ok': 0, 'cert_ok': 0,
            'con_fusion': 0, 'con_2_o_mas_fusionados': 0, 'con_tramo_largo': 0}
    por_k = {}
    ks = [4, 5, 6, 7]
    while hits < objetivo:
        tried += 1
        k = ks[tried % 4]
        places = random_pattern(k, rng, pnew=rng.choice([0.4, 0.6, 0.8, 0.9]))
        sigma = list(range(k))
        rng.shuffle(sigma)
        Sl = stage_sets(places, sigma)
        fam = merged_family(Sl)
        if not hypothesis_U1(fam):
            continue
        hits += 1
        por_k[k] = por_k.get(k, 0) + 1
        if fam:
            stat['con_fusion'] += 1
        if len(fam) >= 2:
            stat['con_2_o_mas_fusionados'] += 1
        if any(q > p for S in fam for (p, q) in tramos(S)):
            stat['con_tramo_largo'] += 1
        d = serves_def(Sl, k)
        stat['definicion_ok' if d else 'definicion_falla'] += 1
        if serves_lemma(Sl, k):
            stat['lema_ok'] += 1
        c = certify(Sl, k)
        if c:
            stat['cert_ok'] += 1
        if not d:
            log("CONTRAEJEMPLO a U1", places, sigma)
    log("intentos:", tried, " casos que cumplen la hipotesis:", hits, " por k:", por_k)
    log(stat)
    log("tiempo %.0f s" % (time.time() - t0))

    log("== (b2) Teorema U1 sobre familias abstractas de subconjuntos (sin patron) ==")
    rng = random.Random(seed + 1)
    ok = 0
    bad = 0
    n_tot = 0
    largos = 0
    while n_tot < 20000:
        n = rng.randint(1, 11)
        m = rng.randint(1, 9)
        fam = []
        for _ in range(m):
            sz = rng.randint(1, min(n, 5))
            S = tuple(sorted(rng.sample(range(1, n + 1), sz)))
            fam.append(S)
        if not hypothesis_U1(fam):
            continue
        n_tot += 1
        if any(q > p for S in fam for (p, q) in tramos(S)):
            largos += 1
        if fires(fam, n):
            ok += 1
        else:
            bad += 1
            if bad <= 5:
                log("CONTRAEJEMPLO a U1 (familia)", n, fam)
    log("familias que cumplen U1:", n_tot, " se disparan:", ok, " no se disparan:", bad,
        " con algun tramo de largo >=2:", largos)

    log("== (b3) Teorema U1+ (corrimientos), sobre patrones ==")
    rng = random.Random(seed + 2)
    hits = 0
    tried = 0
    st = {'U1+_no_U1': 0, 'sirve_def': 0, 'no_sirve_def': 0, 'hall_vs_greedy_vs_matching_desac': 0,
          'U1+_falso_pero_sirve': 0, 'U1+_falso': 0}
    while hits < 5000:
        tried += 1
        k = [4, 5, 6, 7][tried % 4]
        places = random_pattern(k, rng, pnew=rng.choice([0.2, 0.35, 0.5, 0.7]))
        sigma = list(range(k))
        rng.shuffle(sigma)
        Sl = stage_sets(places, sigma)
        fam = merged_family(Sl)
        iv = lim_intervals(fam, k - 1)
        g = assign_distinct_greedy(iv)
        h = assign_distinct_hall(iv)
        mt = assign_distinct_matching(iv)
        if not (g == h == mt):
            st['hall_vs_greedy_vs_matching_desac'] += 1
        if not g:
            st['U1+_falso'] += 1
            if serves_def(Sl, k):
                st['U1+_falso_pero_sirve'] += 1
            continue
        hits += 1
        if not hypothesis_U1(fam):
            st['U1+_no_U1'] += 1
        if serves_def(Sl, k):
            st['sirve_def'] += 1
        else:
            st['no_sirve_def'] += 1
            log("CONTRAEJEMPLO a U1+", places, sigma)
    log("intentos:", tried, " casos que cumplen U1+:", hits)
    log(st)
    log("tiempo total %.0f s" % (time.time() - t0))


# ---------------------------------------------------------------------------
# (c) Corolario B
# ---------------------------------------------------------------------------
def seccion_c(seed, objetivo):
    log("== (c) Corolario B: bosque de pares fusionados, sigma 'hijos antes que padres' ==")
    rng = random.Random(seed)
    t0 = time.time()
    n = 0
    st = {'cert_ok': 0, 'cert_falla': 0, 'def_ok': 0, 'def_falla': 0, 'def_probados': 0,
          'con_fusion': 0, 'grado_max_>=3': 0, 'neg_inverso_falla': 0, 'neg_inverso_probados': 0,
          'neg_azar_falla': 0, 'neg_azar_probados': 0}
    por_k = {}
    while n < objetivo:
        k = 5 + (n % 5)
        places = forest_pattern(k, rng)
        edges = merged_graph_edges(places)
        if not is_forest(k, edges):
            raise SystemExit("generador roto: no es bosque")
        mode = 'random' if rng.random() < 0.7 else 'post'
        sigma, parent = children_first_order(k, edges, rng, mode)
        assert sorted(sigma) == list(range(k))
        pos = {v: i for i, v in enumerate(sigma)}
        for v, p in parent.items():
            if p is not None:
                assert pos[v] < pos[p]
        Sl = stage_sets(places, sigma)
        n += 1
        por_k[k] = por_k.get(k, 0) + 1
        if edges:
            st['con_fusion'] += 1
        deg = {}
        for (i, j) in edges:
            deg[i] = deg.get(i, 0) + 1
            deg[j] = deg.get(j, 0) + 1
        if deg and max(deg.values()) >= 3:
            st['grado_max_>=3'] += 1
        c = certify(Sl, k)
        st['cert_ok' if c else 'cert_falla'] += 1
        if not c:
            log("FALLA B (certificado)", places, sigma)
        if k <= 7:
            st['def_probados'] += 1
            d = serves_def(Sl, k)
            st['def_ok' if d else 'def_falla'] += 1
            if not d:
                log("FALLA B (definicion)", places, sigma)
        # controles negativos
        if edges:
            inv = sigma[::-1]
            Sl2 = stage_sets(places, inv)
            st['neg_inverso_probados'] += 1
            if not serves_lemma(Sl2, k):
                st['neg_inverso_falla'] += 1
            sg = list(range(k))
            rng.shuffle(sg)
            Sl3 = stage_sets(places, sg)
            st['neg_azar_probados'] += 1
            if not serves_lemma(Sl3, k):
                st['neg_azar_falla'] += 1
        if n % 1000 == 0:
            log("  ... %d, %.0f s" % (n, time.time() - t0))
    log("patrones:", n, " por k:", por_k)
    log(st)
    log("tiempo %.0f s" % (time.time() - t0))


if __name__ == '__main__':
    sec = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    cant = int(sys.argv[3]) if len(sys.argv) > 3 else None
    if sec == 'd':
        seccion_d()
    elif sec == 'a':
        seccion_a(seed, cant or 30000)
    elif sec == 'b':
        seccion_b(seed, cant or 8000)
    elif sec == 'c':
        seccion_c(seed, cant or 4000)
    else:
        raise SystemExit("seccion desconocida")
