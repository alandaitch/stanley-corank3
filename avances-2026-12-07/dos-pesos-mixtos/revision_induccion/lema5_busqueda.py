"""Lema 5 de INDUCCION.md por búsqueda exhaustiva propia, sin SAT. No usa segmentos/.

Segundo método, independiente de lema5_propio.py en la búsqueda. Comparte solo los
casos A y B, que `lema5_propio.py grados` obtiene por fuerza bruta.

Una configuración con v5 da, para cada t de T, sus ternas (rectas (3,1)) y sus pares
(los pares de Q de sus rectas (2,2)). Las rectas por t son disjuntas en Q. Una recta
(2,2) es un par de Q que aparece en exactamente dos puntos de T. Un par de Q que aparece
en un solo punto sería una recta (2,1): v5 no tiene. Dos puntos de T comparten a lo sumo
un par. Un par de Q dentro de una terna no aparece en otra terna ni como par.

La búsqueda:
  1. Ordena T por h_t, de mayor a menor. Las ternas del primero son {0,1,2}, {3,4,5}, ...
     (Q se reetiqueta sin pérdida). Las del segundo se toman salvo el estabilizador de
     las del primero en S_10. Las demás se recorren todas.
  2. Con las siete ternas fijas, busca los pares: c_t pares disjuntos en Q menos las
     ternas de t, con pares que no estén dentro de ninguna terna. Cada par aparece en 0
     o en 2 puntos de T. Dos puntos comparten a lo sumo un par. Dos puntos de T con las
     mismas ternas (ninguna) y el mismo c_t se ordenan por índice de opción, sin
     desigualdad estricta (T se reetiqueta sin pérdida).

Uso:
  python3 lema5_busqueda.py caso A|B trozo i k
      Sin filtro, completa solo los sistemas de índice congruente con i módulo k.
      Sirve para repartir el caso B en k corridas.
  python3 lema5_busqueda.py caso A|B [filtro]
      Con filtro, salta los sistemas de ternas cuyo multiconjunto de e_q (ternas por
      punto de Q) no aparece entre los posibles. perfiles_e los da por fuerza bruta, con
      2d + e <= 9 y d + 2e <= 9 en cada q. Es una condición necesaria, no una hipótesis.
  python3 lema5_busqueda.py filtro_control semilla cantidad
      Estructuras al azar: el filtro acepta el perfil de e_q de cada una.
  python3 lema5_busqueda.py control semilla cantidad
      Controles positivos: estructuras al azar. Con sus ternas fijas, el paso 2 debe
      hallar pares.
  python3 lema5_busqueda.py cruce A|B [tope_s]
      Patrones de grados con las mismas h_t que el caso y otros c_t. Decide cada uno con
      la búsqueda y con la codificación z3 de lema5_propio.py. Deben coincidir.
"""
import functools
import random
import sys
import time
from collections import Counter
from itertools import combinations, permutations, product

NQ, NT = 10, 9
Q = tuple(range(NQ))
TERNAS = [frozenset(x) for x in combinations(Q, 3)]
PARES = [frozenset(x) for x in combinations(Q, 2)]

CASOS = {
    'A': [(5, 0)] * 6 + [(2, 2)] * 2 + [(0, 3)],
    'B': [(5, 0)] * 5 + [(2, 2)] * 3 + [(3, 1)],
}


# ------------------------------------------------------------------ ternas

def conjuntos_de_ternas(h, previas, desde=0):
    """Conjuntos de h ternas disjuntas entre sí, cada una con a lo sumo un punto común con
    cada terna de previas. En orden de TERNAS, sin repetir."""
    if h == 0:
        yield ()
        return
    for i in range(desde, len(TERNAS)):
        x = TERNAS[i]
        if all(len(x & p) <= 1 for p in previas):
            for resto in conjuntos_de_ternas(h - 1, previas + [x], i + 1):
                if all(not (x & r) for r in resto):
                    yield (x,) + resto


def estabilizador(bloques):
    """Permutaciones de Q que preservan el conjunto de bloques (ternas disjuntas).
    Es (S_3 wr S_k) x S_resto. Cada permutación es una tupla p con p[q] = imagen."""
    bloques = [sorted(b) for b in bloques]
    resto = [q for q in Q if not any(q in b for b in bloques)]
    out = []
    for orden in permutations(range(len(bloques))):
        for internas in product(*[list(permutations(b)) for b in bloques]):
            for pr in permutations(resto):
                p = [None] * NQ
                for b, k in zip(bloques, orden):
                    for q, img in zip(b, internas[k]):
                        p[q] = img
                for q, img in zip(resto, pr):
                    p[q] = img
                out.append(tuple(p))
    assert len(set(out)) == len(out)
    return out


