"""Compara tres decisiones sobre una muestra de vectores: mi búsqueda exacta,
mezcla.relajado_q (z3 del autor) y una codificación z3 propia, escrita desde MEZCLA, §1.

La muestra mezcla vectores con cuadrícula y sin cuadrícula según mi búsqueda, dentro y
fuera de la región. Así controla los dos sentidos: que la búsqueda no apruebe vectores
sin cuadrícula y que no pierda cuadrículas que z3 halla.

Uso: python3 comparar_z3.py semilla por_par n,m [n,m ...]
     python3 comparar_z3.py muestra semilla por_par n,m [n,m ...]   (solo el sorteo, sin z3)
"""
import functools
import os
import random
import sys
import time
from math import comb

import z3

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import nucleo as nu  # noqa: E402
import mezcla as mz  # noqa: E402

h3 = functools.lru_cache(None)(nu.h3max_dp)


def z3_propio(n, m, v, tope=120000):
    """Codificación propia: una variable booleana por celda y tipo."""
    _, _, H3, C, H, V = v
    s = z3.Solver()
    s.set('timeout', tope)
    b = {}
    for j in range(n):
        for i in range(m):
            dom = [d for d in nu.TIPOS if nu.permitido(n, m, j, i, d)]
            for d in nu.TIPOS:
                b[j, i, d] = z3.Bool(f'b_{j}_{i}_{d[0]}{d[1]}')
                if d not in dom:
                    s.add(z3.Not(b[j, i, d]))
            s.add(z3.PbEq([(b[j, i, d], 1) for d in nu.TIPOS], 1))
    u = {j: z3.Bool(f'u_{j}') for j in range(n - 2)}
    for j in range(n):
        for i in range(m):
            for d in nu.TIPOS:
                if j + 1 < n:
                    for e in nu.TIPOS:
                        if not nu.r1(d, e):
                            s.add(z3.Not(z3.And(b[j, i, d], b[j + 1, i, e])))
                if i + 1 < m:
                    for e in nu.TIPOS:
                        if not nu.r2(d, e):
                            s.add(z3.Not(z3.And(b[j, i, d], b[j, i + 1, e])))
                if d == nu.CERO or nu.altura(n, m, j, i, d) == (0, 0):
                    continue
                op = []
                dw = nu.resta(d, nu.W_)
                if j + 1 < n and dw in nu.TIPOS:
                    op.append(b[j + 1, i, dw])
                da = nu.resta(d, nu.A_)
                if i + 1 < m and da in nu.TIPOS:
                    op.append(b[j, i + 1, da])
                if i == m - 1 and d == nu.W_ and j <= n - 3:
                    op.append(u[j])
                s.add(z3.Implies(b[j, i, d], z3.Or(op) if op else z3.BoolVal(False)))
        if j <= n - 3:
            s.add(z3.Implies(b[j, m - 1, nu.DW], z3.Not(u[j])))
    celdas = [(j, i) for j in range(n) for i in range(m)]
    for d, k in ((nu.DW, H3), (nu.WA, C), (nu.W_, H3 + C + H), (nu.A_, C + V)):
        s.add(z3.PbEq([(b[j, i, d], 1) for j, i in celdas], k))
    r = s.check()
    if r != z3.sat:
        return str(r)
    mo = s.model()
    filas = [[next(d for d in nu.TIPOS if z3.is_true(mo.eval(b[j, i, d]))) for j in range(n)]
             for i in range(m)]
    nu.verifica(n, m, filas, v)
    return 'sat'


