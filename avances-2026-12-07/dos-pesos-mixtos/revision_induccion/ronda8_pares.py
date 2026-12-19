"""Ronda 8: el Lema 9 de INDUCCION.md, los pares libres. Programa propio de la revisión.

El Lema 9 toma u_q = n - 1 - d_q - 2e_q - h_q, con los datos del Lema 7. Dice que (u_q)
es la sucesión de grados de un grafo simple sobre Q. Sus aristas son los pares de Q en
rectas sin puntos de T. La cota (g') pide la cota (g) con (u_q) gráfica.

Mis herramientas:
- es_grafica: Havel y Hakimi. El modo 'grafica' la controla con todos los grafos de
  7 vértices.
- sucesiones: programación dinámica punto por punto. Cada punto toma una tupla
  (d, e, h, w) con las dos cotas del Lema 7. No usa la igualdad de la carga nm.
  El estado guarda las cuatro sumas y el multiconjunto de los u_q > 0. Al final pide
  las cuatro sumas exactas. No deduce la suma de los d_q de la suma de los u_q.
  Poda con cotas necesarias: lo que falta debe caber en los puntos que faltan.
- soluciones: los multiconjuntos de tuplas con las sumas exactas, por búsqueda en
  profundidad, con la misma poda.
- bruto: todos los multiconjuntos de n tuplas, sin poda, en vectores chicos.
- región y cota (g): nucleo.en_region (ronda 1) y lema7.g_dp (ronda 5), míos.
- configuraciones: espacios lineales al azar en el marco. El grafo sale de las rectas.
Solo los cruces importan código de segmentos/: pares_libres y no_realizables.

Modos:
  python3 ronda8_pares.py ejemplo
      El vector (12, 13, 10, 31, 1, 0): región, cota (g), tuplas por punto y sucesiones.
  python3 ronda8_pares.py grafica
      Havel y Hakimi y pares_libres.grafica contra todos los grafos de 7 vértices.
  python3 ronda8_pares.py formula
      v_A y v_B: el grafo de pares libres desde el espacio lineal entero.
  python3 ronda8_pares.py azar K semilla
      K configuraciones al azar en el marco: la fórmula de u_q y la cota (g') de los dos
      programas. La sucesión real debe estar entre las sucesiones calculadas.
      Controla también las cotas (b) a (f) de la región en cada configuración.
  python3 ronda8_pares.py cruce K semilla
      K vectores al azar de mi región, la mitad con carga nm, y los vectores del
      registro del autor: mis sucesiones contra las del autor y contra bruto.
      Controla también tipos() del autor.
  python3 ronda8_pares.py llenas m0 m1
      Toda mi región con carga nm, m0 <= m <= m1 y 4 <= n <= 2m + 3: mis sucesiones
      contra las del autor, tipos() y mi cota (g).
"""
import functools
import os
import random
import sys
import time
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb

import lema7
import nucleo as nu
import realizables_control as rc

SEG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos')
EJEMPLO = (12, 13, 10, 31, 1, 0)
h3 = functools.lru_cache(None)(nu.h3max_dp)


def autor():
    """Módulos del autor, solo para los cruces."""
    if SEG not in sys.path:
        sys.path.append(SEG)
    import no_realizables
    import pares_libres
    return pares_libres, no_realizables


# ------------------------------------------------------------------ gráficas

def es_grafica(seq):
    """Havel y Hakimi: True si seq es la sucesión de grados de un grafo simple."""
    assert all(x >= 0 for x in seq)
    d = sorted((x for x in seq if x > 0), reverse=True)
    while d:
        k = d.pop(0)
        if k > len(d):
            return False
        for i in range(k):
            d[i] -= 1
        d = sorted((x for x in d if x > 0), reverse=True)
    return True


