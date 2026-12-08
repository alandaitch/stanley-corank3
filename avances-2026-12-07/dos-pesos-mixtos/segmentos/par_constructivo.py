"""Teorema P: construcción explícita de DS' desde un perfil por punto (n par, H = V = 0).

Perfil: lista de (k_q, x_q), q en Q, con 2k + 3x <= m y k <= n - 1.
Paso 1: emparejar los q de igual paridad de k; s = (k + k')/2.
Paso 2: movidas que no suben el desperdicio (a lo sumo una G).
Paso 3: orden de los pares (U primero en orden creciente de E).
Paso 4: disposición máxima por tipo.
Paso 5: quitar ternas de izquierda a derecha.
Devuelve un dict con el formato de ds_prima.construir2.

Uso: python3 par_constructivo.py NMIN NMAX MMAX [MMIN]
Recorre todo multiconjunto de k (k <= min(n-1, m//2)) y todo V3 factible.
"""
import sys


class Falla(Exception):
    pass


def tipo(m, s):
    E = m - 2 * s
    r = E % 3
    if r == 0:
        return 'Z'
    if r == 1:
        return 'U'
    return 'G' if s >= 1 else 'F'


DESP = {'Z': 0, 'U': 2, 'G': 1, 'F': 4}


def emparejar(perfil):
    imp = [q for q in perfil if q[0] % 2 == 1]
    par = [q for q in perfil if q[0] % 2 == 0]
    pares = []
    for grupo in (imp, par):
        grupo = sorted(grupo)
        for i in range(0, len(grupo) - 1, 2):
            pares.append((grupo[i], grupo[i + 1]))
    resto = [g for g in (imp, par) if len(g) % 2 == 1]
    return pares, resto


def normalizar(m, S, ss):
    """Movidas M1 y M2. ss: lista de s por par. Devuelve la lista nueva."""
    ss = list(ss)
    while True:
        gs = [i for i, s in enumerate(ss) if tipo(m, s) == 'G']
        if len(gs) < 2:
            break
        i, j = gs[0], gs[1]
        ss[i] -= 1
        ss[j] += 1
        if not (0 <= ss[i] <= S and 0 <= ss[j] <= S):
            raise Falla('M1 fuera de rango')
    return ss


def ordenar(m, ss, libre):
    """Devuelve el orden de los pares y aplica M2 si hace falta."""
    E = lambda s: m - 2 * s
    ts = [tipo(m, s) for s in ss]
    us = [i for i, t in enumerate(ts) if t == 'U']
    gs = [i for i, t in enumerate(ts) if t == 'G']
    resto = [i for i, t in enumerate(ts) if t in 'ZF']
    us.sort(key=lambda i: E(ss[i]))
    if not gs:
        return us + resto
    g = gs[0]
    if resto or libre:
        return us + [g] + resto
    mayores = [i for i in us if E(ss[i]) > E(ss[g])]
    if mayores:
        menores = [i for i in us if E(ss[i]) < E(ss[g])]
        return menores + [g] + mayores
    return None  # pide M2


