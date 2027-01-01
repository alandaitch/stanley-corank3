"""Lema 5 de INDUCCION.md por cómputo propio. No usa código de segmentos/.

El vector es v5 = (10, 9, 7, 17, 0, 0): Q = {0..9}, T = {0..8}, 7 rectas (3,1),
17 rectas (2,2) y ninguna (2,1) ni (1,2).

Una configuración con v5 da una estructura de rectas mixtas: 7 ternas de Q con un punto
de T y 17 pares de Q con un par de T. Dos rectas comparten a lo sumo un punto. Es decir,
cada par de puntos está en a lo sumo una de esas rectas. Al revés, si la estructura
existe, los pares libres se completan con rectas de dos puntos. Eso da un espacio lineal
con vector v5. Así la estructura existe si y solo si alguna configuración tiene v5.

Modos:
  python3 lema5_propio.py grados
      Fuerza bruta sobre multiconjuntos. Grados en T: pares (c_t, h_t) con 2c + 3h <= 10
      y c <= 8, de suma (34, 7). Grados en Q: pares (d_q, e_q) con 2d + e <= 9 y
      d + 2e <= 9, de suma (34, 21). Calcula h3max(10, 9, 17, 0) de dos modos.
  python3 lema5_propio.py sat CASO [k] [tope_s]
      Codificación z3 propia para v5. CASO es A, B o todo. Con A o B fija los grados en
      T y las rectas del punto 0 de T, que es lleno (ver opciones_t0). Con k = - recorre
      todas las opciones; con un número corre solo esa opción; con k = sin fija solo
      los grados. Con todo no fija nada.
  python3 lema5_propio.py control semilla cantidad [tope_s]
      Controles positivos: estructuras al azar con n = 10 y m = 9, con y sin un punto
      lleno. La misma codificación debe hallar una estructura con su vector: sin fijar
      grados, con sus grados en T y, si hay punto lleno, en alguna opción de opciones_t0.
      Un verificador aparte controla cada solución.
  python3 lema5_propio.py vecinos [tope_s]
      La codificación con vectores vecinos de v5, sin fijar grados. Solo informa.

La variable de entorno MOTOR elige el solver de z3: fd (QF_FD, por defecto) o smt.
"""
import os
import random
import sys
import time
from collections import Counter
from itertools import combinations, combinations_with_replacement

import z3

import nucleo as nu

NQ, NT = 10, 9
Q = list(range(NQ))
T = list(range(NT))
PQ = list(combinations(Q, 2))      # 45 pares de Q
PT = list(combinations(T, 2))      # 36 pares de T
TQ = list(combinations(Q, 3))      # 120 ternas de Q

# 'fd': z3.SolverFor('QF_FD'), con el núcleo SAT y cardinalidades nativas.
# 'smt': z3.Solver() por defecto.
MOTOR = os.environ.get('MOTOR', 'fd')

CASOS = {
    # (c_t, h_t) para t = 0..8; el punto 0 es lleno en los dos casos
    'A': [(5, 0)] * 6 + [(2, 2)] * 2 + [(0, 3)],
    'B': [(5, 0)] * 5 + [(2, 2)] * 3 + [(3, 1)],
}


# ------------------------------------------------------------------ grados

def multiconjuntos(ops, k, s1, s2, desde=0):
    """Multiconjuntos de k pares de ops (en orden de ops) con suma (s1, s2). Recorrido completo
    con poda por las sumas que faltan."""
    if k == 0:
        return [()] if s1 == 0 and s2 == 0 else []
    m1 = max(a for a, _ in ops)
    m2 = max(b for _, b in ops)
    if s1 < 0 or s2 < 0 or s1 > m1 * k or s2 > m2 * k:
        return []
    out = []
    for i in range(desde, len(ops)):
        a, b = ops[i]
        for resto in multiconjuntos(ops, k - 1, s1 - a, s2 - b, i):
            out.append((ops[i],) + resto)
    return out