def caja(n, m):
    """Vectores con H3, C >= 1, C + V <= binom(m, 2) y a lo sumo nm celdas no nulas.
    Incluye vectores fuera de la región: sirven para el sentido negativo."""
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            for H3 in range(1, n * m // 2 + 1):
                for H in range(0, n * m + 1):
                    if 2 * H3 + 3 * C + H + V <= n * m:
                        yield (n, m, H3, C, H, V)


def main(semilla, por_par, pares):
    rng = random.Random(semilla)
    tot = {'acuerdo': 0, 'desacuerdo': 0, 'unknown': 0}
    for n, m in pares:
        t0 = time.time()
        con, _ = nu.busqueda(n, m)
        todos = list(caja(n, m))
        si = [v for v in todos if v in con]
        no = [v for v in todos if v not in con]
        reg_no = [v for v in no if nu.en_region(v, h3)]
        assert not reg_no, ('vector de la región sin cuadrícula', reg_no[:3])
        # Vectores sin cuadrícula: la mitad cerca de la frontera (vecinos de uno con cuadrícula).
        cerca = [v for v in no if any((v[0], v[1], v[2] + a, v[3] + b, v[4] + c, v[5] + d) in con
                                       for a, b, c, d in ((-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0),
                                                          (0, 0, 0, -1), (0, 0, 1, 0), (0, 0, 0, 1)))]
        k = por_par // 2
        muestra = rng.sample(si, min(k, len(si))) + rng.sample(cerca, min(k // 2, len(cerca))) \
            + rng.sample(no, min(k - k // 2, len(no)))
        res = {'acuerdo': 0, 'desacuerdo': 0, 'unknown': 0}
        for v in muestra:
            dp = 'sat' if v in con else 'unsat'
            r1, _ = mz.relajado_q(*v, tope=120000)
            r2 = z3_propio(n, m, v)
            if 'unknown' in (r1, r2):
                res['unknown'] += 1
                print('UNKNOWN', v, dp, r1, r2, flush=True)
            elif r1 == r2 == dp:
                res['acuerdo'] += 1
            else:
                res['desacuerdo'] += 1
                print('DESACUERDO', v, 'búsqueda', dp, 'relajado_q', r1, 'z3 propio', r2, flush=True)
        for x in res:
            tot[x] += res[x]
        print(f'n={n} m={m}: caja {len(todos)}, con cuadrícula {len(si)}, sin {len(no)} '
              f'(ninguno de la región); muestra {len(muestra)}: {res} ({time.time() - t0:.1f} s)',
              flush=True)
    print('TOTAL', tot, flush=True)


def solo_muestra(semilla, por_par, pares):
    """Repite el sorteo de main sin z3. Cuenta los vectores con cuadrícula de la muestra."""
    rng = random.Random(semilla)
    total, con_total = 0, 0
    for n, m in pares:
        con, _ = nu.busqueda(n, m)
        todos = list(caja(n, m))
        si = [v for v in todos if v in con]
        no = [v for v in todos if v not in con]
        cerca = [v for v in no if any((v[0], v[1], v[2] + a, v[3] + b, v[4] + c, v[5] + d) in con
                                       for a, b, c, d in ((-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0),
                                                          (0, 0, 0, -1), (0, 0, 1, 0), (0, 0, 0, 1)))]
        k = por_par // 2
        a = rng.sample(si, min(k, len(si)))
        b = rng.sample(cerca, min(k // 2, len(cerca)))
        c = rng.sample(no, min(k - k // 2, len(no)))
        total += len(a) + len(b) + len(c)
        con_total += len(a)
        print(f'n={n} m={m}: muestra {len(a) + len(b) + len(c)}: {len(a)} con cuadrícula, '
              f'{len(b)} sin cuadrícula junto a la frontera, {len(c)} sin cuadrícula al azar', flush=True)
    print(f'muestra total {total}: {con_total} con cuadrícula y {total - con_total} sin', flush=True)


if __name__ == '__main__':
    args = sys.argv[1:]
    solo = args[0] == 'muestra'
    if solo:
        args = args[1:]
    semilla, por_par = int(args[0]), int(args[1])
    pares = [tuple(int(x) for x in a.split(',')) for a in args[2:]]
    (solo_muestra if solo else main)(semilla, por_par, pares)
