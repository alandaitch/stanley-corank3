"""Control de punta a punta con configuraciones al azar (generador propio).

Modo 'lema1': muchas configuraciones; controla que el vector esté en R_m(n) (Lema 1).
Modo 'ideal': para cada configuración con 2 <= m <= 6 y Q pavimento:
  1. vector en R_m(n) (Lema 1);
  2. cuadrícula de induccion.construir (caja negra), controlada con mi verificador;
  3. G_Q^0 de mi Lema 5, controlado: puro y con la serie de Q;
  4. G_T^0 por búsqueda: puro y con la serie de T;
  5. ideal 3D para varios pares (w, a): ideal de orden, puro y con la serie del dual
     de la expansión ponderada, calculada por bases.

Uso:
  python3 ideales.py lema1 semilla cantidad mmin mmax nmax
  python3 ideales.py ideal semilla cantidad nextra mmin mmax
  python3 ideales.py tipos semilla cantidad nextra mmin mmax   (rectas de T del modo 'ideal')
"""
import functools
import os
import random
import sys
import time
from collections import Counter
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402

h3 = functools.lru_cache(None)(nu.h3max_dp)
PARES = [(1, 1), (2, 1), (3, 1), (4, 1), (3, 2), (5, 3), (3, 3), (4, 2)]


def configuracion(n, m, rng):
    """Rectas grandes al azar que se cortan de a pares en a lo sumo un punto.
    Tipos (r, s): r puntos de Q y s de T. Q queda pavimento: toda recta tiene a lo
    sumo tres puntos de Q. T puede tener rectas de tres o cuatro puntos."""
    Q, T = list(range(n)), list(range(n, n + m))
    tipos = [(3, 1), (2, 2), (2, 1), (1, 2), (3, 0)]
    if m >= 3:
        tipos.append((0, 3))
    if m >= 5:
        tipos.append((0, 4))
    rng.shuffle(tipos)
    if rng.random() < 0.5:
        tipos = [(3, 1), (2, 2)] + tipos
    usados, grandes = set(), []
    for r, s in tipos:
        for _ in range(rng.randint(0, 400)):
            if r > n or s > m:
                break
            L = set(rng.sample(Q, r) + rng.sample(T, s))
            pares = {(p, q) for p, q in combinations(sorted(L), 2)}
            if pares & usados:
                continue
            usados |= pares
            grandes.append(L)
    rectas = grandes + [{p, q} for p, q in combinations(range(n + m), 2) if (p, q) not in usados]
    nu.es_espacio_lineal(range(n + m), rectas)
    return rectas


def vector(n, m, rectas):
    Qs = set(range(n))
    c = Counter((len(L & Qs), len(L) - len(L & Qs)) for L in rectas)
    return (n, m, c[(3, 1)], c[(2, 2)], c[(2, 1)], c[(1, 2)])


def modo_lema1(semilla, cantidad, m0, m1, nmax):
    rng = random.Random(semilla)
    hechos, extremos = 0, Counter()
    while hechos < cantidad:
        m = rng.randint(m0, m1)
        n = rng.randint(4, nmax)
        rectas = configuracion(n, m, rng)
        v = vector(n, m, rectas)
        if v[2] < 1 or v[3] < 1:
            continue
        assert nu.en_region(v, h3), ('Lema 1 falla', v)
        mg = {'b': m * (m - 1) // 2 - v[3] - v[5], 'c': n * (m // 2) - 2 * v[3] - v[5],
              'd': n * (n - 1) // 2 - 3 * v[2] - v[3] - v[4],
              'e': n * m - 3 * v[2] - 4 * v[3] - 2 * v[4] - 2 * v[5],
              'f': h3(n, m, v[3], v[5]) - v[2]}
        for k, x in mg.items():
            if x == 0:
                extremos[k] += 1
        hechos += 1
    print(f'Lema 1: {hechos} configuraciones al azar con {m0} <= m <= {m1} y 4 <= n <= {nmax}, '
          f'todas en la región. Configuraciones con margen 0 en cada cota: {dict(sorted(extremos.items()))}',
          flush=True)