def construir_par(m, s, t, quitar):
    """Disposición máxima de un par; quitar cuenta ternas a sacar (izq. a der.)."""
    E = m - 2 * s
    if t == 'Z':
        L = dict(ct=E // 3, v=0, z=0, ga=0)
        R = dict(ct=E // 3, v=0, z=0, ga=0)
        g = 0
    elif t == 'U':
        L = dict(ct=(E - 1) // 3, v=0, z=1, ga=0)
        R = dict(ct=(E - 1) // 3, v=0, z=1, ga=0)
        g = 0
    elif t == 'G':
        L = dict(ct=(E - 2) // 3, v=1, z=0, ga=0)
        R = dict(ct=(E - 2) // 3, v=0, z=1, ga=1)
        g = 1
    elif t in ('F', 'Gsin'):
        L = dict(ct=(E - 2) // 3, v=0, z=2, ga=0)
        R = dict(ct=(E - 2) // 3, v=0, z=2, ga=0)
        g = 0
    return L, R, g


def resolver_perfil(n, m, perfil):
    if n % 2 == 1:
        raise Falla('n impar: no implementado')
    p = n // 2
    S = m // 2
    C2 = sum(k for k, x in perfil)
    V3 = sum(x for k, x in perfil)
    C = C2 // 2
    pares, resto = emparejar(perfil)
    assert not resto
    ss = [(a[0] + b[0]) // 2 for a, b in pares]
    ss = normalizar(m, S, ss)
    orden = [0] if p == 1 else ordenar(m, ss, libre=False)
    if orden is None:
        ts = [tipo(m, s) for s in ss]
        g = ts.index('G')
        u = max((i for i, t in enumerate(ts) if t == 'U'), key=lambda i: ss[i])
        ss[g] += 1
        ss[u] -= 1
        if tipo(m, ss[g]) != 'Z' or tipo(m, ss[u]) != 'Z' or ss[u] < 0 or ss[g] > S:
            raise Falla('M2')
        orden = ordenar(m, ss, libre=False)
    ss = [ss[i] for i in orden]
    ts = [tipo(m, s) for s in ss]
    if p == 1 and ts[0] == 'G':
        ts[0] = 'Gsin'
    cols = []
    gk = []
    for s, t in zip(ss, ts):
        L, R, g = construir_par(m, s, t, 0)
        cols += [L, R]
        gk.append(g)
    tmax = sum(c['ct'] + c['ga'] for c in cols)
    sobra = tmax - V3
    if sobra < 0:
        raise Falla('faltan ternas', tmax, V3)
    # quitar de izquierda a derecha
    j = 0
    while sobra > 0:
        c = cols[j]
        if c['ct'] > 0:
            q = min(c['ct'], sobra)
            c['ct'] -= q
            c['z'] += 3 * q
            sobra -= q
            continue
        if c['ga'] == 1:
            # vaciar el colgante de R_k y la vertical de L_k
            k = j // 2
            c['ga'] = 0
            c['z'] += 1  # la celda 2a pasa a 0; la zona baja 2 filas
            Lc = cols[2 * k]
            Lc['v'] -= 1
            Lc['z'] += 2
            gk[k] = 0
            sobra -= 1
            continue
        j += 1
        if j >= len(cols):
            raise Falla('no alcanza para quitar')
    sol = dict(n=n, m=m, s=ss, h=[0] * p, t=[0] * p, g=gk,
               ct=[c['ct'] for c in cols], ga=[c['ga'] for c in cols],
               c=[c['ct'] + c['ga'] for c in cols], v=[c['v'] for c in cols],
               z=[c['z'] for c in cols], es=0, ew=0, gl=0)
    return sol


if __name__ == '__main__':
    from ds_prima import construir2
    from ds_alineada import verificar
    import itertools
    import time
    nmin, nmax, mmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    mmin = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    total = 0
    vistos = set()
    t0 = time.time()
    for n in range(nmin, nmax + 1, 2):
        for m in range(mmin, mmax + 1):
            ks = range(0, min(n - 1, m // 2) + 1)
            cuenta = 0
            for kk in itertools.combinations_with_replacement(ks, n):
                C2 = sum(kk)
                if C2 % 2 or C2 == 0:
                    continue
                xmax = [(m - 2 * k) // 3 for k in kk]
                for V3 in range(1, sum(xmax) + 1):
                    # reparto de ternas: voraz (no influye en el algoritmo)
                    resto, perfil = V3, []
                    for k, xm in zip(kk, xmax):
                        x = min(xm, resto)
                        resto -= x
                        perfil.append((k, x))
                    sol = resolver_perfil(n, m, perfil)
                    clave = (n, m, tuple(sol['s']), tuple(sol['g']), tuple(sol['ct']), tuple(sol['v']),
                             tuple(sol['z']), tuple(sol['ga']))
                    cuenta += 1
                    if clave in vistos:
                        continue
                    vistos.add(clave)
                    P = construir2(sol)
                    verificar(P, n, m, 0, C2 // 2, 0, V3, sol)
            total += cuenta
            print('n', n, 'm', m, 'casos', cuenta, 'soluciones distintas', len(vistos),
                  round(time.time() - t0, 1), flush=True)
    print('TOTAL casos', total, 'soluciones verificadas', len(vistos))
