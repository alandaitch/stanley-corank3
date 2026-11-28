#!/usr/bin/env python3
"""Datos puramente numericos para D'. Revisor adversario del Teorema A.

Uso:
  python3 numerico.py exh AMAX [PROCESOS]     todos los datos (K, k, m_L) con area <= AMAX
  python3 numerico.py azar SEMILLA CANTIDAD   datos grandes al azar, cerca de los bordes de (1) y (2)

Cada dato cumple (F1) identidad de area y (F3) J <= min(K-2, k-1).
El motor chequea en cada ronda las afirmaciones mecanicas de los Lemas 2 y 3 y de la Proposicion 4.
Una Violacion es un hallazgo contra la prueba.
"""
import os
import random
import sys
import time
from math import comb
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, AQUI)
sys.path.append(RAIZ)

import dprima as D                      # noqa: E402
from dorig import corre_D               # noqa: E402
from virtual_labels import check_labels  # noqa: E402  segundo chequeo, codigo del autor


def multiconjuntos(mmax, A):
    """Listas no crecientes de m en [2, mmax] con suma de C(m+1,2) <= A. No vacias."""
    pref = []

    def rec(tope, resto):
        for m in range(tope, 1, -1):
            c = m * (m + 1) // 2
            if c <= resto:
                pref.append(m)
                yield pref
                yield from rec(m, resto - c)
                pref.pop()
    yield from rec(mmax, A)


def examina(K, k, big, T, rng=None, estrategias=(0, 1)):
    """Corre D' con instrumentos sobre un dato y acumula en T."""
    d = D.perfil(K, k, big)
    h = D.hipotesis(K, k, big, d)
    T['datos'] = T.get('datos', 0) + 1
    clave_h = ('c1' if h['c1'] else '-') + ('c2' if h['c2'] else '-') + ('m3' if h['min3'] else '-')
    if h['c1'] and not h['min3']:
        T.setdefault('CONTRA', []).append(('(1) no implica la cota de vida', K, k, list(big)))
    res = None
    for e in estrategias:
        try:
            r = D.corre(K, k, big, estrategia=e, rng=rng, cuenta=T.setdefault('chequeos', {}))
        except D.Violacion as v:
            T.setdefault('VIOLACION', []).append(str(v))
            T['violaciones'] = T.get('violaciones', 0) + 1
            return
        if res is None:
            res = r
        elif D.etiquetas(res['cadenas']) != D.etiquetas(r['cadenas']) or res['estado'] != r['estado']:
            T.setdefault('CONTRA', []).append(('la estrategia de cargos cambia la corrida', K, k, list(big)))
    r = res
    estado = r['estado']
    fallas = []
    if estado == 'ok':
        fallas = D.verifica_cadenas(K, k, big, r['cadenas'])
        if fallas:
            estado = 'cadenas:' + ','.join(sorted(set(fallas)))
        else:
            try:
                check_labels(K + k, K, [m + 1 for m in big], D.etiquetas(r['cadenas']))
            except AssertionError as a:
                estado = 'check_labels:' + str(a)
    if 'lema3' in r['notas']:
        estado += '+lema3'
    s, c = D.dprima_simple(K, k, big)
    if (s == 'ok') != (r['estado'] == 'ok') or (s == 'ok' and D.etiquetas(c) != D.etiquetas(r['cadenas'])):
        T.setdefault('CONTRA', []).append(('motor simple distinto del instrumentado', K, k, list(big)))
    T.setdefault('tabla', {})
    T['tabla'][(clave_h, estado)] = T['tabla'].get((clave_h, estado), 0) + 1
    # Lema 2 para D original
    for e in estrategias:
        try:
            ro = corre_D(K, k, big, estrategia=e, rng=rng, cuenta=T['chequeos'])
        except D.Violacion as v:
            T.setdefault('VIOLACION', []).append(str(v))
            T['violaciones'] = T.get('violaciones', 0) + 1
            return
    eo = 'D:' + ro['estado'] + ('+orden_roto' if ro['orden_roto'] else '')
    T.setdefault('tablaD', {})
    T['tablaD'][(clave_h, eo)] = T['tablaD'].get((clave_h, eo), 0) + 1
    if h['c2'] and ro['estado'] == 'sin_fp':
        T.setdefault('CONTRA', []).append(('Lema 2 para D original', K, k, list(big)))
    if h['c1'] and h['c2']:
        T['lema1'] = T.get('lema1', 0) + 1
        if d['b'] == k // 2 + comb(d['J'], 2) + d['J']:
            T['lema1_c2_igualdad'] = T.get('lema1_c2_igualdad', 0) + 1
        if estado != 'ok':
            T.setdefault('CONTRA', []).append(('Teorema A numerico', K, k, list(big), estado))
    if h['min3'] and h['c2']:
        T['minimas'] = T.get('minimas', 0) + 1
        if estado != 'ok':
            T.setdefault('CONTRA', []).append(('hipotesis minimas', K, k, list(big), estado))
    if estado != 'ok' and len(T.setdefault('ejemplos_falla', [])) < 6:
        T['ejemplos_falla'].append((K, k, list(big), clave_h, estado))