def modo_ideal(semilla, cantidad, nextra, m0=2, m1=6):
    import induccion as ind
    rng = random.Random(semilla)
    hechos = 0
    while hechos < cantidad:
        if len(ind._capas) > 2:
            ind._capas.clear()
        m = rng.randint(m0, m1)
        n = rng.randint(4, 2 * m + 3 + nextra)
        rectas = configuracion(n, m, rng)
        v = vector(n, m, rectas)
        if v[2] < 1 or v[3] < 1:
            continue
        t0 = time.time()
        assert nu.en_region(v, h3), ('Lema 1 falla', v)
        filas = nu.de_enteros(ind.construir(v))
        S, K = nu.verifica(n, m, filas, v)
        Qs, Ts = set(range(n)), set(range(n, n + m))
        L3 = sum(1 for L in rectas if len(L & Qs) == 3)
        assert all(len(L & Qs) <= 3 for L in rectas)
        assert len(S) <= v[2] <= L3
        GQ0 = nu.lema5(n, L3, S, K)
        lq = list({frozenset(L & Qs) for L in rectas if len(L & Qs) >= 2})
        nu.controla_ideal(GQ0, n - 3, nu.serie_dual({p: 1 for p in Qs}, [set(L) for L in lq]))
        if m == 2:
            GT0 = set()
        else:
            lt = list({frozenset(L & Ts) for L in rectas if len(L & Ts) >= 2})
            hT = nu.serie_dual({t: 1 for t in Ts}, [set(L) for L in lt])
            GT0 = nu.ideal_puro_con_serie(hT)
            assert GT0 is not None, ('sin G_T^0', hT)
            nu.controla_ideal(GT0, m - 3, hT)
        tam = []
        for w, a in PARES:
            if w < a:
                continue
            pesos = {p: w for p in Qs}
            pesos.update({t: a for t in Ts})
            h = nu.serie_dual(pesos, rectas)
            G = nu.ideal_3d(n, m, filas, GQ0, GT0, w, a)
            nu.controla_ideal(G, sum(pesos.values()) - 3, h)
            tam.append(len(G))
        hechos += 1
        origen = 'base' if n <= 2 * m + 3 else 'inducción'
        print(f'ideal {hechos}: vector {v} ({origen}), L3 = {L3}, |S| = {len(S)}, |K| = {len(K)}, '
              f'{len(tam)} pares (w, a), hasta {max(tam)} monomios ({time.time() - t0:.1f} s)',
              flush=True)
    print(f'ideales: {hechos} configuraciones al azar, todas correctas', flush=True)


def modo_tipos(semilla, cantidad, nextra, m0=2, m1=6):
    """Repite el sorteo del modo 'ideal' sin armar ideales. Cuenta las rectas de T
    con tres puntos o más en las configuraciones aceptadas."""
    rng = random.Random(semilla)
    hechos, con3, con4, total3, total4 = 0, 0, 0, 0, 0
    while hechos < cantidad:
        m = rng.randint(m0, m1)
        n = rng.randint(4, 2 * m + 3 + nextra)
        rectas = configuracion(n, m, rng)
        v = vector(n, m, rectas)
        if v[2] < 1 or v[3] < 1:
            continue
        hechos += 1
        Ts = set(range(n, n + m))
        lt = Counter(len(L & Ts) for L in rectas if len(L & Ts) >= 3)
        con3 += lt[3] > 0
        con4 += lt[4] > 0
        total3 += lt[3]
        total4 += lt[4]
    print(f'tipos (semilla {semilla}): {hechos} configuraciones; {con3} con rectas de tres puntos '
          f'en T ({total3} rectas); {con4} con rectas de cuatro puntos en T ({total4} rectas)',
          flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'lema1':
        modo_lema1(*map(int, sys.argv[2:7]))
    elif sys.argv[1] == 'tipos':
        modo_tipos(*map(int, sys.argv[2:7]))
    else:
        modo_ideal(*map(int, sys.argv[2:7]))