def canonica(conj, grupo):
    return min(tuple(sorted(tuple(sorted(p[q] for q in x)) for x in conj)) for p in grupo)


def sistemas(h_orden):
    """Recorre las asignaciones de ternas a los puntos de h_orden (lista de h, de mayor a
    menor). Devuelve listas de tuplas de ternas, una por punto."""
    h0 = h_orden[0]
    primero = tuple(frozenset(range(3 * i, 3 * i + 3)) for i in range(h0))
    if len(h_orden) == 1:
        yield [primero]
        return
    grupo = estabilizador(primero)
    reps = {}
    for c in conjuntos_de_ternas(h_orden[1], list(primero)):
        k = canonica(c, grupo)
        if k not in reps:
            reps[k] = c
    print(f'   ternas: {len(reps)} órbitas para el segundo punto (grupo de {len(grupo)})', flush=True)

    def rec(i, hechas, previas):
        if i == len(h_orden):
            yield list(hechas)
            return
        for c in conjuntos_de_ternas(h_orden[i], previas):
            yield from rec(i + 1, hechas + [c], previas + list(c))
    for c in reps.values():
        yield from rec(2, [primero, c], list(primero) + list(c))


# ------------------------------------------------------------------ pares

def emparejamientos(puntos, k, disponibles):
    """Conjuntos de k pares disjuntos de disponibles dentro de puntos."""
    puntos = sorted(puntos)
    out = []

    def rec(libres, k, elegidos):
        if k == 0:
            out.append(frozenset(elegidos))
            return
        if len(libres) < 2 * k:
            return
        a = libres[0]
        # a queda sin par (si sobran puntos) o se empareja con un b posterior
        if len(libres) - 1 >= 2 * k:
            rec(libres[1:], k, elegidos)
        for b in libres[1:]:
            e = frozenset((a, b))
            if e in disponibles:
                rec([x for x in libres if x not in e], k - 1, elegidos + [e])
    rec(puntos, k, [])
    return out


def completar(ternas_t, c_t, todas=False):
    """ternas_t[t]: ternas del punto t; c_t[t]: sus rectas (2,2). Busca los pares.
    Devuelve una solución (lista de conjuntos de pares por t) o None; con todas, la lista."""
    bloqueados = {frozenset(e) for x in (y for ts in ternas_t for y in ts) for e in combinations(sorted(x), 2)}
    disp = {e for e in PARES if e not in bloqueados}
    ops = []
    for t in range(NT):
        cubiertos = set().union(*ternas_t[t]) if ternas_t[t] else set()
        ops.append(emparejamientos(set(Q) - cubiertos, c_t[t], disp))
    # puntos iguales (mismas ternas y mismo c): se ordenan por índice de opción
    clase = [(tuple(sorted(tuple(sorted(x)) for x in ternas_t[t])), c_t[t]) for t in range(NT)]
    orden = sorted(range(NT), key=lambda t: (len(ops[t]), clase[t]))
    cand = Counter()            # puntos aún sin asignar que pueden usar cada par
    for t in range(NT):
        for e in set().union(*ops[t]) if ops[t] else set():
            cand[e] += 1
    mult = Counter()
    elegido = [None] * NT
    sols = []

    def rec(i):
        if i == len(orden):
            if all(x in (0, 2) for x in mult.values()):
                sols.append(list(elegido))
                return not todas
            return False
        t = orden[i]
        previo = None
        for s in range(i - 1, -1, -1):
            if clase[orden[s]] == clase[t]:
                previo = orden[s]
                break
        usables = set().union(*ops[t]) if ops[t] else set()
        for e in usables:
            cand[e] -= 1
        for k, M in enumerate(ops[t]):
            if previo is not None and k < elegido[previo][0]:
                continue
            if any(mult[e] >= 2 for e in M):
                continue
            # dos puntos de T comparten a lo sumo un par
            if any(elegido[s] is not None and len(M & elegido[s][1]) > 1 for s in range(NT)):
                continue
            for e in M:
                mult[e] += 1
            # un par con un solo punto y sin candidatos restantes no se completa
            ok = all(not (mult[e] == 1 and cand[e] == 0) for e in usables)
            if ok:
                elegido[t] = (k, M)
                if rec(i + 1):
                    return True
                elegido[t] = None
            for e in M:
                mult[e] -= 1
        for e in usables:
            cand[e] += 1
        return False

    rec(0)
    if todas:
        return [[x[1] for x in s] for s in sols]
    return [x[1] for x in sols[0]] if sols else None


