#!/usr/bin/env python3
"""Espacios lineales reales: Lema 1, D' y la seccion 4 de punta a punta. Revisor adversario.

Uso: python3 reales.py SEMILLA CANTIDAD [NMAX_DEFINICION] [NMAX_GAMMA]

Para cada espacio:
  - verifica que es un espacio lineal (cada par en una sola recta);
  - calcula los tamanos reales de las rectas;
  - chequea el Lema 1 y los pasos de su prueba sobre la incidencia;
  - corre D' con instrumentos y verifica las cadenas (codigo propio y check_labels);
  - arma los pisos y el ideal Gamma. Chequea cortes, ideal, pureza y cantidades por grado.
    Con n <= NMAX_DEFINICION compara contra el vector h por definicion (independientes del dual).
    Con n mayor compara contra la formula por tamanos (propia y hvec_from_sizes).
"""
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, AQUI)
sys.path.append(RAIZ)

import dprima as D                        # noqa: E402
import espacios as E                      # noqa: E402
import gamma as G                         # noqa: E402
from virtual_labels import check_labels   # noqa: E402
from virtual_check import hvec_from_sizes  # noqa: E402

PRIMOS = (2, 3, 5, 7, 11)


def genera(rng):
    """Devuelve (familia, espacio) o None."""
    t = rng.random()
    if t < 0.50:
        q = rng.choice(PRIMOS)
        pts, lin = E.pg2(q)
        N = len(pts)
        u = rng.random()
        if u < 0.15:
            fam = 'plano menos puntos'
            S = set(range(N)) - set(rng.sample(range(N), rng.randint(0, min(N - 4, 2 * q + 2))))
        elif u < 0.25:
            fam = 'plano afin mas impropios'
            L = lin[rng.randrange(N)]
            S = (set(range(N)) - set(L)) | set(rng.sample(L, rng.randint(0, q + 1)))
        elif u < 0.50:
            fam = 'subconjunto al azar'
            S = set(rng.sample(range(N), rng.randint(4, N)))
        elif u < 0.70:
            fam = 'union de pocas rectas'
            S = set()
            for L in rng.sample(lin, rng.randint(2, min(7, N))):
                S |= set(L)
            S |= set(rng.sample(range(N), rng.randint(0, 4)))
            S -= set(rng.sample(sorted(S), rng.randint(0, max(0, len(S) // 4))))
        elif u < 0.85:
            fam = 'rectas concurrentes'
            P = rng.randrange(N)
            por = [L for L in lin if P in L]
            S = set()
            for L in rng.sample(por, rng.randint(2, len(por))):
                S |= set(rng.sample(L, rng.randint(2, len(L))))
            if rng.random() < 0.7:
                S.add(P)
        else:
            fam = 'rectas con puntos sueltos'
            S = set(rng.sample(range(N), rng.randint(3, max(3, N // 3))))
            for L in rng.sample(lin, rng.randint(1, 3)):
                S |= set(rng.sample(L, rng.randint(2, len(L))))
        if len(S) < 4:
            return None
        n, lineas = E.inducido(lin, S)
        if len(lineas) < 2:
            return None
        return fam + ' PG(2,%d)' % q, (n, lineas)
    if t < 0.60:
        c = rng.randint(2, 7)
        return 'haz abstracto', E.haz([rng.randint(1, 9) for _ in range(c)])
    if t < 0.72:
        c = rng.randint(3, 9)
        return 'posicion general', E.posicion_general([rng.choice([0, 0, 0, 1, 2, 5]) for _ in range(c)],
                                                      rng.choice([0, 0, 1, 3]))
    if t < 0.76:
        a = rng.randint(2, 30)
        return 'casi lapiz', E.haz([a] + [1] * rng.randint(1, 3))
    if t < 0.90:
        n = rng.randint(5, 60)
        return 'azar voraz', E.azar_voraz(n, rng, rng.randint(1, 4 * n), rng.choice([3, 4, 5, 6, 8, 12]))
    n = rng.randint(5, 40)
    return 'cierre de pares', E.azar_cierre(n, rng, rng.randint(1, n), rng.choice([3, 4, 5, 6]))


def examina(fam, esp, rng, T, nmax_def, nmax_gamma, vistos):
    n, lineas = esp
    if len(lineas) == 1 and len(lineas[0]) == n:
        T['colineales descartados'] = T.get('colineales descartados', 0) + 1
        return
    T['espacios'] = T.get('espacios', 0) + 1
    if not E.verifica_espacio(n, lineas):
        T.setdefault('ERROR', []).append(('generador invalido', fam, n))
        return
    T.setdefault('familias', {})
    T['familias'][fam.split(' PG')[0]] = T['familias'].get(fam.split(' PG')[0], 0) + 1
    T['nmax'] = max(T.get('nmax', 0), n)
    f1 = E.chequea_lema1(n, lineas)
    if f1:
        T.setdefault('CONTRA', []).append(('Lema 1', fam, n, sorted(set(f1)), sorted(map(sorted, lineas))[:40]))
        return
    K, k, big, tams = E.datos(n, lineas)
    if not big:
        T['J=0'] = T.get('J=0', 0) + 1
        cads = []
    else:
        h = D.hipotesis(K, k, big)
        if not (h['F1'] and h['F3'] and h['c1'] and h['c2']):
            T.setdefault('CONTRA', []).append(('hipotesis del Lema 1 sobre tamanos', fam, n, K, k, big, h))
            return
        clave = (K, k, tuple(big))
        nuevo = clave not in vistos
        vistos.add(clave)
        if nuevo:
            T['perfiles distintos'] = T.get('perfiles distintos', 0) + 1
        T['Jmax'] = max(T.get('Jmax', 0), max(big) - 1)
        res = None
        for e in (0, 1, 2):
            try:
                r = D.corre(K, k, big, estrategia=e, rng=rng, cuenta=T.setdefault('chequeos', {}))
            except D.Violacion as v:
                T.setdefault('CONTRA', []).append(('violacion mecanica', fam, str(v)))
                return
            res = r
        if r['estado'] != 'ok' or r['notas']:
            T.setdefault('CONTRA', []).append(('D\' no termina bien', fam, K, k, big, r['estado'], r['notas']))
            return
        fl = D.verifica_cadenas(K, k, big, r['cadenas'])
        if fl:
            T.setdefault('CONTRA', []).append(('cadenas invalidas', fam, K, k, big, fl))
            return
        cads = D.etiquetas(r['cadenas'])
        check_labels(n, K, [m + 1 for m in big], cads)
        T['D\' termina bien'] = T.get('D\' termina bien', 0) + 1
    # seccion 4 de punta a punta
    if n > nmax_gamma:
        return
    hs = G.h_por_tamanos(n, tams)
    if hs != hvec_from_sizes(n, tams):
        T.setdefault('CONTRA', []).append(('formulas por tamanos distintas', fam, n))
        return
    if n <= nmax_def:
        hd = G.h_por_definicion(n, lineas)
        if hd != hs:
            T.setdefault('CONTRA', []).append(('h por definicion distinto de la formula', fam, n, hd, hs))
            return
        T['h por definicion'] = T.get('h por definicion', 0) + 1
    if K <= 13:
        # segunda via por definicion: no generadores = subconjuntos de rectas
        if G.h_por_definicion2(n, lineas) != hs:
            T.setdefault('CONTRA', []).append(('h por definicion (rectas) distinto de la formula', fam, n))
            return
        T['h por definicion 2'] = T.get('h por definicion 2', 0) + 1
    for intento in range(2):
        try:
            pisos = G.arma_pisos(n, k, cads, rng=rng if intento else None, quita=2 if intento else 0)
            G.chequea_pisos(n, k, cads, pisos)
            celdas = G.arma_gamma(n, k, pisos)
            G.chequea_gamma(n, celdas, hs)
            if G.hilbert_por_perfiles(n, k, pisos) != hs or not G.chequea_pureza_perfiles(n, k, pisos):
                raise G.FallaGamma("perfiles distintos de celdas")
        except G.FallaGamma as f:
            T.setdefault('CONTRA', []).append(('seccion 4', fam, n, K, k, big, str(f)))
            return
        T['ideales verificados'] = T.get('ideales verificados', 0) + 1
        T['monomios'] = T.get('monomios', 0) + len(celdas)
    T['espacios con Gamma'] = T.get('espacios con Gamma', 0) + 1


def informe(T, t0):
    for a in ('espacios', 'perfiles distintos', 'J=0', 'D\' termina bien', 'espacios con Gamma',
              'ideales verificados', 'monomios', 'h por definicion', 'h por definicion 2', 'nmax', 'Jmax'):
        print("%-22s %d" % (a, T.get(a, 0)))
    print("familias:", dict(sorted(T.get('familias', {}).items())))
    print("colineales descartados:", T.get('colineales descartados', 0))
    print("errores de generador:", len(T.get('ERROR', [])), T.get('ERROR', [])[:5])
    print("contraejemplos:", len(T.get('CONTRA', [])))
    for c in T.get('CONTRA', [])[:10]:
        print("  CONTRA:", c)
    print("chequeos con contenido:")
    for a, b in sorted(T.get('chequeos', {}).items()):
        print("  %-40s %d" % (a, b))
    print("segundos: %.1f" % (time.time() - t0))


if __name__ == "__main__":
    t0 = time.time()
    semilla, cant = int(sys.argv[1]), int(sys.argv[2])
    nmax_def = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    nmax_gamma = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    rng = random.Random(semilla)
    T = {}
    vistos = set()
    hechos = 0
    while hechos < cant:
        g = genera(rng)
        if g is None or g[1] is None:
            continue
        examina(g[0], g[1], rng, T, nmax_def, nmax_gamma, vistos)
        hechos += 1
    print("semilla %d | n <= %d por definicion | Gamma hasta n = %d" % (semilla, nmax_def, nmax_gamma))
    informe(T, t0)