def grados_de_grafos(N):
    """Las sucesiones de grados de todos los grafos simples con N vértices (código Gray)."""
    aristas = list(combinations(range(N), 2))
    grado = [0] * N
    vistas = {tuple(grado)}
    for i in range(1, 2 ** len(aristas)):
        b = (i & -i).bit_length() - 1
        a, c = aristas[b]
        s = 1 if (i ^ (i >> 1)) >> b & 1 else -1
        grado[a] += s
        grado[c] += s
        vistas.add(tuple(sorted(grado, reverse=True)))
    return vistas


# ------------------------------------------------------------------ tuplas y sucesiones

def objetivo(v):
    n, m, H3, C, H, V = v
    return (2 * C, 3 * H3, 2 * H, V)


def tuplas(v):
    """Tuplas (d, e, h, w) de un punto con las dos cotas del Lema 7.
    Quita las que pasan una suma pedida: no entran en ninguna solución."""
    n, m = v[0], v[1]
    obj = objetivo(v)
    out = []
    for d in range(m // 2 + 1):
        for e in range(m + 1):
            for h in range(m + 1):
                for w in range(m // 2 + 1):
                    t = (d, e, h, w)
                    if 2 * d + e + h + 2 * w <= m and d + 2 * e + h <= n - 1 \
                            and all(t[i] <= obj[i] for i in range(4)):
                        out.append(t)
    return out


def u_de(n, t):
    d, e, h, w = t
    return n - 1 - d - 2 * e - h


def holgura(m, t):
    """Lo que le falta a la tupla t para la igualdad en la primera cota."""
    return m - 2 * t[0] - t[1] - t[2] - 2 * t[3]


def sucesiones(v, tope=3_000_000):
    """Las sucesiones decrecientes de u_q > 0 que permite la cota (g). None si pasa el tope.
    Las tuplas van por holgura creciente. Un estado tiene un presupuesto de holgura:
    los puntos que faltan dan a lo sumo m cada uno en la primera cota. Solo prueba las
    tuplas que caben en ese presupuesto. Las demás no pasarían la poda."""
    n, m = v[0], v[1]
    obj = objetivo(v)
    tps = sorted(tuplas(v), key=lambda t: holgura(m, t))
    if not tps:
        return set()
    hol = [holgura(m, t) for t in tps]
    mx = [max(t[i] for t in tps) for i in range(4)]
    estados = {(0, 0, 0, 0, ())}
    for k in range(1, n + 1):
        r = n - k
        nuevos = set()
        for D, E, Hs, W, lam in estados:
            pres = (r + 1) * m - 2 * (obj[0] - D) - (obj[1] - E) - (obj[2] - Hs) - 2 * (obj[3] - W)
            for i, t in enumerate(tps):
                if hol[i] > pres:
                    break
                s = (D + t[0], E + t[1], Hs + t[2], W + t[3])
                f = [obj[i] - s[i] for i in range(4)]
                if min(f) < 0 or any(f[i] > r * mx[i] for i in range(4)):
                    continue
                if 2 * f[0] + f[1] + f[2] + 2 * f[3] > r * m or f[0] + 2 * f[1] + f[2] > r * (n - 1):
                    continue
                u = u_de(n, t)
                nuevos.add(s + ((tuple(sorted(lam + (u,), reverse=True)) if u else lam),))
        estados = nuevos
        if len(estados) > tope:
            return None
    return {x[4] for x in estados if x[:4] == obj}


def soluciones(v):
    """Todos los multiconjuntos de n tuplas con las sumas exactas, por búsqueda en profundidad.
    Las tuplas van en orden no decreciente de índice. Poda con las mismas cotas necesarias."""
    n, m = v[0], v[1]
    obj = objetivo(v)
    tps = tuplas(v)
    mx = [max(t[i] for t in tps) for i in range(4)]
    out = []

    def rec(i0, k, s, elegidas):
        if k == n:
            if tuple(s) == obj:
                out.append(tuple(elegidas))
            return
        r = n - k - 1
        for i in range(i0, len(tps)):
            t = tps[i]
            s2 = [s[j] + t[j] for j in range(4)]
            f = [obj[j] - s2[j] for j in range(4)]
            if min(f) < 0 or any(f[j] > r * mx[j] for j in range(4)):
                continue
            if 2 * f[0] + f[1] + f[2] + 2 * f[3] > r * m or f[0] + 2 * f[1] + f[2] > r * (n - 1):
                continue
            rec(i, k + 1, s2, elegidas + [t])

    rec(0, 0, [0, 0, 0, 0], [])
    return out


def bruto(v, limite=400_000):
    """Fuerza bruta sin poda. None si hay más de 'limite' multiconjuntos."""
    n = v[0]
    obj = objetivo(v)
    tps = tuplas(v)
    if comb(len(tps) + n - 1, n) > limite:
        return None
    out = set()
    for ms in combinations_with_replacement(tps, n):
        if tuple(sum(t[i] for t in ms) for i in range(4)) == obj:
            out.add(tuple(sorted((u_de(n, t) for t in ms if u_de(n, t) > 0), reverse=True)))
    return out


def cumple_b_a_f(v):
    """Las cotas (b) a (f) de la región, sin (a). Toda configuración del marco las cumple."""
    n, m, H3, C, H, V = v
    hm = h3(n, m, C, V)
    return (C + V <= comb(m, 2) and 2 * C + V <= n * (m // 2) and 3 * H3 + C + H <= comb(n, 2)
            and 3 * H3 + 4 * C + 2 * H + 2 * V <= n * m and hm is not None and hm >= H3)


def cumple_g2(v, tope=3_000_000):
    s = sucesiones(v, tope)
    return None if s is None else any(es_grafica(lam) for lam in s)


def multiconjunto(sol):
    return ' + '.join(f'{c}×{t}' for t, c in sorted(Counter(sol).items(), reverse=True))


# ------------------------------------------------------------------ configuraciones

def analiza(n, m, rectas):
    """Controla un espacio lineal en el marco y devuelve el vector, los u_q y los grados.
    Q = 0..n-1 y T = n..n+m-1. El grado de q cuenta los q' cuya recta con q no toca T."""
    Q, T = set(range(n)), set(range(n, n + m))
    recta_de = {}
    for L in rectas:
        assert len(L) >= 2
        for p in combinations(sorted(L), 2):
            assert p not in recta_de, ('par en dos rectas', p)
            recta_de[p] = L
    assert len(recta_de) == comb(n + m, 2)
    assert not any(Q | T <= L for L in rectas)
    tipo = {L: (len(L & Q), len(L & T)) for L in rectas}
    for a, b in tipo.values():
        if a >= 1 and b >= 1 and a + b >= 3:
            assert (a, b) in {(3, 1), (2, 2), (2, 1), (1, 2)}, (a, b)
    cuenta = Counter(tipo.values())
    v = (n, m, cuenta[(3, 1)], cuenta[(2, 2)], cuenta[(2, 1)], cuenta[(1, 2)])
    dat = [[0, 0, 0, 0] for _ in range(n)]
    pos = {(2, 2): 0, (3, 1): 1, (2, 1): 2, (1, 2): 3}
    for L, t in tipo.items():
        if t in pos:
            for q in L & Q:
                dat[q][pos[t]] += 1
    for d, e, h, w in dat:
        assert 2 * d + e + h + 2 * w <= m and d + 2 * e + h <= n - 1
    assert tuple(sum(x[i] for x in dat) for i in range(4)) == objetivo(v)
    u = [u_de(n, tuple(x)) for x in dat]
    grado = [sum(1 for p in range(n) if p != q and not (recta_de[(min(p, q), max(p, q))] & T))
             for q in range(n)]
    pav = max(len(L & Q) for L in rectas) <= 3
    return v, u, grado, pav


def configuracion(n, m, rnd, pav=True, llena=False, intentos=40):
    """Un espacio lineal al azar en el marco, con Q = 0..n-1 y T = n..n+m-1.

    1. Rectas al azar de cada forma: (3,1), (2,2), (2,1), (1,2), de Q y de T.
    2. Cubre los pares (q, t) con rectas mixtas, en orden al azar. Con llena, repite
       desde cero hasta cubrir todos: entonces no hay rectas (1,1) y la carga es nm.
    3. Agrega rectas de Q y de T al azar. No tocan pares (q, t).
    4. Completa con rectas de dos puntos.
    Sin pav, admite rectas de Q con cuatro puntos."""
    Q, T = list(range(n)), list(range(n, n + m))
    formas = [(3, 1), (2, 2), (2, 1), (1, 2), (3, 0), (0, 3), (0, 4)] + ([] if pav else [(4, 0), (4, 0)])
    for _ in range(intentos if llena else 1):
        cub, rectas = set(), []

        def pares(L):
            return [(min(a, b), max(a, b)) for a, b in combinations(L, 2)]

        def libre(L):
            return all(p not in cub for p in pares(L))

        def pon(L):
            cub.update(pares(L))
            rectas.append(frozenset(L))

        for _ in range(rnd.randint(0, (2 if llena else 8) * (n + m))):
            a, b = rnd.choice(formas)
            if a <= n and b <= m:
                L = rnd.sample(Q, a) + rnd.sample(T, b)
                if libre(L):
                    pon(L)
        if llena or rnd.random() < 0.7:
            pq = [(q, t) for q in Q for t in T]
            rnd.shuffle(pq)
            for q, t in pq:
                if (q, t) in cub:
                    continue
                ops = [[q, q2, t] for q2 in Q if q2 != q] + [[q, t, t2] for t2 in T if t2 != t]
                ops += [[q, q2, t, t2] for q2 in Q if q2 != q for t2 in T if t2 != t]
                ops += [[q, q2, q3, t] for q2, q3 in combinations([x for x in Q if x != q], 2)]
                ops = [L for L in ops if libre(L)]
                if ops:
                    pon(rnd.choice(ops))
            if llena and any((q, t) not in cub for q in Q for t in T):
                continue
        for _ in range(rnd.randint(0, 2 * (n + m))):
            a, b = rnd.choice([f for f in formas if f[0] == 0 or f[1] == 0])
            if a <= n and b <= m:
                L = rnd.sample(Q, a) + rnd.sample(T, b)
                if libre(L):
                    pon(L)
        for p in combinations(range(n + m), 2):
            if p not in cub:
                pon(p)
        return rectas
    return None


# ------------------------------------------------------------------ modos

def modo_ejemplo():
    v = EJEMPLO
    n, m, H3, C, H, V = v
    print(f'vector {v}')
    carga = 3 * H3 + 4 * C + 2 * H + 2 * V
    print(f'(b) C + V = {C + V} <= {comb(m, 2)}; (c) 2C + V = {2 * C + V} <= {n * (m // 2)}; '
          f'(d) 3H3 + C + H = {3 * H3 + C + H} <= {comb(n, 2)}; (e) carga = {carga}, nm = {n * m}; '
          f'(f) h3max = {h3(n, m, C, V)} >= {H3}')
    assert nu.en_region(v, h3)
    print('en mi región: sí')
    print(f'Lema 6: o(12) = {lema7.o_de(n)}, m·o = {m * lema7.o_de(n)} >= H3 = {H3}; descarta: {lema7.lema6(v)}')
    print(f'cota (g) con lema7.g_dp: {lema7.g_dp(v)}')
    assert not lema7.lema6(v) and lema7.g_dp(v)
    testigo = [(5, 3, 0, 0)] * 10 + [(6, 0, 1, 0)] * 2
    assert tuple(sum(t[i] for t in testigo) for i in range(4)) == objetivo(v)
    assert all(2 * d + e + h + 2 * w <= m and d + 2 * e + h <= n - 1 for d, e, h, w in testigo)
    print(f'testigo de (g), controlado a mano y aquí: {multiconjunto(testigo)}')
    tps = tuplas(v)
    justas = [t for t in tps if 2 * t[0] + t[1] + t[2] + 2 * t[3] == m]
    print(f'{len(tps)} tuplas (d, e, h, w) con las dos cotas; {len(justas)} justas en la primera: {justas}')
    sols = soluciones(v)
    print(f'multiconjuntos con las sumas exactas (sin usar la carga nm): {len(sols)}')
    for sol in sols:
        lam = tuple(sorted((u_de(n, t) for t in sol if u_de(n, t) > 0), reverse=True))
        print(f'  {multiconjunto(sol)}: u_q > 0 = {lam}; gráfica: {es_grafica(lam)}; '
              f'h_q <= H = 1: {max(t[2] for t in sol) <= H}')
    for sol in sols:
        assert all(2 * t[0] + t[1] + t[2] + 2 * t[3] == m for t in sol)
    s = sucesiones(v)
    print(f'mis sucesiones (programación dinámica): {sorted(s)}')
    lams = {tuple(sorted((u_de(n, t) for t in sol if u_de(n, t) > 0), reverse=True)) for sol in sols}
    assert lams == s
    print(f'gráficas: {[lam for lam in sorted(s) if es_grafica(lam)]}; mi cota (g\'): {cumple_g2(v)}')
    pl, nr = autor()
    sa = pl.sucesiones(v)
    print(f'cruce con el autor: pares_libres.sucesiones da {sorted(sa)}; igual: {sa == s}; '
          f'cumple_g2: {pl.cumple_g2(v)}; no_realizables.cumple_g: {nr.cumple_g(v)}')
    assert sa == s and pl.cumple_g2(v) is False and not cumple_g2(v)
    print('EJEMPLO: ningún vector realizable; coincide con la nota y con el autor')


def modo_grafica():
    t0 = time.time()
    N = 7
    vistas = grados_de_grafos(N)
    pl, _ = autor()
    total, si, dif_hh, dif_eg = 0, 0, 0, 0
    for c in combinations_with_replacement(range(N), N):
        seq = tuple(sorted(c, reverse=True))
        total += 1
        real = seq in vistas
        si += real
        dif_hh += es_grafica(seq) != real
        dif_eg += pl.grafica(seq) != real
    print(f'{N} vértices: {2 ** comb(N, 2)} grafos; {total} sucesiones decrecientes con valores 0 a {N - 1}; '
          f'{si} gráficas')
    print(f'diferencias: Havel y Hakimi {dif_hh}; pares_libres.grafica {dif_eg}')
    for seq in [(4, 4), (4, 3, 1), (3, 3, 1, 1), (3, 3, 2), (2, 2, 2), (3, 3, 3, 3), (1, 1)]:
        print(f'  {seq}: gráfica {seq + (0,) * (N - len(seq)) in vistas}')
    assert dif_hh == 0 and dif_eg == 0
    print(f'GRAFICA PASA ({time.time() - t0:.0f} s)')


def modo_formula():
    pl, nr = autor()
    for v, mixtas in rc.datos():
        n, m = v[0], v[1]
        _, _, rectas = rc.armar(n, m, mixtas)
        w, u, grado, pav = analiza(n, m, rectas)
        assert w == tuple(v) and u == grado and pav
        lam = tuple(sorted((x for x in u if x), reverse=True))
        print(f'{tuple(v)}: {len(rectas)} rectas; u_q = grado en el grafo de pares libres en los {n} puntos; '
              f'u_q > 0 = {lam}; aristas {sum(u) // 2}')
        s = sucesiones(tuple(v))
        assert lam in s and es_grafica(lam)
        print(f'  mi programación dinámica: {len(s)} sucesiones, incluye la real; mi (g\'): {cumple_g2(tuple(v))}; '
              f'cumple_g2 del autor: {pl.cumple_g2(tuple(v))}')
        assert cumple_g2(tuple(v)) and pl.cumple_g2(tuple(v)) is True
    print('FORMULA PASA')


def modo_azar(K, semilla):
    t0 = time.time()
    pl, nr = autor()
    rnd = random.Random(semilla)
    cuenta = Counter()
    vistos = set()
    tope = 200_000
    while cuenta['configuraciones'] < K:
        n, m = rnd.randint(4, 9), rnd.randint(2, 8)
        pav = rnd.random() < 0.85
        pide = cuenta['configuraciones'] % 2 == 0
        rectas = configuracion(n, m, rnd, pav, llena=pide)
        if rectas is None:
            cuenta['sin carga nm tras 40 intentos'] += 1
            continue
        v, u, grado, es_pav = analiza(n, m, rectas)
        assert u == grado, (v, u, grado)
        assert es_grafica(u)
        cuenta['configuraciones'] += 1
        cuenta['Q no pavimento'] += not es_pav
        llena = 3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5] == n * m
        assert llena or not pide
        cuenta['carga nm'] += llena
        assert cumple_b_a_f(v), v
        cuenta['cumplen (b) a (f)'] += 1
        cuenta['en mi región'] += nu.en_region(v, h3)
        cuenta['H3 = 0 o C = 0'] += v[2] == 0 or v[3] == 0
        vistos.add(v)
        lam = tuple(sorted((x for x in u if x), reverse=True))
        assert lema7.g_dp(v) and nr.cumple_g(v)
        s = sucesiones(v, tope)
        if s is None:
            cuenta['mi tope'] += 1
        else:
            assert lam in s, (v, lam)
            assert any(es_grafica(x) for x in s)
        sa = pl.sucesiones(v, tope)
        if sa is None:
            cuenta['tope del autor'] += 1
            continue
        assert lam in sa, (v, lam)
        assert pl.cumple_g2(v, tope) is True
        cuenta['cumple_g2 da True'] += 1
        cuenta['... con carga nm'] += llena
        cuenta['... con Q no pavimento'] += not es_pav
        if s is not None:
            assert s == sa
            cuenta['mismas sucesiones'] += 1
    print(f'semilla {semilla}: {dict(cuenta)}; vectores distintos {len(vistos)}')
    print(f'AZAR PASA ({time.time() - t0:.0f} s)')


def vector_azar(rnd, llena):
    """Un vector al azar de mi región con 4 <= n <= 10 y 2 <= m <= 10. Con llena, carga nm.
    Sin llena, H <= 4 y V <= 4: así la programación dinámica no explota."""
    while True:
        n, m = rnd.randint(4, 10), rnd.randint(2, 10)
        K = comb(m, 2)
        C = rnd.randint(1, K)
        V = rnd.randint(0, min(K - C, 6 if llena else 4))
        hm = h3(n, m, C, V)
        if hm is None or hm < 1:
            continue
        H3 = rnd.randint(1, hm)
        if llena:
            r = n * m - 3 * H3 - 4 * C - 2 * V
            if r < 0 or r % 2:
                continue
            H = r // 2
        else:
            H = rnd.randint(0, 4)
        v = (n, m, H3, C, H, V)
        if nu.en_region(v, h3):
            return v


def tipos_esperados(v):
    """Lo que debe dar tipos() del autor, desde mis tuplas y las cotas de su recorrido."""
    n, m, H3, C, H, V = v
    llena = 3 * H3 + 4 * C + 2 * H + 2 * V == n * m
    out = set()
    for d in range(m // 2 + 1):
        for e in range(m + 1):
            for h in range(m + 1):
                if d > min(2 * C, m // 2) or e > min(3 * H3, m) or h > min(2 * H, m):
                    continue
                r = m - 2 * d - e - h
                if r < 0 or d + 2 * e + h > n - 1:
                    continue
                if llena:
                    if r % 2 == 0 and r // 2 <= V:
                        out.add((d, e, h, r // 2, n - 1 - d - 2 * e - h))
                else:
                    out.add((d, e, h, min(r // 2, V), n - 1 - d - 2 * e - h))
    return out


def modo_cruce(K, semilla):
    t0 = time.time()
    pl, nr = autor()
    rnd = random.Random(semilla)
    conocidos = [(12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1), (10, 11, 8, 21, 0, 0),
                 (19, 10, 54, 5, 4, 0), (19, 10, 54, 6, 2, 0), (10, 9, 7, 17, 0, 0), EJEMPLO,
                 (12, 13, 9, 32, 0, 0), (14, 13, 10, 38, 0, 0), (16, 13, 12, 43, 0, 0)]
    cuenta = Counter()
    for v in conocidos:
        s, sa = sucesiones(v), pl.sucesiones(v)
        assert s == sa, v
        assert tipos_esperados(v) == set(pl.tipos(v)[0]), v
        g, g2 = lema7.g_dp(v), cumple_g2(v)
        print(f'{v}: (g) {g}; mi (g\') {g2}; autor {pl.cumple_g2(v)}; {len(s)} sucesiones, iguales')
        assert g2 == pl.cumple_g2(v)
    for k in range(K):
        llena = k % 2 == 0
        v = vector_azar(rnd, llena)
        cuenta['vectores'] += 1
        cuenta['carga nm'] += llena
        assert tipos_esperados(v) == set(pl.tipos(v)[0]), v
        s = sucesiones(v, 200_000)
        sa = pl.sucesiones(v, 200_000)
        if s is None or sa is None:
            cuenta['tope'] += 1
            continue
        assert s == sa, (v, sorted(s ^ sa)[:5])
        cuenta['mismas sucesiones'] += 1
        g = lema7.g_dp(v)
        assert g == bool(s), v
        g2 = any(es_grafica(x) for x in s)
        assert g2 == pl.cumple_g2(v, 200_000), v
        cuenta['cumplen (g)'] += g
        cuenta['cumplen (g) y no (g\')'] += g and not g2
        if g and not g2:
            cuenta['... con carga nm'] += llena
        b = bruto(v)
        if b is not None:
            assert b == s, v
            cuenta['con bruto'] += 1
    print(f'semilla {semilla}: {dict(cuenta)}')
    print(f'CRUCE PASA ({time.time() - t0:.0f} s)')


def llenas(n, m):
    """Los vectores de mi región con carga nm, desde las cotas de nucleo.region_iter."""
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            if 2 * C + V > n * (m // 2):
                continue
            hm = h3(n, m, C, V)
            if hm is None:
                continue
            for H3 in range(1, hm + 1):
                r = n * m - 4 * C - 2 * V - 3 * H3
                if r < 0 or r % 2:
                    continue
                v = (n, m, H3, C, r // 2, V)
                if nu.en_region(v, h3):
                    yield v


def modo_llenas(m0, m1):
    """Toda la base con carga nm, con m0 <= m <= m1 y 4 <= n <= 2m + 3:
    mis sucesiones contra las del autor, y mi cota (g) contra la existencia de sucesiones."""
    pl, _ = autor()
    for m in range(m0, m1 + 1):
        t0 = time.time()
        cuenta = Counter()
        ejemplos = []
        for n in range(4, 2 * m + 4):
            for v in llenas(n, m):
                cuenta['vectores'] += 1
                assert tipos_esperados(v) == set(pl.tipos(v)[0]), v
                s, sa = sucesiones(v), pl.sucesiones(v)
                assert s is not None and sa is not None and s == sa, v
                g = lema7.g_dp(v)
                assert g == bool(s), v
                g2 = any(es_grafica(x) for x in s)
                assert g2 == pl.cumple_g2(v), v
                cuenta['sin (g)'] += not g
                if g and not g2:
                    cuenta['con (g) y sin (g\')'] += 1
                    if len(ejemplos) < 3:
                        ejemplos.append(v)
        print(f'm = {m}, 4 <= n <= {2 * m + 3}, carga nm: {dict(cuenta)}; ejemplos {ejemplos} '
              f'({time.time() - t0:.0f} s)', flush=True)
    print('LLENAS PASA')


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'ejemplo'
    if modo == 'ejemplo':
        modo_ejemplo()
    elif modo == 'grafica':
        modo_grafica()
    elif modo == 'formula':
        modo_formula()
    elif modo == 'azar':
        modo_azar(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'cruce':
        modo_cruce(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'llenas':
        modo_llenas(int(sys.argv[2]), int(sys.argv[3]))
    else:
        sys.exit(__doc__)