def suma(T, U):
    for a, b in U.items():
        if isinstance(b, int):
            T[a] = T.get(a, 0) + b
        elif isinstance(b, dict):
            t = T.setdefault(a, {})
            for x, y in b.items():
                if isinstance(x, str) and x.startswith('min '):
                    t[x] = min(t.get(x, 10 ** 9), y)
                else:
                    t[x] = t.get(x, 0) + y
        else:
            t = T.setdefault(a, [])
            if a == 'ejemplos_falla':
                t.extend(b[:max(0, 12 - len(t))])
            else:
                t.extend(b)


def tarea_exh(arg):
    K, k = arg
    A = K * k + comb(k, 2)
    T = {}
    for big in multiconjuntos(min(K - 1, k), A):
        examina(K, k, big, T)
    return (K, k), T


def informe(T, t0):
    print("datos con (F1) y (F3): %d" % T.get('datos', 0))
    print("con las conclusiones del Lema 1, (1) y (2): %d | con (2) en igualdad: %d"
          % (T.get('lema1', 0), T.get('lema1_c2_igualdad', 0)))
    print("con hipotesis minimas (cota de vida y (2)): %d" % T.get('minimas', 0))
    if 'nmax' in T:
        print("mayor n: %d | mayor J: %d" % (T['nmax'], T['Jmax']))
    print("violaciones de afirmaciones mecanicas: %d" % T.get('violaciones', 0))
    for v in T.get('VIOLACION', [])[:20]:
        print("  VIOLACION:", v)
    print("contraejemplos: %d" % len(T.get('CONTRA', [])))
    for c in T.get('CONTRA', [])[:20]:
        print("  CONTRA:", c)
    print("tabla (hipotesis, estado): cantidad")
    for cl, c in sorted(T.get('tabla', {}).items()):
        print("  %-10s %-40s %d" % (cl[0], cl[1], c))
    print("tabla de D original (hipotesis, estado): cantidad")
    for cl, c in sorted(T.get('tablaD', {}).items()):
        print("  %-10s %-40s %d" % (cl[0], cl[1], c))
    print("ejemplos de falla fuera de las hipotesis:")
    for e in T.get('ejemplos_falla', [])[:12]:
        print("  K=%d k=%d big=%s hip=%s estado=%s" % e)
    print("chequeos con contenido:")
    for a, b in sorted(T.get('chequeos', {}).items()):
        print("  %-40s %d" % (a, b))
    print("segundos: %.1f" % (time.time() - t0))


def dato_azar(rng):
    """Dato grande al azar. Recorta rectas hasta cumplir (1). Deja (2) cerca del borde a veces."""
    K = rng.randint(3, 40)
    k = rng.randint(2, 160)
    A = K * k + comb(k, 2)
    mmax = min(K - 1, k)
    modo = rng.random()
    big = []
    resto = A
    # llena una parte del area con rectas
    frac = rng.choice([0.2, 0.5, 0.8, 0.95, 1.0, 1.0])
    tope = rng.randint(2, mmax)
    while resto > A * (1 - frac):
        m = rng.randint(2, tope) if rng.random() < 0.7 else tope
        c = comb(m + 1, 2)
        if c > resto:
            ms = [x for x in range(2, tope + 1) if comb(x + 1, 2) <= resto]
            if not ms:
                break
            m = rng.choice(ms)
            c = comb(m + 1, 2)
        big.append(m)
        resto -= c
    if not big:
        big = [2]
    big.sort(reverse=True)
    if modo < 0.6:
        # recorta hasta cumplir (1)
        for _ in range(10000):
            d = D.perfil(K, k, big)
            J, R, beta = d['J'], d['R'], d['beta']
            malos = [i for i in range(1, J + 1) if R[i] - k > comb(beta[i], 2) - i * beta[i]]
            if not malos:
                break
            i = rng.choice(malos)
            cand = [a for a, m in enumerate(big) if m > i]
            a = rng.choice(cand)
            if big[a] > 2 and rng.random() < 0.7:
                big[a] -= 1
            else:
                del big[a]
            if not big:
                big = [2]
            big.sort(reverse=True)
    return K, k, big


