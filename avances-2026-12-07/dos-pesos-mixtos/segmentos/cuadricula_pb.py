"""Búsqueda de cuadrículas con variables booleanas (INDUCCION.md, §4).

Copia las reglas de mezcla.grilla. Cada celda tiene una variable por tipo posible.
Una restricción pseudobooleana pide un solo tipo por celda. Los conteos también son
pseudobooleanos. Resuelve el solver SAT de z3 (lógica QF_FD). Es mucho más rápido que
la codificación con enteros de mezcla.py.

Dos clases:
  relajado_q   cuadrícula única relajada: unidades de G_Q^0, sin (R3″);
  partido      eje partido Γ(m1, m2) estándar con σ = 0 (MEZCLA, §1).

La prueba no depende de este código. induccion.controla controla la cuadrícula relajada.
controla_partido controla el eje partido con mezcla.verifica_grilla.

Uso:
  python3 cuadricula_pb.py relajado_q n,m,H3,C,H,V ...
  python3 cuadricula_pb.py partido n,m,H3,C,H,V ...
"""
import sys
import time

import z3

import mezcla as mz

TIP, HOR, VER, resta = mz.TIP, mz.HOR, mz.VER, mz.resta


def grilla(s, nom, n, m, cols2w, UQ=None):
    """Agrega una cuadrícula n x m al solver s. Fila 0 arriba. Devuelve (dominios, variables).

    Sin UQ: reglas estándar, con 2w abajo solo en cols2w.
    Con UQ (lista de Bool): una w de abajo en la columna j <= n - 3 es pura si UQ[j].
    Un 2w de abajo pide que UQ[j] sea falso.
    """
    dom = {}
    for j in range(n):
        for i in range(m):
            hA, hB = n - 1 - j, m - 1 - i
            D = {t for t in range(5)
                 if hA - TIP[t][0] >= 0 and hA - TIP[t][0] + hB - TIP[t][1] >= 0}
            if j == n - 1:
                D &= {0, 1}
            if i == m - 1:
                D &= {0, 2, 4} if UQ is not None else {0, 2} | ({4} if j in cols2w else set())
            dom[j, i] = D
    ctx = s.ctx
    x = {(j, i, t): z3.Bool(f'{nom}{j}_{i}_{t}', ctx) for (j, i), D in dom.items() for t in D}
    X = lambda j, i, t: x.get((j, i, t), z3.BoolVal(False, ctx))
    for (j, i), D in dom.items():
        s.add(z3.PbEq([(x[j, i, t], 1) for t in D], 1))
        hA, hB = n - 1 - j, m - 1 - i
        if UQ is not None and i == m - 1 and 4 in D:
            s.add(z3.Implies(x[j, i, 4], z3.Not(UQ[j])))
        # Pureza: (R3), y (R3′) con UQ.
        for t in D - {0}:
            if (hA - TIP[t][0], hB - TIP[t][1]) == (0, 0):
                continue
            op = []
            r = resta(t, 1, 0)
            if r is not None and j + 1 < n:
                op.append(X(j + 1, i, r))
            r = resta(t, 0, 1)
            if r is not None and i + 1 < m:
                op.append(X(j, i + 1, r))
            if UQ is not None and i == m - 1 and t == 2 and j <= n - 3:
                op.append(UQ[j])
            s.add(z3.Or([z3.Not(x[j, i, t])] + op))
        # Monotonía: (R1) con la vecina de la derecha, (R2) con la de abajo.
        if j + 1 < n:
            for a in D:
                for b in dom[j + 1, i]:
                    if (a, b) not in HOR:
                        s.add(z3.Or(z3.Not(x[j, i, a]), z3.Not(x[j + 1, i, b])))
        if i + 1 < m:
            for a in D:
                for b in dom[j, i + 1]:
                    if (a, b) not in VER:
                        s.add(z3.Or(z3.Not(x[j, i, a]), z3.Not(x[j, i + 1, b])))
    return dom, x