# ------------------------------------------------------------------ control aparte

def verifica(ternas_t, pares_t, g):
    """Arma las rectas y controla: grados, dos rectas con a lo sumo un punto común y
    tipos (3,1) y (2,2) solamente. Q = 0..9, T = 10..18."""
    rectas = [set(x) | {NQ + t} for t in range(NT) for x in ternas_t[t]]
    por_par = {}
    for t in range(NT):
        for e in pares_t[t]:
            por_par.setdefault(e, []).append(t)
    for e, ts in por_par.items():
        assert len(ts) == 2, ('par en un solo punto: recta (2,1)', e, ts)
        rectas.append(set(e) | {NQ + t for t in ts})
    for L1, L2 in combinations(rectas, 2):
        assert len(L1 & L2) <= 1, ('dos puntos comunes', L1, L2)
    Qs = set(Q)
    for t in range(NT):
        c = sum(1 for L in rectas if NQ + t in L and len(L & Qs) == 2)
        h = sum(1 for L in rectas if NQ + t in L and len(L & Qs) == 3)
        assert (c, h) == tuple(g[t]), ('grados', t, c, h, g[t])
    return rectas


# ------------------------------------------------------------------ modos

@functools.lru_cache(None)
def perfiles_e(C2, H3):
    """Multiconjuntos de los e_q (ternas por q) en las estructuras con sum c_t = C2 y H3 ternas.
    Fuerza bruta sobre multiconjuntos de pares (d_q, e_q) con 2d + e <= 9 y d + 2e <= 9:
    las rectas por q son disjuntas fuera de q. Suma de d_q: C2. Suma de e_q: 3 H3."""
    ops = [(d, e) for d in range(10) for e in range(10) if 2 * d + e <= 9 and d + 2 * e <= 9]
    out = set()

    def rec(i, k, s1, s2, elegidos):
        if k == 0:
            if s1 == 0 and s2 == 0:
                out.add(tuple(sorted(Counter(e for _, e in elegidos).items())))
            return
        for j in range(i, len(ops)):
            d, e = ops[j]
            if d <= s1 and e <= s2 and 4 * k >= s1 and 4 * k >= s2:
                rec(j, k - 1, s1 - d, s2 - e, elegidos + [ops[j]])
    rec(0, NQ, C2, 3 * H3, [])
    return out


def buscar(g, voz=True, parar=False, filtro=False, trozo=None):
    """g: grados (c_t, h_t). Devuelve (estructuras de ternas, con pares, primera solución).
    Con filtro, salta los sistemas de ternas cuyos e_q no están en perfiles_e.
    Con trozo = (i, k), completa solo los sistemas de índice congruente con i módulo k."""
    orden = sorted(range(NT), key=lambda t: -g[t][1])
    h_orden = [g[t][1] for t in orden if g[t][1] > 0]
    con_ternas = [t for t in orden if g[t][1] > 0]
    vistos, hallados, primera = 0, 0, None
    validos = perfiles_e(sum(c for c, _ in g), sum(h for _, h in g)) if filtro else None
    if filtro and voz:
        print(f'   perfiles de e_q posibles: {sorted(validos)}', flush=True)
    saltados = 0
    t0 = time.time()
    for asign in sistemas(h_orden):
        ternas_t = [()] * NT
        for t, c in zip(con_ternas, asign):
            ternas_t[t] = c
        vistos += 1
        if trozo is not None and (vistos - 1) % trozo[1] != trozo[0]:
            saltados += 1
            continue
        if filtro:
            e = Counter(q for ts in asign for x in ts for q in x)
            if tuple(sorted(Counter(e[q] for q in Q).items())) not in validos:
                saltados += 1
                continue
        sol = completar(ternas_t, [x[0] for x in g])
        if sol is not None:
            verifica(ternas_t, sol, g)
            hallados += 1
            if primera is None:
                primera = (ternas_t, sol)
            if parar:
                break
        if voz and vistos % 2000 == 0:
            print(f'   {vistos} sistemas de ternas, {hallados} con pares ({time.time() - t0:.0f} s)', flush=True)
    if (filtro or trozo is not None) and voz:
        print(f'   {saltados} sistemas saltados, {vistos - saltados} completados', flush=True)
    return vistos, hallados, primera


