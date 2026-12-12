"""Lema 9 de INDUCCION.md: los pares libres de Q forman un grafo simple.

Para q en Q, sean d_q, e_q, h_q y v_q las rectas (2,2), (3,1), (2,1) y (1,2) por q.
Sea u_q = n - 1 - d_q - 2e_q - h_q. Es el grado de q en el grafo de pares libres.
Un par libre es un par de Q en una recta sin puntos de T.
Así (u_q) es la sucesión de grados de un grafo simple.
La cota (g') pide las condiciones del Lema 7 y además (u_q) gráfica.
Con carga nm, cada q cumple 2d_q + e_q + h_q + 2v_q = m.

Uso:
  python3 pares_libres.py                   controles y el vector (12, 13, 10, 31, 1, 0)
  python3 pares_libres.py n,m,H3,C,H,V ...  decide la cota (g') para cada vector
"""
import random
import sys

import no_realizables as nr
import realizables_m11 as rm

HUECO = (12, 13, 10, 31, 1, 0)


def grafica(seq):
    """Erdős y Gallai: True si seq es la sucesión de grados de un grafo simple."""
    d = sorted((x for x in seq if x > 0), reverse=True)
    if sum(d) % 2:
        return False
    for k in range(1, len(d) + 1):
        if sum(d[:k]) > k * (k - 1) + sum(min(x, k) for x in d[k:]):
            return False
    return True