def conteos(s, grillas, H3, C, H, V):
    cnt = lambda t: [(x[k], 1) for dom, x in grillas for k in x if k[2] == t]
    s.add(z3.PbEq(cnt(4), H3), z3.PbEq(cnt(3), C),
          z3.PbEq(cnt(2), H3 + C + H), z3.PbEq(cnt(1), C + V))


def filas(mo, g, n, m):
    dom, x = g
    return [[next(t for t in dom[j, i] if z3.is_true(mo.eval(x[j, i, t]))) for j in range(n)]
            for i in range(m)]


def solver(tope_s):
    """Un solver nuevo en un contexto nuevo: cada búsqueda empieza sin estado previo."""
    s = z3.SolverFor('QF_FD', ctx=z3.Context())
    s.set('timeout', int(tope_s * 1000))
    return s


def relajado_q(n, m, H3, C, H, V, tope_s=600):
    """Cuadrícula única relajada. Devuelve ('sat', filas) o (resultado, None)."""
    s = solver(tope_s)
    UQ = [z3.Bool(f'uq{j}', s.ctx) for j in range(n)]
    g = grilla(s, 'a', n, m, set(), UQ)
    conteos(s, [g], H3, C, H, V)
    r = s.check()
    if r != z3.sat:
        return str(r), None
    return 'sat', filas(s.model(), g, n, m)


def partido(n, m, H3, C, H, V, tope_s=600):
    """Eje partido estándar con σ = 0, como mezcla.partido con sigmas=(0,).
    Devuelve ('sat', (m1, q1, q2, filas1, filas2)) o (resultado, None)."""
    r3 = n // 3
    hubo_tope = False
    for m1 in range(m - 1, 0, -1):
        for q1 in range(min(H3, r3), -1, -1):
            for q2 in range(min(H3 - q1, max(r3 - 1, 0)), -1, -1):
                s = solver(tope_s)
                g1 = grilla(s, 'a', n, m1, {3 * t for t in range(q1)})
                g2 = grilla(s, 'b', n, m - m1, {3 * u for u in range(q2)})
                conteos(s, [g1, g2], H3, C, H, V)
                r = s.check()
                if r == z3.sat:
                    mo = s.model()
                    return 'sat', (m1, q1, q2, filas(mo, g1, n, m1), filas(mo, g2, n, m - m1))
                if r != z3.unsat:
                    hubo_tope = True
    return ('unknown' if hubo_tope else 'unsat'), None


def controla_partido(v, dat):
    """Controla un eje partido sin z3: datos del Lema de Dos Caras, reglas y conteo."""
    n, m, H3, C, H, V = v
    m1, q1, q2, f1, f2 = dat
    assert 1 <= m1 <= m - 1 and len(f1) == m1 and len(f2) == m - m1
    assert q1 <= n // 3 and (q2 == 0 or q2 <= n // 3 - 1) and q1 + q2 <= H3
    k1 = mz.verifica_grilla(n, m1, f1, {3 * t for t in range(q1)})
    k2 = mz.verifica_grilla(n, m - m1, f2, {3 * u for u in range(q2)})
    mz.verifica_conteo(k1 + k2, v)
    return True


if __name__ == '__main__':
    clase = sys.argv[1]
    for arg in sys.argv[2:]:
        v = tuple(int(a) for a in arg.split(','))
        t0 = time.time()
        r, dat = (relajado_q if clase == 'relajado_q' else partido)(*v)
        print(f'{clase} {v}: {r} ({time.time() - t0:.0f} s)', flush=True)
        if dat is None:
            continue
        if clase == 'relajado_q':
            import induccion as ind
            ind.controla(v, dat)
            grillas = [dat]
        else:
            controla_partido(v, dat)
            print(f'  m1 = {dat[0]}, q1 = {dat[1]}, q2 = {dat[2]}, σ = 0; controlado')
            grillas = [dat[3], dat[4]]
        for g in grillas:
            for f in g:
                print('  ' + ' '.join(f'{mz.NOM[t]:>3}' for t in f))
            print()
