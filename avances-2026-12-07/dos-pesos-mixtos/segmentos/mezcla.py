"""Exploración de la mezcla de rectas (3,1) y (2,2) con dos pesos w >= a.

Ver MEZCLA.md. Vector (n, m, H3, C, H, V): n puntos de peso w, m de peso a,
H3 rectas (3,1), C rectas (2,2), H rectas (2,1) y V rectas (1,2).

Modos:
  una V...            cuadrícula única con las reglas estándar (z3)
  partido V...        eje partido Gamma(m1, m2) con las reglas estándar (z3)
  relajado V...       cuadrícula única con unidades libres de G_Q^0 y G_T^0 (z3)
  realiza V... [TOPE] busca rectas mixtas con esos tipos que se corten en a lo sumo un punto
                      (TOPE en milisegundos; vale también para una, partido y relajado)
  mapa NMIN NMAX MMIN MMAX [H3MIN H3MAX]   recorre los vectores y clasifica cada uno (ver modo_mapa)
  obstaculo           controla la configuración de la Proposición 4 y su cuadrícula con una unidad
  ideal               construye y controla ideales 3D de configuraciones realizables
  m2 NMAX             controla la construcción del Teorema 8 (m = 2) con n <= NMAX
  ideal_m2            ideales 3D del Teorema 8 sobre configuraciones realizables
  pavimento NMAX      controla el Lema 5 (patrones de unidades con Q pavimento)
  unica LOG...        para cada vector de clase eje en los registros: cuadrícula única
                      con unidades de G_Q^0 y sin (R3″)
Necesita z3 (paquete z3-solver).
"""
import sys
from collections import Counter
import z3

# Tipos de rebaja: forma alpha w + beta a.
TIP = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]        # 0, a, w, w+a, 2w
NOM = ['0', 'a', 'w', 'w+a', '2w']


def le0(A, B):
    """A w + B a <= 0 para todo w >= a >= 0."""
    return A <= 0 and A + B <= 0


HOR = {(s, t) for s in range(5) for t in range(5)
       if le0(TIP[s][0] - TIP[t][0] - 1, TIP[s][1] - TIP[t][1])}
VER = {(s, t) for s in range(5) for t in range(5)
       if le0(TIP[s][0] - TIP[t][0], TIP[s][1] - TIP[t][1] - 1)}


def resta(s, A, B):
    x = (TIP[s][0] - A, TIP[s][1] - B)
    return TIP.index(x) if x in TIP else None


def grilla(s, nom, n, m, cols2w, UQ=None, UT=None):
    """Agrega al solver una cuadrícula n x m (fila 0 arriba, fila m-1 abajo).

    Reglas estándar (SEGMENTOS, §1; TRES_MAS_UNO, Lema 2): monotonía, pureza dentro
    de la cuadrícula, columna n-1 con rebajas <= a, fila de abajo en {0, w, 2w} con 2w
    solo en cols2w. Con UQ y UT (listas de Bool) se agregan las unidades libres:
    una w de la fila de abajo es pura si G_Q^0 contiene la unidad de su columna,
    un 2w exige que la omita, y una a de la columna n-1 es pura si G_T^0 contiene
    la unidad de su fila.
    """
    d = [[z3.Int(f'{nom}{j}_{i}') for i in range(m)] for j in range(n)]
    es = lambda j, i, t: d[j][i] == t
    for j in range(n):
        for i in range(m):
            hA, hB = n - 1 - j, m - 1 - i
            dom = {t for t in range(5)
                   if hA - TIP[t][0] >= 0 and hA - TIP[t][0] + hB - TIP[t][1] >= 0}
            if j == n - 1:
                dom &= {0, 1}
            if i == m - 1:
                if UQ is None:
                    dom &= {0, 2} | ({4} if j in cols2w else set())
                else:
                    dom &= {0, 2, 4}
                    if 4 in dom:
                        s.add(z3.Implies(es(j, i, 4), z3.Not(UQ[j])))
            s.add(z3.Or([es(j, i, t) for t in dom]))
            for t in dom - {0}:
                if (hA - TIP[t][0], hB - TIP[t][1]) == (0, 0):
                    continue
                op = []
                r = resta(t, 1, 0)
                if r is not None and j + 1 < n:
                    op.append(es(j + 1, i, r))
                r = resta(t, 0, 1)
                if r is not None and i + 1 < m:
                    op.append(es(j, i + 1, r))
                if UQ is not None and i == m - 1 and t == 2 and j <= n - 3:
                    op.append(UQ[j])
                if UT is not None and j == n - 1 and t == 1 and i <= m - 3:
                    op.append(UT[i])
                s.add(z3.Implies(es(j, i, t), z3.Or(op) if op else z3.BoolVal(False)))
            if j + 1 < n:
                s.add(z3.Or([z3.And(es(j, i, x), es(j + 1, i, y)) for x, y in HOR]))
            if i + 1 < m:
                s.add(z3.Or([z3.And(es(j, i, x), es(j, i + 1, y)) for x, y in VER]))
    return [d[j][i] for j in range(n) for i in range(m)], d