def tipos(v):
    """Tipos (d, e, h, x, u) de un punto de Q y si la carga es nm.

    Con carga nm, x sale de la igualdad. Si no, x es el mayor posible:
    bajar x conserva las dos cotas y no cambia u."""
    n, m, H3, C, H, V = v
    llena = 3 * H3 + 4 * C + 2 * H + 2 * V == n * m
    out = []
    for d in range(min(2 * C, m // 2) + 1):
        for e in range(min(3 * H3, m) + 1):
            for h in range(min(2 * H, m) + 1):
                r, u = m - 2 * d - e - h, n - 1 - d - 2 * e - h
                if r < 0 or u < 0:
                    continue
                if llena and r % 2:
                    continue
                x = r // 2 if llena else min(r // 2, V)
                if x > V:
                    continue
                out.append((d, e, h, x, u))
    return out, llena


def sucesiones(v, tope=2_000_000):
    """Las sucesiones (u_q) posibles con las condiciones del Lema 7.

    Devuelve un conjunto de tuplas decrecientes de u_q > 0, o None si pasa el tope.
    Recorre los tipos en orden y elige cuántos puntos lleva cada uno.
    La suma de los d_q sale al final: n(n - 1) menos la suma de u_q, 2·3H3 y 2H."""
    n, m, H3, C, H, V = v
    su = n * (n - 1) - 2 * C - 6 * H3 - 2 * H
    if su < 0:
        return set()
    ts, llena = tipos(v)
    estados = {(0, 0, 0, 0, ())}
    for d, e, h, x, u in ts:
        nuevos = set(estados)
        for k, a, b, c, lam in estados:
            while True:
                k, a, b = k + 1, a + e, b + h
                c = c + x if llena else min(c + x, V)
                if u:
                    lam = tuple(sorted(lam + (u,), reverse=True))
                if k > n or a > 3 * H3 or b > 2 * H or c > V or sum(lam) > su:
                    break
                nuevos.add((k, a, b, c, lam))
        estados = nuevos
        if len(estados) > tope:
            return None
    return {lam for k, a, b, c, lam in estados
            if k == n and a == 3 * H3 and b == 2 * H and c == V and sum(lam) == su}


def cumple_g2(v, tope=2_000_000):
    """True si v cumple la cota (g'). None si la búsqueda pasa el tope."""
    s = sucesiones(v, tope)
    if s is None:
        return None
    return any(grafica(lam) for lam in s)


def controla_configuracion(v, mixtas):
    """Calcula u_q en una configuración real y lo compara con el grafo de pares libres."""
    n = v[0]
    d, e, h, x = ([0] * n for _ in range(4))
    cubiertos = set()
    for qs, ts in mixtas:
        tipo = (len(qs), len(ts))
        for q in qs:
            {(2, 2): d, (3, 1): e, (2, 1): h, (1, 2): x}[tipo][q] += 1
        cubiertos |= {(a, b) for a in qs for b in qs if a < b}
    u = [n - 1 - d[q] - 2 * e[q] - h[q] for q in range(n)]
    libres = [sum(1 for p in range(n) if p != q and (min(p, q), max(p, q)) not in cubiertos)
              for q in range(n)]
    assert u == libres, (v, u, libres)
    assert grafica(u)
    assert (sum(d), sum(e), sum(h), sum(x)) == (2 * v[3], 3 * v[2], 2 * v[4], v[5])
    return sorted((w for w in u if w), reverse=True)


def controles():
    # 1. Configuraciones reales: u_q coincide con el grafo de pares libres.
    for nombre, v, mixtas in (('v_A', rm.V_A, rm.MIXTAS_A), ('v_B', rm.V_B, rm.MIXTAS_B)):
        lam = controla_configuracion(v, mixtas)
        print(f'{nombre} = {v}: u_q > 0 = {lam}; gráfica; cota (g\'): {cumple_g2(v)}', flush=True)
        assert cumple_g2(v) is True
    # 2. Vectores conocidos: los que violan (g) violan (g').
    conocidos = [(10, 11, 8, 21, 0, 0), (19, 10, 54, 5, 4, 0), (19, 10, 54, 6, 2, 0), nr.V5]
    for v in conocidos:
        print(f'{v}: cota (g) {nr.cumple_g(v)}, cota (g\') {cumple_g2(v)}')
        assert nr.cumple_g(v) or cumple_g2(v) is False
    # 3. El vector sin cuadrícula de la base m = 13.
    s = sucesiones(HUECO)
    print(f'{HUECO}: cota (g) {nr.cumple_g(HUECO)}; sucesiones (u_q > 0) posibles: {sorted(s)}; '
          f'gráficas: {[lam for lam in s if grafica(lam)]}; cota (g\') {cumple_g2(HUECO)}')
    assert nr.cumple_g(HUECO) and s and cumple_g2(HUECO) is False
    # 4. Muestra al azar con suma de u_q <= 24: (g') implica (g).
    #    Cuenta los vectores que solo (g') descarta.
    rnd = random.Random(20261212)
    prob, solo, indecisos = 0, 0, 0
    while prob < 400:
        n, m = rnd.randint(5, 13), rnd.randint(4, 13)
        H3, C = rnd.randint(1, n * (n - 1) // 6), rnd.randint(1, m * (m - 1) // 2)
        H, V = rnd.randint(0, 6), rnd.randint(0, 6)
        v = (n, m, H3, C, H, V)
        resto = n * m - 3 * H3 - 4 * C - 2 * V
        if resto < 0 or 3 * H3 + C + H > n * (n - 1) // 2 or 2 * C + V > n * (m // 2):
            continue
        if rnd.random() < 0.5 and resto % 2 == 0:   # la mitad con carga nm
            v = (n, m, H3, C, resto // 2, V)
            if 3 * H3 + C + v[4] > n * (n - 1) // 2:
                continue
        if not 0 <= n * (n - 1) - 2 * C - 6 * H3 - 2 * v[4] <= 24:
            continue
        prob += 1
        g, g2 = nr.cumple_g(v), cumple_g2(v, 200_000)
        if g2 is None:
            indecisos += 1
            continue
        assert g or not g2, ('(g\') sin (g)', v)
        solo += g and not g2
    print(f'muestra: {prob} vectores; (g\') implica (g) en todos; {solo} cumplen (g) y violan (g\'); '
          f'{indecisos} pasan el tope')
    print('CONTROLES PASAN')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            v = tuple(int(x) for x in arg.split(','))
            s = sucesiones(v)
            print(v, 'cota (g)', nr.cumple_g(v), "cota (g')", cumple_g2(v),
                  'sucesiones', None if s is None else sorted(s)[:12])
    else:
        controles()