def grados():
    t0 = time.time()
    ops_t = [(c, h) for c in range(0, 9) for h in range(0, 4) if 2 * c + 3 * h <= 10]
    sol_t = multiconjuntos(ops_t, NT, 34, 7)
    bruto = [ms for ms in combinations_with_replacement(ops_t, NT)
             if sum(c for c, _ in ms) == 34 and sum(h for _, h in ms) == 7]
    assert sorted(sol_t) == sorted(bruto), 'los dos recorridos difieren'
    print(f'grados en T: {len(ops_t)} pares (c, h) posibles por punto; '
          f'{len(sol_t)} multiconjuntos de suma (34, 7)', flush=True)
    for ms in sol_t:
        print('  ', dict(sorted(Counter(ms).items(), reverse=True)), flush=True)
    casos = sorted(tuple(sorted(x, reverse=True)) for x in CASOS.values())
    assert sorted(tuple(sorted(ms, reverse=True)) for ms in sol_t) == casos, 'no son los casos A y B'
    print('   son los casos A y B', flush=True)
    ops_q = [(d, e) for d in range(0, 10) for e in range(0, 10) if 2 * d + e <= 9 and d + 2 * e <= 9]
    sol_q = multiconjuntos(ops_q, NQ, 34, 21)
    print(f'grados en Q: {len(ops_q)} pares (d, e) posibles por punto; '
          f'{len(sol_q)} multiconjuntos de suma (34, 21)', flush=True)
    for ms in sol_q:
        print('  ', dict(sorted(Counter(ms).items(), reverse=True)), flush=True)
    a = nu.h3max_dp(10, 9, 17, 0)
    # Con V = 0 todo v_t vale 0. Fuerza bruta sobre multiconjuntos de nueve c_t en 0..5.
    b = max(sum((10 - 2 * c) // 3 for c in ms)
            for ms in combinations_with_replacement(range(6), NT) if sum(ms) == 34)
    print(f'h3max(10, 9, 17, 0): {a} por programación dinámica, {b} por fuerza bruta', flush=True)
    top = [ms for ms in combinations_with_replacement(range(6), NT)
           if sum(ms) == 34 and sum((10 - 2 * c) // 3 for c in ms) >= 7]
    print(f'multiconjuntos de nueve c_t en 0..5, de suma 34, con suma de floor((10 - 2c)/3) >= 7: '
          f'{len(top)}: {[dict(sorted(Counter(ms).items(), reverse=True)) for ms in top]}', flush=True)
    print(f'v5 en mi región: {nu.en_region((10, 9, 7, 17, 0, 0))}; '
          f'(10, 9, 8, 17, 0, 0) en mi región: {nu.en_region((10, 9, 8, 17, 0, 0))} '
          f'({time.time() - t0:.1f} s)', flush=True)


# ------------------------------------------------------------------ simetrías

def opciones_t0(g):
    """Rectas del punto 0 de T, lleno: g[0] = (5, 0). Sin pérdida de generalidad:
    1. Reetiquetamos T dentro de cada clase de grados (c, h), sin mover el punto 0.
       Así los compañeros del punto 0 en cada clase son los primeros de la clase.
    2. Reetiquetamos Q. Sus cinco rectas (2,2) parten Q en cinco pares. Pasan a ser
       {0,1}, {2,3}, ..., {8,9}, ordenados por el compañero en T.
    Devuelve la lista de opciones: cada una es la lista de los cinco compañeros, en orden."""
    assert g[0] == (5, 0)
    clases = {}
    for t in range(1, NT):
        if g[t][0] > 0:
            clases.setdefault(g[t], []).append(t)
    grupos = list(clases.values())
    out = []

    def rec(i, faltan, elegidos):
        if i == len(grupos):
            if faltan == 0:
                out.append(sorted(elegidos))
            return
        for k in range(0, min(faltan, len(grupos[i])) + 1):
            rec(i + 1, faltan - k, elegidos + grupos[i][:k])
    rec(0, 5, [])
    return out


# ------------------------------------------------------------------ codificación

def codificar(H3, C, grados_t=None, comp0=None, tope_s=None):
    """Variables: y[P, R] = la recta P ∪ R es (2,2); z[X, t] = la recta X ∪ {t} es (3,1).
    Holguras: f[q, t], g[P] y k[R] = el par no está en ninguna de esas rectas.
    Restricciones: cada par de puntos está en una recta o tiene su holgura, y no ambas;
    totales C y H3. Con grados_t, los grados (c_t, h_t) de cada punto de T. Con comp0,
    las cinco rectas del punto 0 de T: los pares {2i, 2i+1} de Q con el compañero comp0[i].
    Agrega identidades de conteo que siguen de las anteriores. Ayudan a propagar."""
    s = z3.SolverFor('QF_FD') if MOTOR == 'fd' else z3.Solver()
    if tope_s:
        s.set('timeout', int(tope_s * 1000))
    y = {(P, R): z3.Bool(f'y_{P[0]}{P[1]}_{R[0]}{R[1]}') for P in PQ for R in PT}
    z = {(X, t): z3.Bool(f'z_{X[0]}{X[1]}{X[2]}_{t}') for X in TQ for t in T}
    f = {(q, t): z3.Bool(f'f_{q}_{t}') for q in Q for t in T}
    g = {P: z3.Bool(f'g_{P[0]}{P[1]}') for P in PQ}
    k = {R: z3.Bool(f'k_{R[0]}{R[1]}') for R in PT}
    uno = lambda lits: z3.PbEq([(v, 1) for v in lits], 1)
    # cada par de Q: en una sola recta o libre
    for P in PQ:
        s.add(uno([y[P, R] for R in PT] + [z[X, t] for X in TQ if set(P) <= set(X) for t in T] + [g[P]]))
    # cada par (q, t): en una sola recta o libre
    for q in Q:
        for t in T:
            s.add(uno([y[P, R] for P in PQ if q in P for R in PT if t in R] +
                      [z[X, t] for X in TQ if q in X] + [f[q, t]]))
    # cada par de T: en una sola recta (2,2) o libre
    for R in PT:
        s.add(uno([y[P, R] for P in PQ] + [k[R]]))
    s.add(z3.PbEq([(v, 1) for v in y.values()], C))
    s.add(z3.PbEq([(v, 1) for v in z.values()], H3))
    # Identidades de conteo. Cada recta (2,2) cubre 4 pares (q, t), 1 par de Q y 1 de T.
    # Cada recta (3,1) cubre 3 pares (q, t) y 3 pares de Q.
    s.add(z3.PbEq([(v, 1) for v in f.values()], NQ * NT - 4 * C - 3 * H3))
    s.add(z3.PbEq([(v, 1) for v in g.values()], len(PQ) - C - 3 * H3))
    s.add(z3.PbEq([(v, 1) for v in k.values()], len(PT) - C))
    for q in Q:
        d = [y[P, R] for P in PQ if q in P for R in PT]
        e = [z[X, t] for X in TQ if q in X for t in T]
        # pares (q, t): 2d + e + libres = 9; pares de Q por q: d + 2e + libres = 9
        s.add(z3.PbEq([(v, 2) for v in d] + [(v, 1) for v in e] + [(f[q, t], 1) for t in T], NT))
        s.add(z3.PbEq([(v, 1) for v in d] + [(v, 2) for v in e] + [(g[P], 1) for P in PQ if q in P], NQ - 1))
    for t in T:
        c = [y[P, R] for P in PQ for R in PT if t in R]
        h = [z[X, t] for X in TQ]
        # pares (q, t): 2c + 3h + libres = 10; pares de T por t: c + libres = 8
        s.add(z3.PbEq([(v, 2) for v in c] + [(v, 3) for v in h] + [(f[q, t], 1) for q in Q], NQ))
        s.add(z3.PbEq([(v, 1) for v in c] + [(k[R], 1) for R in PT if t in R], NT - 1))
        if grados_t is not None:
            ct, ht = grados_t[t]
            s.add(z3.PbEq([(v, 1) for v in c], ct))
            s.add(z3.PbEq([(v, 1) for v in h], ht))
    if comp0 is not None:
        assert grados_t is not None and grados_t[0] == (5, 0) and len(comp0) == 5
        for i, t in enumerate(comp0):
            s.add(y[(2 * i, 2 * i + 1), (0, t)])
    return s, y, z


def leer(mo, y, z):
    rectas = [set(P) | {NQ + t for t in R} for (P, R), v in y.items() if z3.is_true(mo.eval(v))]
    rectas += [set(X) | {NQ + t} for (X, t), v in z.items() if z3.is_true(mo.eval(v))]
    return rectas


# ------------------------------------------------------------------ verificador aparte

def grados_de(rectas):
    Qs = set(range(NQ))
    return [(sum(1 for L in rectas if NQ + t in L and len(L & Qs) == 2),
             sum(1 for L in rectas if NQ + t in L and len(L & Qs) == 3)) for t in T]


def verifica_estructura(rectas, H3, C, grados_t=None):
    """Rectas sobre Q = 0..9 y T = 10..18. Controla tipos, conteos, que dos rectas
    compartan a lo sumo un punto y los grados en T. Completa con rectas de dos puntos
    y controla el vector del espacio lineal."""
    Qs = set(range(NQ))
    tipos = Counter((len(L & Qs), len(L - Qs)) for L in rectas)
    assert set(tipos) <= {(3, 1), (2, 2)}, tipos
    assert tipos[(3, 1)] == H3 and tipos[(2, 2)] == C, tipos
    for L1, L2 in combinations(rectas, 2):
        assert len(L1 & L2) <= 1, ('dos puntos comunes', L1, L2)
    if grados_t is not None:
        assert grados_de(rectas) == [tuple(x) for x in grados_t], ('grados', grados_de(rectas))
    usados = {(p, q) for L in rectas for p, q in combinations(sorted(L), 2)}
    todas = [set(L) for L in rectas] + [{p, q} for p, q in combinations(range(NQ + NT), 2)
                                       if (p, q) not in usados]
    nu.es_espacio_lineal(range(NQ + NT), todas)
    c = Counter((len(L & Qs), len(L) - len(L & Qs)) for L in todas)
    v = (NQ, NT, c[(3, 1)], c[(2, 2)], c[(2, 1)], c[(1, 2)])
    assert v == (NQ, NT, H3, C, 0, 0), v
    return v


# ------------------------------------------------------------------ modos

def estadisticas(s):
    st = s.statistics()
    return {k: st.get_key_value(k) for k in st.keys()
            if k in ('conflicts', 'sat conflicts', 'decisions', 'sat decisions', 'memory', 'max memory')}


def modo_sat(caso, k=None, tope_s=None):
    g = CASOS.get(caso)
    t_ini = time.time()
    if g is None:
        assert caso == 'todo'
        s, y, z = codificar(7, 17, None, None, tope_s)
        r = s.check()
        print(f'v5, sin fijar grados ni simetrías: {r} ({time.time() - t_ini:.0f} s) {estadisticas(s)}',
              flush=True)
        if r == z3.sat:
            rectas = leer(s.model(), y, z)
            verifica_estructura(rectas, 7, 17)
            print('   estructura controlada:', sorted(sorted(L) for L in rectas), flush=True)
        return
    if k == 'sin':
        s, y, z = codificar(7, 17, g, None, tope_s)
        r = s.check()
        print(f'v5, caso {caso}, grados fijos, sin fijar el punto 0: {r} ({time.time() - t_ini:.0f} s) '
              f'{estadisticas(s)}', flush=True)
        if r == z3.sat:
            rectas = leer(s.model(), y, z)
            verifica_estructura(rectas, 7, 17, g)
            print('   estructura controlada:', sorted(sorted(L) for L in rectas), flush=True)
        return
    ops = opciones_t0(g)
    print(f'v5, caso {caso}: grados en T {g}; {len(ops)} opciones para el punto 0: {ops}', flush=True)
    res = Counter()
    for i, comp in enumerate(ops):
        if k is not None and i != k:
            continue
        t0 = time.time()
        s, y, z = codificar(7, 17, g, comp, tope_s)
        r = s.check()
        res[str(r)] += 1
        print(f'v5, caso {caso}, opción {i} (compañeros del punto 0: {comp}): {r} '
              f'({time.time() - t0:.0f} s) {estadisticas(s)}', flush=True)
        if r == z3.sat:
            rectas = leer(s.model(), y, z)
            verifica_estructura(rectas, 7, 17, g)
            print('   estructura controlada:', sorted(sorted(L) for L in rectas), flush=True)
    print(f'v5, caso {caso}: {dict(res)} ({time.time() - t_ini:.0f} s)', flush=True)


def decide(g, tope_s=None):
    """Decide si hay estructura con grados g en T (n = 10, m = 9). Si el punto 0 es lleno,
    recorre las opciones de opciones_t0. Devuelve 'sat', 'unsat' o 'unknown'."""
    H3 = sum(h for _, h in g)
    C2 = sum(c for c, _ in g)
    if C2 % 2:
        return 'unsat'
    ops = opciones_t0(g) if tuple(g[0]) == (5, 0) else [None]
    res = []
    for comp in ops:
        s, y, z = codificar(H3, C2 // 2, g, comp, tope_s)
        r = s.check()
        if r == z3.sat:
            verifica_estructura(leer(s.model(), y, z), H3, C2 // 2, g)
            return 'sat'
        res.append(str(r))
    return 'unknown' if 'unknown' in res else 'unsat'


def al_azar(rng, lleno=False, intentos=3000):
    """Estructura al azar de rectas (3,1) y (2,2) que comparten a lo sumo un punto.
    Con lleno, el punto 0 de T arranca con cinco rectas (2,2) que parten Q."""
    usados, rectas = set(), []
    if lleno:
        qs = rng.sample(Q, NQ)
        comp = rng.sample(range(1, NT), 5)
        for i in range(5):
            L = {qs[2 * i], qs[2 * i + 1], NQ, NQ + comp[i]}
            usados |= {(p, q) for p, q in combinations(sorted(L), 2)}
            rectas.append(L)
    for _ in range(intentos):
        r, k = rng.choice([(3, 1), (2, 2)])
        L = set(rng.sample(Q, r)) | {NQ + t for t in rng.sample(T, k)}
        pares = {(p, q) for p, q in combinations(sorted(L), 2)}
        if pares & usados:
            continue
        usados |= pares
        rectas.append(L)
    return rectas


def modo_control(semilla, cantidad, tope_s=None):
    rng = random.Random(semilla)
    Qs = set(range(NQ))
    hechos = 0
    while hechos < cantidad:
        lleno = hechos % 2 == 1
        rectas = al_azar(rng, lleno)
        H3 = sum(1 for L in rectas if len(L & Qs) == 3)
        C = sum(1 for L in rectas if len(L & Qs) == 2)
        if H3 < 1 or C < 1:
            continue
        g = grados_de(rectas)
        verifica_estructura(rectas, H3, C, g)
        t0 = time.time()
        s, y, z = codificar(H3, C, None, None, tope_s)
        r1 = s.check()
        assert r1 == z3.sat, ('control positivo sin grados', H3, C, r1)
        verifica_estructura(leer(s.model(), y, z), H3, C)
        s, y, z = codificar(H3, C, g, None, tope_s)
        r2 = s.check()
        assert r2 == z3.sat, ('control positivo con grados', H3, C, g, r2)
        verifica_estructura(leer(s.model(), y, z), H3, C, g)
        extra = ''
        if lleno:
            assert g[0] == (5, 0)
            ops = opciones_t0(g)
            res = []
            for comp in ops:
                s, y, z = codificar(H3, C, g, comp, tope_s)
                r = s.check()
                res.append(str(r))
                if r == z3.sat:
                    verifica_estructura(leer(s.model(), y, z), H3, C, g)
            assert 'sat' in res, ('control positivo con el punto 0 fijo', H3, C, g, res)
            extra = f'; opciones del punto 0: {dict(Counter(res))}'
        hechos += 1
        print(f'control {hechos}: vector (10, 9, {H3}, {C}, 0, 0), carga {3 * H3 + 4 * C}, '
              f'grados en T {g}: sat sin grados y con grados{extra}; soluciones controladas '
              f'({time.time() - t0:.1f} s)', flush=True)


def modo_vecinos(tope_s=None):
    for H3, C in ((6, 17), (7, 16), (5, 18), (6, 18), (8, 16)):
        v = (10, 9, H3, C, 0, 0)
        t0 = time.time()
        s, y, z = codificar(H3, C, None, None, tope_s)
        r = s.check()
        extra = ''
        if r == z3.sat:
            verifica_estructura(leer(s.model(), y, z), H3, C)
            extra = '; solución controlada'
        print(f'vecino {v}: en mi región {nu.en_region(v)}; carga {3 * H3 + 4 * C}; {r}{extra} '
              f'({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'grados':
        grados()
    elif modo == 'sat':
        k = sys.argv[3] if len(sys.argv) > 3 else '-'
        k = None if k == '-' else (k if k == 'sin' else int(k))
        tope = float(sys.argv[4]) if len(sys.argv) > 4 else None
        modo_sat(sys.argv[2], k, tope)
    elif modo == 'control':
        modo_control(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else None)
    elif modo == 'vecinos':
        modo_vecinos(float(sys.argv[2]) if len(sys.argv) > 2 else None)