def verifica_grilla(n, m, filas, cols2w, UQ=()):
    """Control directo, sin z3, de (R1) a (R5) y de (R3′) con las unidades UQ, sobre formas.
    Devuelve el conteo de tipos."""
    D = lambda j, i: TIP[filas[i][j]]
    for i in range(m):
        for j in range(n):
            al, be = D(j, i)
            A, B = n - 1 - j - al, m - 1 - i - be
            assert A >= 0 and A + B >= 0, ('altura', j, i)
            if j == n - 1:
                assert (al, be) in ((0, 0), (0, 1)), ('R4', j, i)
            if i == m - 1:
                assert (al, be) in ((0, 0), (1, 0), (2, 0)), ('R5', j, i)
                if (al, be) == (2, 0):
                    assert j in cols2w and j not in UQ, ('R5, 2w', j)
            if j + 1 < n:
                assert le0(al - D(j + 1, i)[0] - 1, be - D(j + 1, i)[1]), ('R1', j, i)
            if i + 1 < m:
                assert le0(al - D(j, i + 1)[0], be - D(j, i + 1)[1] - 1), ('R2', j, i)
            if (al, be) != (0, 0) and (A, B) != (0, 0):
                assert ((j + 1 < n and D(j + 1, i) == (al - 1, be))
                        or (i + 1 < m and D(j, i + 1) == (al, be - 1))
                        or (i == m - 1 and (al, be) == (1, 0) and j <= n - 3 and j in UQ)), \
                    ('R3', j, i)
    return Counter(filas[i][j] for i in range(m) for j in range(n))


def verifica_conteo(cuenta, v):
    n, m, H3, C, H, V = v
    assert (cuenta[4], cuenta[3], cuenta[2], cuenta[1]) == (H3, C, H3 + C + H, C + V), (cuenta, v)


def conteos(s, celdas, H3, C, H, V):
    cnt = lambda t: z3.Sum([z3.If(c == t, 1, 0) for c in celdas])
    s.add(cnt(4) == H3, cnt(3) == C, cnt(2) == H3 + C + H, cnt(1) == C + V)


def filas_de(mo, d, n, m):
    return [[mo.eval(d[j][i]).as_long() for j in range(n)] for i in range(m)]