def modo_caso(caso, filtro=False, trozo=None):
    g = CASOS[caso]
    t0 = time.time()
    print(f'caso {caso}: grados en T {g}' + (', con filtro de e_q' if filtro else '') +
          (f', trozo {trozo[0]} de {trozo[1]}' if trozo else ''), flush=True)
    vistos, hallados, primera = buscar(g, filtro=filtro, trozo=trozo)
    print(f'caso {caso}: {vistos} sistemas de ternas recorridos; {hallados} se completan con pares '
          f'({time.time() - t0:.0f} s)', flush=True)
    if primera:
        print('   primera estructura:', primera, flush=True)


def modo_control(semilla, cantidad):
    sys.path.insert(0, '.')
    import lema5_propio as lp
    rng = random.Random(semilla)
    Qs = set(Q)
    hechos = 0
    while hechos < cantidad:
        lleno = hechos % 2 == 1
        rectas = lp.al_azar(rng, lleno)
        g = lp.grados_de(rectas)
        H3 = sum(h for _, h in g)
        if H3 < 1 or sum(c for c, _ in g) < 2:
            continue
        ternas_t = [tuple(frozenset(L & Qs) for L in rectas if NQ + t in L and len(L & Qs) == 3)
                    for t in range(NT)]
        t0 = time.time()
        sol = completar(ternas_t, [c for c, _ in g])
        assert sol is not None, ('control con ternas fijas', g)
        verifica(ternas_t, sol, g)
        hechos += 1
        print(f'control {hechos}: grados en T {g}: con sus ternas, pares hallados y controlados '
              f'({time.time() - t0:.1f} s)', flush=True)


def modo_filtro_control(semilla, cantidad):
    """El filtro no debe descartar estructuras reales. Arma estructuras al azar y controla
    que el perfil de e_q de sus ternas esté en perfiles_e de sus sumas."""
    sys.path.insert(0, '.')
    import lema5_propio as lp
    rng = random.Random(semilla)
    Qs = set(Q)
    hechos, perfiles = 0, Counter()
    while hechos < cantidad:
        rectas = lp.al_azar(rng, hechos % 2 == 1)
        g = lp.grados_de(rectas)
        H3 = sum(h for _, h in g)
        if H3 < 1:
            continue
        e = Counter(q for L in rectas if len(L & Qs) == 3 for q in L & Qs)
        perfil = tuple(sorted(Counter(e[q] for q in Q).items()))
        assert perfil in perfiles_e(sum(c for c, _ in g), H3), ('el filtro descarta una estructura', g, perfil)
        perfiles[perfil] += 1
        hechos += 1
    print(f'filtro: {cantidad} estructuras al azar; el filtro acepta el perfil de cada una; '
          f'{len(perfiles)} perfiles distintos', flush=True)


# Patrones de grados con las mismas h_t que los casos A y B y otros c_t.
CRUCE = {
    'A': [[3, 3, 3, 3, 3, 3, 2, 2, 0], [4, 4, 4, 4, 4, 4, 2, 2, 0], [5, 5, 5, 5, 4, 4, 2, 2, 0]],
    'B': [[4, 4, 4, 4, 4, 2, 2, 2, 2]],
}


def modo_cruce(forma, tope_s):
    """Compara los dos métodos propios en patrones con las h_t del caso dado."""
    sys.path.insert(0, '.')
    import lema5_propio as lp
    hs = [h for _, h in CASOS[forma]]
    for cs in CRUCE[forma]:
        g = [(c, h) for c, h in zip(cs, hs)]
        t0 = time.time()
        r1 = lp.decide(g, tope_s)
        t1 = time.time()
        vistos, hallados, primera = buscar(g, voz=False, parar=True)
        r2 = 'sat' if hallados else 'unsat'
        if primera:
            verifica(primera[0], primera[1], g)
        acuerdo = 'acuerdo' if r1 == r2 else ('z3 sin decidir' if r1 == 'unknown' else 'DESACUERDO')
        print(f'cruce {forma}: grados {g}: z3 {r1} ({t1 - t0:.0f} s); búsqueda {r2} tras {vistos} '
              f'sistemas de ternas ({time.time() - t1:.0f} s): {acuerdo}', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'cruce':
        modo_cruce(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)
        sys.exit()
    if sys.argv[1] == 'caso':
        trozo = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 and sys.argv[3] == 'trozo' else None
        modo_caso(sys.argv[2], len(sys.argv) > 3 and sys.argv[3] == 'filtro', trozo)
    elif sys.argv[1] == 'control':
        modo_control(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'filtro_control':
        modo_filtro_control(int(sys.argv[2]), int(sys.argv[3]))