def dato_borde2(rng):
    """Dato con b igual al umbral de (2), o apenas arriba. No mira (1)."""
    K = rng.randint(3, 45)
    k = rng.randint(2, 120)
    A = K * k + comb(k, 2)
    mmax = min(K - 1, k)
    J = rng.randint(1, mmax - 1)
    umbral = k // 2 + comb(J, 2) + J + rng.choice([0, 0, 0, 1, 2])
    big = [J + 1]
    b = A - comb(J + 2, 2) + 1
    if b < umbral:
        return None
    tope = J + 1
    for _ in range(100000):
        cand = [m for m in range(2, tope + 1) if b - (comb(m + 1, 2) - 1) >= umbral]
        if not cand:
            break
        m = rng.choice(cand) if rng.random() < 0.6 else cand[-1]
        big.append(m)
        b -= comb(m + 1, 2) - 1
    big.sort(reverse=True)
    return K, k, big


def dato_borde1(rng):
    """Dato con (1) en igualdad en algun nivel y K minimo para (F1) y (2)."""
    J = rng.randint(1, 25)
    cant = rng.randint(1, 30)
    modo = rng.random()
    if modo < 0.4:
        big = [J + 1] * cant
    elif modo < 0.7:
        big = [J + 1] + [rng.randint(max(2, J - 3), J + 1) for _ in range(cant - 1)]
    else:
        big = [J + 1] + [rng.randint(2, J + 1) for _ in range(cant - 1)]
    big.sort(reverse=True)
    kmin = J + 1
    for i in range(1, J + 1):
        sel = [m for m in big if m > i]
        kmin = max(kmin, sum(sel) - comb(len(sel), 2))
    k = kmin + rng.choice([0, 0, 0, 1, 2, 7])
    if k > 400:
        return None
    area_big = sum(comb(m + 1, 2) for m in big)
    K = J + 2
    while True:
        A = K * k + comb(k, 2)
        b = len(big) + A - area_big
        if A >= area_big and b >= k // 2 + comb(J, 2) + J:
            break
        K += 1
    K += rng.choice([0, 0, 0, 1, 3])
    return K, k, big


if __name__ == "__main__":
    t0 = time.time()
    modo = sys.argv[1]
    T = {}
    if modo == 'exh':
        amax = int(sys.argv[2])
        procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        pares = [(K, k) for k in range(2, amax) for K in range(3, amax)
                 if K * k + comb(k, 2) <= amax]
        pares.sort(key=lambda t: -(t[0] * t[1] + comb(t[1], 2)))
        print("area <= %d | pares (K, k): %d" % (amax, len(pares)), flush=True)
        with Pool(procs) as pool:
            for (K, k), U in pool.imap_unordered(tarea_exh, pares, chunksize=1):
                suma(T, U)
        informe(T, t0)
    elif modo == 'azar':
        semilla, cant = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(semilla)
        hechos = 0
        while hechos < cant:
            t = rng.random()
            dato = dato_azar(rng) if t < 0.3 else dato_borde2(rng) if t < 0.65 else dato_borde1(rng)
            if dato is None:
                continue
            K, k, big = dato
            T['nmax'] = max(T.get('nmax', 0), K + k)
            T['Jmax'] = max(T.get('Jmax', 0), max(big) - 1)
            if max(big) - 1 > min(K - 2, k - 1) or max(big) < 2:
                continue
            if sum(comb(m + 1, 2) for m in big) > K * k + comb(k, 2):
                continue
            examina(K, k, big, T, rng=rng, estrategias=(0, 1, 2))
            hechos += 1
        print("semilla %d | datos al azar: %d" % (semilla, cant))
        informe(T, t0)