def una(n, m, H3, C, H, V, tope=60000):
    """Cuadrícula única estándar; 2w en las columnas 3t, t < min(H3, n//3) (Lema 3, q2 = 0).
    Devuelve (resultado, filas)."""
    q = min(H3, n // 3)
    s = z3.Solver(); s.set('timeout', tope)
    cel, d = grilla(s, 'a', n, m, {3 * t for t in range(q)})
    conteos(s, cel, H3, C, H, V)
    r = s.check()
    return str(r), (filas_de(s.model(), d, n, m) if r == z3.sat else None)


def partido(n, m, H3, C, H, V, tope=60000, sigmas=(0,)):
    """Eje partido: 2w de la cuadrícula 1 en columnas 3t (t < q1); de la 2 en 3u + sg (u < q2).
    Lema de Dos Caras: q1 <= n//3, q2 <= n//3 - 1, q1 + q2 <= H3 <= L3(Q). El lema fija
    sg en {0, 2} según Q; con q2 = 0 no importa. sigmas dice qué valores se prueban."""
    r3 = n // 3
    hubo_tope = False
    for m1 in range(m - 1, 0, -1):
        for q1 in range(min(H3, r3), -1, -1):
            for q2 in range(min(H3 - q1, max(r3 - 1, 0)), -1, -1):
                for sg in (sigmas if q2 else (0,)):
                    s = z3.Solver(); s.set('timeout', tope)
                    c1, d1 = grilla(s, 'a', n, m1, {3 * t for t in range(q1)})
                    c2, d2 = grilla(s, 'b', n, m - m1, {3 * u + sg for u in range(q2)})
                    conteos(s, c1 + c2, H3, C, H, V)
                    r = s.check()
                    if r == z3.sat:
                        mo = s.model()
                        return 'sat', (m1, q1, q2, sg, filas_de(mo, d1, n, m1),
                                       filas_de(mo, d2, n, m - m1))
                    if r != z3.unsat:
                        hubo_tope = True
    return ('unknown' if hubo_tope else 'unsat'), None


def relajado(n, m, H3, C, H, V, tope=300000, maximo=None):
    """Cuadrícula única con unidades libres. Devuelve (resultado, unidades de G_Q^0,
    columnas con 2w, unidades de G_T^0, filas de la cuadrícula)."""
    s = z3.Solver(); s.set('timeout', tope)
    UQ = [z3.Bool(f'uq{j}') for j in range(n)]
    UT = [z3.Bool(f'ut{i}') for i in range(m)]
    cel, d = grilla(s, 'a', n, m, set(), UQ, UT)
    conteos(s, cel, H3, C, H, V)
    if maximo is not None:
        s.add(z3.Sum([z3.If(u, 1, 0) for u in UQ + UT]) <= maximo)
    r = s.check()
    if r != z3.sat:
        return str(r), None
    mo = s.model()
    filas = [[mo.eval(d[j][i]).as_long() for j in range(n)] for i in range(m)]
    uq = [j for j in range(n) if z3.is_true(mo.eval(UQ[j]))]
    ut = [i for i in range(m) if z3.is_true(mo.eval(UT[i]))]
    c2w = [j for j in range(n) if filas[m - 1][j] == 4]
    return 'sat', (uq, c2w, ut, filas)


def relajado_q(n, m, H3, C, H, V, tope=300000):
    """Cuadrícula única con unidades libres solo en G_Q^0 (sin (R3″))."""
    s = z3.Solver(); s.set('timeout', tope)
    UQ = [z3.Bool(f'uq{j}') for j in range(n)]
    UT = [z3.BoolVal(False) for i in range(m)]
    cel, d = grilla(s, 'a', n, m, set(), UQ, UT)
    conteos(s, cel, H3, C, H, V)
    r = s.check()
    if r != z3.sat:
        return str(r), None
    mo = s.model()
    filas = [[mo.eval(d[j][i]).as_long() for j in range(n)] for i in range(m)]
    uq = [j for j in range(n) if z3.is_true(mo.eval(UQ[j])) and j <= n - 3]
    c2w = [j for j in range(n) if filas[m - 1][j] == 4]
    verifica_conteo(verifica_grilla(n, m, filas, set(range(n)), set(uq)), (n, m, H3, C, H, V))
    return 'sat', (uq, c2w, filas)


def patron_pavimento(n, L3, S, K):
    """Lema 5: G_Q^0 = símplice de grado n-3 menos L3 monomios de grado n-3.
    Omite las unidades de S, contiene las de K y es puro. Devuelve el conjunto borrado."""
    d = n - 3
    assert not (set(S) & set(K)) and len(S) <= L3
    D = {(j, d - j, 0) for j in S}
    X = {(x, d - 1 - x, 1) for x in S if x + 1 in S}
    arriba = [(x, y, z) for z in range(1, d + 1) for y in range(d - z + 1) for x in [d - y - z]]
    clases = sorted(range(3), key=lambda c: -sum(1 for (x, y, z) in arriba if (y - z) % 3 == c))
    libres = [mu for mu in arriba if (mu[1] - mu[2]) % 3 in clases[:2] and mu not in X]
    falta = L3 - len(S)
    assert falta <= len(libres), ('pocos monomios', n, L3, len(libres))
    D |= set(libres[:falta])
    # Control: ideal puro de grado d con la serie pedida.
    for x in range(d):
        for y in range(d - x):
            z = d - 1 - x - y
            suc = [(x + 1, y, z), (x, y + 1, z), (x, y, z + 1)]
            assert any(t not in D for t in suc), ('maximal bajo', x, y, z)
    assert all((j, d - j, 0) in D for j in S) and all((j, d - j, 0) not in D for j in K)
    assert len(D) == L3
    return D


def empaque(n):
    """Máximo de ternas de {0..n-1} que se cortan de a pares en a lo sumo un punto
    (Schönheim, Spencer): cota de L3 para un Q pavimento de n puntos."""
    return (n * ((n - 1) // 2)) // 3 - (1 if n % 6 == 5 else 0)


def modo_pavimento(nmax):
    """Controla el Lema 5 en todos los S, K y L3 posibles con n <= nmax."""
    import itertools
    casos = 0
    for n in range(4, nmax + 1):
        L3max = empaque(n)
        cols = range(n - 2)
        for L3 in range(0, L3max + 1):
            for k in range(0, min(L3, n - 2) + 1):
                for S in itertools.combinations(cols, k):
                    resto = [j for j in cols if j not in S]
                    patron_pavimento(n, L3, S, resto)
                    casos += 1
    print('Lema 5: casos controlados', casos, 'con n <=', nmax, flush=True)


def armar_ideal(n, m, filas, G_Q0, G_T0, w, a):
    """Ideal 3D de una cuadrícula única, como construir_teorema_A de control_tres_mas_uno.py:
    celda (j, i) en x de jw a (j+1)w, z de ia a (i+1)a, altura (n-1-j)w + (m-1-i)a - d;
    G_Q dilatado por w sobre z = ma; G_T dilatado por a sobre x = nw."""
    from itertools import product
    G = set()
    for j in range(n):
        for i in range(m):
            t = filas[i][j]
            h = (n - 1 - j) * w + (m - 1 - i) * a - (TIP[t][0] * w + TIP[t][1] * a)
            assert h >= 0
            G |= {(x, y, z) for x in range(j * w, (j + 1) * w)
                  for z in range(i * a, (i + 1) * a) for y in range(h)}
    dil = lambda G0, p: {(x * p + dx, y * p + dy, z * p + dz)
                         for x, y, z in G0 for dx, dy, dz in product(range(p), repeat=3)}
    G |= {(x, y, z + m * a) for x, y, z in dil(G_Q0, w)}
    G |= {(x + n * w, y, z) for x, y, z in dil(G_T0, a)}
    return G


PARES_PESOS = [(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 3), (5, 2)]


def controlar_configuracion(n, m, mixtas, pares=PARES_PESOS, construccion=None):
    """Cuadrícula relajada sin (R3″) (o la de construccion(vector)) + Lema 5 + D' en T;
    controla el ideal 3D con controlar_ideal de control_tres_mas_uno.py para cada par (w, a)."""
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import control_tres_mas_uno as ct
    Q, T = list(range(n)), list(range(n, n + m))
    rectas = ct.completar_rectas(Q + T, [set(L) for L in mixtas])
    tipos = Counter((len(F & set(Q)), len(F & set(T))) for F in rectas)
    v = (n, m, tipos[(3, 1)], tipos[(2, 2)], tipos[(2, 1)], tipos[(1, 2)])
    assert set(tipos) <= {(3, 1), (2, 2), (2, 1), (1, 2), (1, 1), (2, 0), (3, 0), (0, 2)}, tipos
    lQ = [len(F & set(Q)) for F in rectas if len(F & set(Q)) >= 2]
    assert max(lQ) <= 3, 'Q no es pavimento'
    L3 = lQ.count(3)
    if construccion is None:
        r, x = relajado_q(*v)
        assert r == 'sat', (v, r)
        uq, c2w, filas = x
        uq = [j for j in uq if j <= n - 3]
    else:
        filas, c2w, uq = construccion(v)
        verifica_conteo(verifica_grilla(n, m, filas, set(c2w), set(uq)), v)
    D = patron_pavimento(n, L3, sorted(c2w), sorted(uq))
    d = n - 3
    G_Q0 = {(i, j, k) for i in range(d + 1) for j in range(d + 1 - i)
            for k in range(d + 1 - i - j)} - D
    lT = [len(F & set(T)) for F in rectas if len(F & set(T)) >= 2]
    G_T0 = set() if m <= 2 or max(lT) == m else ct.construir_ideal_dprima(m, lT)[3]
    for w, a in pares:
        G = armar_ideal(n, m, filas, G_Q0, G_T0, w, a)
        pesos = {q: w for q in Q}
        pesos.update({t: a for t in T})
        ct.controlar_ideal(G, pesos, rectas)
    return v, L3, uq, c2w, filas


def grilla_m2(v):
    """Construcción del Teorema 8: m = 2, C = 1, V = 0. Devuelve (filas, S, K):
    S son las columnas con 2w abajo y K las que usan (R3′)."""
    n, m, H3, C, H, V = v
    assert (m, C, V) == (2, 1, 0) and H3 >= 1
    beta = (n - 1) // 2
    k = max(0, H3 - beta)
    b = H3 - k
    x = min(1 + H, n - 1 - 2 * b)
    G = 2 * b + x
    t = 1 + H - x
    abajo, arriba = [0] * n, [0] * n
    usadas = set()

    def poner(fila, c, tipo):
        assert 0 <= c < n and (id(fila), c) not in usadas, ('choque', c)
        usadas.add((id(fila), c))
        fila[c] = tipo
    for p in range(b):
        poner(abajo, 2 * p, 4); poner(abajo, 2 * p + 1, 2)
    for c in range(2 * b, G):
        poner(abajo, c, 2)
    for q in range(k):
        poner(arriba, 4 * q, 4); poner(arriba, 4 * q + 1, 2)
        poner(arriba, 4 * q + 2, 0)
        if q < k - 1:
            poner(arriba, 4 * q + 3, 0)
    s = 4 * k - 1 if k else 0
    for r in range(t):
        poner(arriba, s + 2 * r, 2); poner(arriba, s + 2 * r + 1, 0)
    poner(arriba, G - 1, 3); poner(arriba, G, 1)
    S = [2 * p for p in range(b)]
    K = [c for c in range(n - 2) if abajo[c] == 2 and abajo[c + 1] != 0]
    return [arriba, abajo], S, K


def modo_m2(nmax):
    """Controla la construcción del Teorema 8 con m = 2.
    Recorre todo vector con (N1) y H3 <= 2 * ((n - 2) // 3). Toda configuración cumple esa cota."""
    casos = 0
    for n in range(5, nmax + 1):
        for H3 in range(1, 2 * ((n - 2) // 3) + 1):
            for H in range(0, n):
                if 3 * H3 + 2 * H > 2 * n - 4:
                    continue
                v = (n, 2, H3, 1, H, 0)
                filas, S, K = grilla_m2(v)
                verifica_conteo(verifica_grilla(n, 2, filas, set(S), set(K)), v)
                assert len(S) <= H3 and not set(S) & set(K)
                casos += 1
    print('Teorema 8: construcción válida en', casos, 'vectores con 5 <= n <=', nmax, flush=True)


def modo_ideal_m2():
    """Ideales 3D con la construcción del Teorema 8 sobre configuraciones realizables con m = 2."""
    # Rejilla 3 x 3 en los puntos 0..8 (x = p % 3, y = p // 3): filas por t0 = 11,
    # columnas por t1 = 12. Sin diagonales, L3 = 6. Con las seis diagonales, Q contiene
    # AG(2,3) entero y L3 = 12.
    rejilla = [[3 * y, 3 * y + 1, 3 * y + 2, 11] for y in range(3)] + \
              [[x, x + 3, x + 6, 12] for x in range(3)] + [[9, 10, 11, 12]]
    diagonales = [[x + 3 * ((e * x + c) % 3) for x in range(3)] for e in (1, 2) for c in range(3)]
    lista = [(8, REALIZADAS[0][2]), (11, rejilla), (11, rejilla + diagonales)]
    for v in [(9, 2, 1, 1, 4, 0), (9, 2, 2, 1, 3, 0), (10, 2, 3, 1, 3, 0), (10, 2, 2, 1, 5, 0),
              (11, 2, 4, 1, 3, 0), (14, 2, 8, 1, 0, 0), (12, 2, 5, 1, 2, 0)]:
        r, L = realiza(*v)
        print('realización', v, r, flush=True)
        if r == 'sat':
            lista.append((v[0], L))
    for n, mixtas in lista:
        v, L3, uq, c2w, filas = controlar_configuracion(n, 2, mixtas, construccion=grilla_m2)
        print('vector', v, 'L3', L3, 'S', c2w, 'K', uq, 'ideal correcto con (w, a) en',
              PARES_PESOS, flush=True)


def modo_ideal():
    for n, m, mixtas in REALIZADAS:
        v, L3, uq, c2w, filas = controlar_configuracion(n, m, mixtas)
        print('vector', v, 'L3', L3, 'unidades de G_Q^0', uq, 'columnas con 2w', c2w,
              'ideal correcto con (w, a) en', PARES_PESOS, flush=True)
        for fila in filas:
            print('   ', ' '.join(NOM[t].rjust(3) for t in fila), flush=True)


REALIZADAS = [
    (8, 2, [[0, 1, 2, 8], [3, 4, 8, 9], [2, 5, 9], [0, 6, 9], [1, 7, 9], [5, 6, 8]]),
    (8, 3, [[0, 1, 2, 8], [5, 6, 7, 8], [1, 4, 5, 9], [0, 3, 7, 9], [2, 6, 9, 10],
            [3, 4, 8, 10], [1, 7, 10], [0, 5, 10]]),
    (8, 4, [[0, 1, 2, 8], [2, 6, 10, 11], [0, 3, 9, 11], [4, 5, 8, 11], [1, 4, 9, 10],
            [6, 7, 8, 9], [1, 7, 11], [0, 7, 10], [3, 5, 10], [2, 5, 9]]),
]


def realiza(n, m, H3, C, H, V, tope=120000):
    tipos = [(3, 1)] * H3 + [(2, 2)] * C + [(2, 1)] * H + [(1, 2)] * V
    P = n + m
    s = z3.Solver(); s.set('timeout', tope)
    x = [[z3.Bool(f'x{k}_{p}') for p in range(P)] for k in range(len(tipos))]
    b = lambda v: z3.If(v, 1, 0)
    for k, (r, t) in enumerate(tipos):
        s.add(z3.Sum([b(x[k][p]) for p in range(n)]) == r,
              z3.Sum([b(x[k][p]) for p in range(n, P)]) == t)
    for k in range(len(tipos)):
        for l in range(k + 1, len(tipos)):
            s.add(z3.Sum([b(z3.And(x[k][p], x[l][p])) for p in range(P)]) <= 1)
    if H3:
        for p in range(P):
            s.add(x[0][p] == (p in (0, 1, 2, n)))
    r = s.check()
    if r == z3.sat:
        mo = s.model()
        return 'sat', [sorted(p for p in range(P) if z3.is_true(mo.eval(x[k][p])))
                       for k in range(len(tipos))]
    return str(r), None


def modelo_por_punto(n, m, H3, C, H, V):
    """Condición necesaria: conteos de rectas por punto (ver MEZCLA.md, §6)."""
    s = z3.Solver(); s.set('timeout', 20000)
    T = [z3.Ints(' '.join(f't{t}_{k}' for k in range(4))) for t in range(m)]
    P = [z3.Ints(' '.join(f'q{q}_{k}' for k in range(4))) for q in range(n)]
    for X in T + P:
        for v in X:
            s.add(v >= 0)
    s.add(z3.Sum([X[0] for X in T]) == H3, z3.Sum([X[1] for X in T]) == 2 * C,
          z3.Sum([X[2] for X in T]) == H, z3.Sum([X[3] for X in T]) == 2 * V)
    s.add(z3.Sum([X[0] for X in P]) == 3 * H3, z3.Sum([X[1] for X in P]) == 2 * C,
          z3.Sum([X[2] for X in P]) == 2 * H, z3.Sum([X[3] for X in P]) == V)
    for h3, c, h, v in T:
        s.add(3 * h3 + 2 * c + 2 * h + v <= n, c + v <= m - 1)
    for h3, c, h, v in P:
        s.add(h3 + 2 * c + h + 2 * v <= m, 2 * h3 + c + h <= n - 1)
    return str(s.check())


def vectores(n, m):
    for H3 in range(1, n * (n - 1) // 6 + 1):
        for C in range(1, n * m // 4 + 1):
            for H in range(0, n * m // 2 + 1):
                for V in range(0, n * m // 2 + 1):
                    if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:
                        continue
                    if 3 * H3 + C + H > n * (n - 1) // 2 or C + V > m * (m - 1) // 2:
                        continue
                    yield (n, m, H3, C, H, V)


def clase_estandar(v, tope=30000):
    """'una' (vale para todo Q), 'eje robusto' (eje partido con sigma = 0 y con sigma = 2:
    vale para todo Q), 'eje sigma 0' (vale si el Lema 3 da sigma = 0, en especial con Q
    pavimento) o None. Un 'unknown' de z3 cuenta como fracaso."""
    n, m, H3, C, H, V = v
    r, filas = una(*v, tope=2 * tope)
    if r == 'sat':
        cuenta = verifica_grilla(n, m, filas, {3 * t for t in range(min(H3, n // 3))})
        verifica_conteo(cuenta, v)
        return 'una'
    clase = None
    for sigmas, nombre in (((0,), 'eje sigma 0'), ((2,), 'eje robusto')):
        r, x = partido(*v, tope=tope, sigmas=sigmas)
        if r != 'sat':
            break
        m1, q1, q2, sg, f1, f2 = x
        cuenta = verifica_grilla(n, m1, f1, {3 * t for t in range(q1)})
        cuenta.update(verifica_grilla(n, m - m1, f2, {3 * u + sg for u in range(q2)}))
        verifica_conteo(cuenta, v)
        clase = nombre
    return clase


def modo_mapa(n0, n1, m0, m1, h0=1, h1=10 ** 9):
    """Una línea por vector. Clases: fuera (no cumple el modelo por punto: no es realizable),
    una, eje robusto, eje sigma 0, relajada (cuadrícula única sin (R3″), con unidades de G_Q^0)."""
    total = Counter()
    for n in range(n0, n1 + 1):
        for m in range(m0, m1 + 1):
            res = Counter()
            for v in vectores(n, m):
                if not h0 <= v[2] <= h1:
                    continue
                if modelo_por_punto(*v) == 'unsat':
                    res['fuera'] += 1
                    continue
                c = clase_estandar(v)
                if c:
                    res[c] += 1
                    print('VECTOR', v, c, flush=True)
                    continue
                r, L = realiza(*v)
                rr, x = relajado_q(*v)
                extra = ''
                if rr == 'sat':
                    extra = f'unidades {x[0]} 2w {x[1]}'
                    if r == 'sat':
                        controlar_configuracion(n, m, L)
                        extra += ' ideal 3D correcto'
                res['relajada ' + rr + ', realizable ' + r] += 1
                print('VECTOR', v, 'relajada', rr, 'realizable', r, L if r == 'sat' else '',
                      extra, flush=True)
            tramo = '' if (h0, h1) == (1, 10 ** 9) else f' con {h0} <= H3 <= {h1}'
            print('RESUMEN', (n, m), dict(sorted(res.items())), tramo, flush=True)
            total.update(res)
    print('TOTAL', dict(sorted(total.items())), flush=True)


def modo_obstaculo():
    """Proposición 4 y §5 de MEZCLA.md."""
    n, m = 8, 2
    Q = list(range(8)); T = [8, 9]
    mixtas = [{0, 1, 2, 8}, {3, 4, 8, 9}, {2, 5, 9}, {0, 6, 9}, {1, 7, 9}, {5, 6, 8}]
    for i, A in enumerate(mixtas):
        for B in mixtas[i + 1:]:
            assert len(A & B) <= 1
    tipos = Counter((len(L & set(Q)), len(L & set(T))) for L in mixtas)
    v = (n, m, tipos[(3, 1)], tipos[(2, 2)], tipos[(2, 1)], tipos[(1, 2)])
    print('vector', v)
    print('cuadrícula única estándar (cualquier columna para el 2w):', end=' ')
    s = z3.Solver()
    cel, _ = grilla(s, 'a', n, m, set(range(n - 2)))
    conteos(s, cel, *v[2:])
    print(s.check())
    print('eje partido estándar, sigma 0 y 2:', partido(*v, tope=120000, sigmas=(0, 2))[0])
    # Rectas de Q con tres puntos: solo {0, 1, 2}. Así G_Q^0 es el símplice de grado 5
    # menos un monomio de grado 5; se omite (0, 5, 0) y queda (1, 4, 0).
    lineas_Q = [L & set(Q) for L in mixtas if len(L & set(Q)) >= 3]
    print('rectas de Q con tres puntos o más:', [sorted(L) for L in lineas_Q])
    s = z3.Solver()
    UQ = [z3.BoolVal(j == 1) for j in range(n)]
    UT = [z3.BoolVal(False) for i in range(m)]
    cel, d = grilla(s, 'a', n, m, set(), UQ, UT)
    conteos(s, cel, *v[2:])
    r = s.check()
    print('cuadrícula con la unidad (1, 4, 0) y sin (0, 5, 0):', r)
    if r == z3.sat:
        mo = s.model()
        for i in range(m):
            print('   ', ' '.join(NOM[mo.eval(d[j][i]).as_long()].rjust(3) for j in range(n)))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'mapa':
        modo_mapa(*map(int, sys.argv[2:]))
    elif modo == 'obstaculo':
        modo_obstaculo()
    elif modo == 'ideal':
        modo_ideal()
    elif modo == 'ideal_m2':
        modo_ideal_m2()
    elif modo == 'm2':
        modo_m2(int(sys.argv[2]))
    elif modo == 'pavimento':
        modo_pavimento(int(sys.argv[2]))
    elif modo == 'unica':
        import re
        res = Counter()
        for f in sys.argv[2:]:
            for linea in open(f):
                if linea.startswith('VECTOR') and ' eje ' in linea:
                    v = tuple(int(x) for x in re.search(r'\(([\d, ]+)\)', linea).group(1).split(','))
                    r, x = relajado_q(*v, tope=120000)
                    res[r] += 1
                    print(v, 'cuadrícula única sin (R3″):', r, 'unidades', x[0] if x else '',
                          '2w', x[1] if x else '', flush=True)
        print('TOTAL', dict(res), flush=True)
    else:
        v = tuple(map(int, sys.argv[2:8]))
        f = {'una': una, 'partido': partido, 'relajado': relajado, 'realiza': realiza}[modo]
        extra = {'tope': int(sys.argv[8])} if len(sys.argv) > 8 else {}
        print(modo, v, f(*v, **extra), flush=True)
