"""Cuadrículas para v5 = (10, 9, 7, 17, 0, 0), con mi codificación z3. No usa segmentos/.

Modos:
  python3 v5_rejilla.py relajada [tope_s] [n,m,H3,C,H,V]
      Busca una cuadrícula relajada: reglas de MEZCLA, §1, con (R3′) y sin (R3″).
      Después busca una con (R3″) libre en la columna n - 1. Controla cada cuadrícula
      hallada con nucleo.verifica o con verifica_r3pp.
  python3 v5_rejilla.py sola tope_s n,m,H3,C,H,V
      Solo la cuadrícula relajada, sin la búsqueda con (R3″).
  python3 v5_rejilla.py fd tope_s n,m,H3,C,H,V
      Como relajada, con el solver QF_FD de z3. La codificación es la misma.
  python3 v5_rejilla.py autor archivo.log
      Lee la cuadrícula con (R3″) que imprime `intentos.py z3` y la controla con
      verifica_r3pp.

La codificación es la de comparar_z3.py, con una variable por celda y tipo. Agrega una
variable ut[i] por fila i <= m - 3: G_T^0 contiene (0, m - 3 - i, i). Con ut libre,
una a en (n - 1, i) es pura por (R3″).
"""
import sys
import time

import z3

import nucleo as nu

V5 = (10, 9, 7, 17, 0, 0)


def codificar(n, m, v, con_t, tope_s=None, fd=False):
    """fd: usa el solver QF_FD de z3 (booleanos y conteos). La codificación es la misma."""
    _, _, H3, C, H, V = v
    s = z3.SolverFor('QF_FD') if fd else z3.Solver()
    if tope_s:
        s.set('timeout', int(tope_s * 1000))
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
    ut = {i: (z3.Bool(f'ut_{i}') if con_t else z3.BoolVal(False)) for i in range(m - 2)}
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
                if j == n - 1 and d == nu.A_ and i <= m - 3:
                    op.append(ut[i])
                s.add(z3.Implies(b[j, i, d], z3.Or(op) if op else z3.BoolVal(False)))
        if j <= n - 3:
            s.add(z3.Implies(b[j, m - 1, nu.DW], z3.Not(u[j])))
    celdas = [(j, i) for j in range(n) for i in range(m)]
    for d, k in ((nu.DW, H3), (nu.WA, C), (nu.W_, H3 + C + H), (nu.A_, C + V)):
        s.add(z3.PbEq([(b[j, i, d], 1) for j, i in celdas], k))
    return s, b, ut


def verifica_r3pp(n, m, filas, v, UT):
    """Como nucleo.verifica, pero una a en (n - 1, i), con i <= m - 3 e i en UT, es pura
    por (R3″). Devuelve (S, K)."""
    S = {j for j in range(n) if filas[m - 1][j] == nu.DW}
    K = {j for j in range(n) if filas[m - 1][j] == nu.W_ and j <= n - 3}
    for i in range(m):
        for j in range(n):
            d = filas[i][j]
            assert d in nu.TIPOS and nu.permitido(n, m, j, i, d), ('altura, R4 o R5', j, i, d)
            der = filas[i][j + 1] if j + 1 < n else None
            aba = filas[i + 1][j] if i + 1 < m else None
            if der is not None:
                assert nu.r1(d, der), ('R1', j, i)
            if aba is not None:
                assert nu.r2(d, aba), ('R2', j, i)
            r3pp = j == n - 1 and d == nu.A_ and i <= m - 3 and i in UT
            assert r3pp or nu.pura(n, m, j, i, d, der, aba, j in K), ('R3', j, i)
    assert not (S & K) and all(j <= n - 3 for j in S)
    cuenta = {t: sum(f.count(t) for f in filas) for t in nu.TIPOS}
    _, _, H3, C, H, V = v
    assert (cuenta[nu.DW], cuenta[nu.WA], cuenta[nu.W_], cuenta[nu.A_]) == (H3, C, H3 + C + H, C + V), \
        ('conteo', cuenta, v)
    return S, K


def usa_r3pp(n, m, filas):
    """Filas i cuya celda (n - 1, i) es una a que no es pura sin (R3″)."""
    out = []
    for i in range(m):
        d = filas[i][n - 1]
        aba = filas[i + 1][n - 1] if i + 1 < m else None
        if d == nu.A_ and not nu.pura(n, m, n - 1, i, d, None, aba, False):
            out.append(i)
    return out


def modo_relajada(v, tope_s, clases=(False, True), fd=False):
    n, m = v[0], v[1]
    for con_t in clases:
        t0 = time.time()
        s, b, ut = codificar(n, m, v, con_t, tope_s, fd)
        r = s.check()
        nombre = 'con (R3″) libre' if con_t else 'relajada, sin (R3″)'
        if fd:
            nombre += ', solver QF_FD'
        print(f'{v}: cuadrícula {nombre}: {r} ({time.time() - t0:.0f} s)', flush=True)
        if r == z3.sat:
            mo = s.model()
            filas = [[next(d for d in nu.TIPOS if z3.is_true(mo.eval(b[j, i, d]))) for j in range(n)]
                     for i in range(m)]
            if con_t:
                UT = {i for i in range(m - 2) if z3.is_true(mo.eval(ut[i]))}
                verifica_r3pp(n, m, filas, v, UT)
                print(f'   controlada con verifica_r3pp; filas que usan (R3″): {usa_r3pp(n, m, filas)}',
                      flush=True)
            else:
                nu.verifica(n, m, filas, v)
                print('   controlada con nucleo.verifica', flush=True)
            a_entero = {x: k for k, x in nu.DE_ENTERO.items()}
            print('  ', ';'.join(''.join(str(a_entero[d]) for d in f) for f in filas), flush=True)


def modo_autor(archivo):
    """La línea de la cuadrícula tiene m filas de dígitos separadas por ';'."""
    n, m = V5[0], V5[1]
    for linea in open(archivo, encoding='utf-8'):
        x = linea.strip()
        if ';' in x and all(p.isdigit() and len(p) == n for p in x.split(';')):
            filas = [[nu.DE_ENTERO[int(c)] for c in p] for p in x.split(';')]
            assert len(filas) == m
            r3pp = usa_r3pp(n, m, filas)
            verifica_r3pp(n, m, filas, V5, set(r3pp))
            print(f'cuadrícula del autor para {V5}: válida con (R3″) en las filas {r3pp}', flush=True)
            try:
                nu.verifica(n, m, filas, V5)
                print('   también es relajada sin (R3″)', flush=True)
            except AssertionError as e:
                print(f'   sin (R3″) falla: {e}', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'relajada':
        tope = float(sys.argv[2]) if len(sys.argv) > 2 else None
        v = tuple(int(x) for x in sys.argv[3].split(',')) if len(sys.argv) > 3 else V5
        modo_relajada(v, tope)
    elif sys.argv[1] == 'sola':
        modo_relajada(tuple(int(x) for x in sys.argv[3].split(',')), float(sys.argv[2]), (False,))
    elif sys.argv[1] == 'fd':
        modo_relajada(tuple(int(x) for x in sys.argv[3].split(',')), float(sys.argv[2]), (False, True), True)
    elif sys.argv[1] == 'autor':
        modo_autor(sys.argv[2])
