"""Teorema de la franja alta (FRANJA.md §4), implementado desde el texto.

Parámetros: P = p - delta (bloques H), delta, u = H - P, a = V + 1, b = V3, m = 2mu + 1.
La elección prueba las opciones (x2, g) = (0,0), (0,1), (1,0), (1,1), en ese orden.
El reparto sigue los pasos 1 a 7. El orden sigue el párrafo "El orden".

Modos:
  cuadriculas nmin nmax mmin [mmax] [azar]  construye y verifica cada cuadrícula
  caja mumin mumax demax P                  barre la caja de parámetros con P fijo
  z3                                        codificación propia en z3 y controles
  cruce cantidad semilla                    compara z3 con Python en puntos al azar
  cruce_vectores nmax mmin                  compara z3 con Python en cada vector con n <= nmax
  guia mumax demax                          controla la cuenta de "Por qué alcanza"
  sin_n3 nmin nmax mmin                     cuadrículas con u = 3delta - 1 o 3delta, fuera de (N3)
  aritmetica nmin nmax mmin                 corre la elección en cada vector y cuenta las opciones
  apiladas nmin nmax mmin                   cuenta las cuadrículas con un bloque de h >= 2
  reordenar nmin nmax mmin                  rehace cada cuadrícula con la forma de DS′ y la verifica
  conteo nmin nmax mmin                     cuenta los vectores de la franja alta
"""
import random
import sys
import time

from verificador import Z, A, A2, W, WA, verificar

OPCIONES = ((0, 0), (0, 1), (1, 0), (1, 1))


def cdiv(x, d):
    return -((-x) // d)


def opcion(P, de, u, a, b, m, x2, g):
    """Aplica una opción. Devuelve un dict con los bloques, cF, vF, N, K, T, phi y 'sirve'."""
    x3 = max(0, cdiv(u - de - x2, 2), cdiv(u - 2 * x2 - a, 3))
    x1 = u - 2 * x2 - 3 * x3
    x0 = de - x1 - x2 - x3
    r = dict(x0=x0, x1=x1, x2=x2, x3=x3, g=g, sirve=False)
    if x0 < 0 or x1 < 0 or g > a:
        r['factible'] = False
        return r
    r['factible'] = True
    Av = a - g          # verticales por repartir
    Bt = b              # ternas por repartir
    # Paso 1: ternas de a dos en los bloques con h = 0.
    nT = min(x0, Bt // 2)
    Bt -= 2 * nT
    libre0 = x0 - nT
    # Paso 2: una terna en cada bloque con h = 1, mientras haya.
    nh1 = min(x1, Bt)
    Bt -= nh1
    libre1 = x1 - nh1
    # Paso 3: si sobra una terna y un bloque con h = 0, la pone allí.
    X = 1 if (Bt >= 1 and libre0 >= 1) else 0
    Bt -= X
    libre0 -= X
    # Paso 4: una vertical a la zona de L de cada bloque con h = 1 y terna.
    nDHt = min(nh1, Av)
    Av -= nDHt
    nDHc = nh1 - nDHt
    # Paso 5: el bloque del paso 3 recibe una vertical si hay.
    nD5 = 1 if (X == 1 and Av >= 1) else 0
    nD3 = X - nD5
    Av -= nD5
    # Paso 6: dos verticales a cada bloque libre con h = 1, luego con h = 0.
    nDHv = min(libre1, Av // 2)
    Av -= 2 * nDHv
    libre1 -= nDHv
    nD4 = min(libre0, Av // 2)
    Av -= 2 * nD4
    libre0 -= nD4
    nDHl = nD2 = 0
    if Av % 2 == 1:                 # sobrante impar
        if libre1 >= 1:
            nDHl, libre1, Av = 1, libre1 - 1, Av - 1
        elif libre0 >= 1:
            nD2, libre0, Av = 1, libre0 - 1, Av - 1
    nDH2v = 1 if (x2 == 1 and Av >= 1) else 0
    Av -= nDH2v
    # Paso 7: lo que queda va a la columna libre.
    cF, vF = Bt, g + Av
    bl = dict(H=P, DT=nT, D5=nD5, D3=nD3, D4=nD4, D2=nD2, D0=libre0,
              DHt=nDHt, DHc=nDHc, DHv=nDHv, DHl=nDHl, DH0=libre1,
              DH2v=nDH2v, DH20=x2 - nDH2v, H1=x3)
    N = nD3 + nDHc
    K = nT + nDHt
    T = P + nD5 + nD4 + nD2 + nDHv + nDHl + x3
    phi = 1 if cF + vF >= 1 else 0
    sirve = (3 * cF + 2 * vF <= m - 2) and max(N, 1 if K >= 1 else 0) <= T + phi
    r.update(bl=bl, cF=cF, vF=vF, N=N, K=K, T=T, phi=phi, sirve=sirve)
    return r


def eleccion_alta(P, de, u, a, b, m):
    for (x2, g) in OPCIONES:
        r = opcion(P, de, u, a, b, m, x2, g)
        if r['sirve']:
            return r
    return None


# ---------------------------------------------------------------- bloques

CLASE = {'H': 'terminal', 'DT': 'cadena', 'D5': 'terminal', 'D3': 'necesitado',
         'D4': 'terminal', 'D2': 'terminal', 'D0': 'neutro', 'DHt': 'cadena',
         'DHc': 'necesitado', 'DHv': 'terminal', 'DHl': 'terminal', 'DH0': 'neutro',
         'DH2v': 'neutro', 'DH20': 'neutro', 'H1': 'terminal'}

T3, VZ, Z3, V2 = [A2, A, Z], [A, Z, Z], [Z, Z, Z], [A, Z]
# tipo: (h, zona de L, zona de R), con s = mu - 1 salvo el bloque H.
TABLA = {'DT': (0, T3, T3), 'D5': (0, T3, VZ), 'D3': (0, Z3, T3), 'D4': (0, VZ, VZ),
         'D2': (0, VZ, Z3), 'D0': (0, Z3, Z3),
         'DHt': (1, V2, T3), 'DHc': (1, [Z, Z], T3), 'DHv': (1, V2, VZ),
         'DHl': (1, V2, Z3), 'DH0': (1, [Z, Z], Z3),
         'DH2v': (2, [Z], V2), 'DH20': (2, [Z], [Z, Z]), 'H1': (3, [], [Z])}


def columnas(tipo, m):
    """Columnas L y R de un bloque: zona, filas H apiladas, cuadrados al pie."""
    mu = (m - 1) // 2
    if tipo == 'H':
        h, zl, zr, s = 1, [], [Z], mu
    else:
        h, zl, zr = TABLA[tipo]
        s = mu - 1
    assert len(zl) == m - h - 2 * s
    assert len(zr) == m - h - 2 * s + (1 if h >= 1 else 0)
    L = list(zl) + [W] * h + [WA, W] * s
    R = list(zr) + [Z] * max(h - 1, 0) + [A, Z] * s
    assert len(L) == m and len(R) == m
    return L, R


def ordenar(bl, phi, rnd=None):
    """El orden de la §4. Devuelve la lista de tipos de izquierda a derecha."""
    clases = {'neutro': [], 'necesitado': [], 'cadena': [], 'terminal': []}
    for t, c in bl.items():
        clases[CLASE[t]] += [t] * c
    if rnd is not None:
        for v in clases.values():
            rnd.shuffle(v)
    neu, nec, cad, ter = (clases[x] for x in ('neutro', 'necesitado', 'cadena', 'terminal'))
    seq = list(neu)
    for t in nec[:-1]:
        seq += [t, ter.pop()]
    guardado = None
    if phi == 0 and (nec or cad):
        guardado = ter.pop()
    seq += ter
    seq += nec[-1:]
    seq += cad
    if guardado is not None:
        seq.append(guardado)
    return seq


def cuadricula_alta(n, m, H, C, V, V3, rnd=None):
    p, mu = (n - 1) // 2, (m - 1) // 2
    de = p * mu + 1 - C
    P, u, a, b = p - de, H - (p - de), V + 1, V3
    r = eleccion_alta(P, de, u, a, b, m)
    if r is None:
        return None, None, None
    seq = ordenar(r['bl'], r['phi'], rnd)
    assert len(seq) == p
    cols = []
    for t in seq:
        L, R = columnas(t, m)
        cols += [L, R]
    libre = [A2, A, Z] * r['cF'] + [A, Z] * r['vF']
    assert len(libre) <= m - 2
    libre += [Z] * (m - 2 - len(libre)) + [A, Z]
    cols.append(libre)
    R = cols[n - 2]
    assert R[m - 2] == A and R[m - 1] == Z
    R[m - 2], R[m - 1] = WA, W
    return cols, r, seq


def vectores_alta(n, m):
    """Vectores con 1 <= delta <= p, u >= 1, V3 >= 1, (N1), (N2) y (N3). Sin (N4)."""
    p, mu = (n - 1) // 2, (m - 1) // 2
    for de in range(1, p + 1):
        C = p * mu + 1 - de
        P = p - de
        for u in range(1, 3 * de - 1):
            H = P + u
            assert H <= p - 2 + 2 * de
            for V3 in range(1, mu - 2 + 2 * de + 1):
                for V in range(0, mu - 2 + 2 * de - V3 + 1):
                    if n * m - 4 * C - 2 * H - 2 * V - 3 * V3 < 0:
                        break
                    yield (H, C, V, V3)


def vectores_sin_n3(n, m):
    """Como vectores_alta, pero con u = 3delta - 1 o u = 3delta: violan (N3)."""
    p, mu = (n - 1) // 2, (m - 1) // 2
    for de in range(1, p + 1):
        C = p * mu + 1 - de
        P = p - de
        for u in (3 * de - 1, 3 * de):
            H = P + u
            for V3 in range(1, mu - 2 + 2 * de + 1):
                for V in range(0, mu - 2 + 2 * de - V3 + 1):
                    if n * m - 4 * C - 2 * H - 2 * V - 3 * V3 < 0:
                        break
                    yield (H, C, V, V3)


def modo_sin_n3(nmin, nmax, mmin):
    """Construye y verifica las cuadrículas de vectores que violan solo (N3)."""
    tot = fallas = 0
    for n in range(nmin, nmax + 1, 2):
        cn = fn = 0
        for m in range(mmin, 2 * n + 2, 2):
            for (H, C, V, V3) in vectores_sin_n3(n, m):
                cn += 1
                cols, r, seq = cuadricula_alta(n, m, H, C, V, V3)
                if cols is None:
                    f = ['ninguna opcion sirve']
                else:
                    fv, usadas = verificar(cols, n, m, U={n - 3}, cuenta=(H, C, V, V3))
                    f = [str(x) for x in fv[:4]]
                if f:
                    fn += 1
                    if fallas + fn <= 10:
                        print('FALLA', (n, m, H, C, V, V3), f, flush=True)
        tot += cn
        fallas += fn
        print(f"n={n} vectores sin (N3)={cn} fallas={fn}", flush=True)
    print(f"total sin (N3) {tot} fallas {fallas}")


def modo_cuadriculas(nmin, nmax, mmin, mmax, azar):
    t0 = time.time()
    rnd = random.Random(7) if azar else None
    tot = fallas = 0
    hist = {}
    for n in range(nmin, nmax + 1, 2):
        cn = fn = 0
        top = mmax if mmax else 2 * n + 1
        for m in range(mmin, top + 1, 2):
            for (H, C, V, V3) in vectores_alta(n, m):
                tot += 1
                cn += 1
                cols, r, seq = cuadricula_alta(n, m, H, C, V, V3, rnd)
                if cols is None:
                    f = ['ninguna opcion sirve']
                else:
                    key = (r['x2'], r['g'])
                    hist[key] = hist.get(key, 0) + 1
                    fv, usadas = verificar(cols, n, m, U={n - 3}, cuenta=(H, C, V, V3))
                    f = [str(x) for x in fv[:4]]
                    if not fv and usadas != {n - 3}:
                        f = ['unidades', str(usadas)]
                if f:
                    fallas += 1
                    fn += 1
                    if fallas <= 20:
                        print('FALLA', (n, m, H, C, V, V3), f, seq, flush=True)
        print(f"n={n} m={mmin}..{top} vectores={cn} fallas={fn} t={time.time() - t0:.0f}s", flush=True)
    print('total', tot, 'fallas', fallas)
    print('opcion usada (x2, g):', dict(sorted(hist.items())))


def caja(mumin, mumax, demax, P):
    t0 = time.time()
    tot = fallas = 0
    hist = {}
    for mu in range(mumin, mumax + 1):
        m = 2 * mu + 1
        for de in range(1, demax + 1):
            for u in range(1, 3 * de - 1):
                for b in range(1, mu - 1 + 2 * de):
                    for a in range(1, mu - 1 + 2 * de - b + 1):
                        if 3 * b + 2 * a + 2 * u > m - 2 + 6 * de:
                            break
                        tot += 1
                        r = eleccion_alta(P, de, u, a, b, m)
                        if r is None:
                            fallas += 1
                            if fallas <= 20:
                                print('FALLA', dict(mu=mu, de=de, u=u, a=a, b=b, P=P), flush=True)
                        else:
                            key = (r['x2'], r['g'])
                            hist[key] = hist.get(key, 0) + 1
        if mu % 5 == 0:
            print(f"mu<={mu} puntos={tot} fallas={fallas} t={time.time() - t0:.0f}s", flush=True)
    print(f"caja mu={mumin}..{mumax} delta=1..{demax} P={P}: puntos={tot} fallas={fallas}")
    print('opcion usada (x2, g):', dict(sorted(hist.items())))


# ---------------------------------------------------------------- z3

def z3_opcion(z3, mu, de, u, a, b, P, x2, g, lectura_impar='impar', lectura_sobra='>=1'):
    If, And = z3.If, z3.And

    def mx(x, y):
        return If(x >= y, x, y)

    def mn(x, y):
        return If(x <= y, x, y)

    def cd(x, d):          # techo de x/d; la división entera de z3 es piso con d > 0
        return (x + (d - 1)) / d

    x3 = mx(mx(z3.IntVal(0), cd(u - de - x2, 2)), cd(u - 2 * x2 - a, 3))
    x1 = u - 2 * x2 - 3 * x3
    x0 = de - x1 - x2 - x3
    fact = And(x0 >= 0, x1 >= 0, a >= g)
    Av0 = a - g
    nT = mn(x0, b / 2)
    B1 = b - 2 * nT
    l0 = x0 - nT
    nh1 = mn(x1, B1)
    B2 = B1 - nh1
    l1 = x1 - nh1
    sobra = (B2 >= 1) if lectura_sobra == '>=1' else (B2 == 1)
    X = If(And(sobra, l0 >= 1), 1, 0)
    B3 = B2 - X
    l0b = l0 - X
    nDHt = mn(nh1, Av0)
    Av1 = Av0 - nDHt
    nDHc = nh1 - nDHt
    nD5 = If(And(X == 1, Av1 >= 1), 1, 0)
    nD3 = X - nD5
    Av2 = Av1 - nD5
    nDHv = mn(l1, Av2 / 2)
    Av3 = Av2 - 2 * nDHv
    l1b = l1 - nDHv
    nD4 = mn(l0b, Av3 / 2)
    Av4 = Av3 - 2 * nD4
    l0c = l0b - nD4
    impar = (Av4 % 2 == 1) if lectura_impar == 'impar' else (Av4 >= 1)
    nDHl = If(And(impar, l1b >= 1), 1, 0)
    nD2 = If(And(impar, l1b <= 0, l0c >= 1), 1, 0)
    Av5 = Av4 - nDHl - nD2
    nDH2v = If(And(x2 == 1, Av5 >= 1), 1, 0) if x2 == 1 else z3.IntVal(0)
    Av6 = Av5 - nDH2v
    cF = B3
    vF = g + Av6
    N = nD3 + nDHc
    K = nT + nDHt
    T = P + nD5 + nD4 + nD2 + nDHv + nDHl + x3
    phi = If(cF + vF >= 1, 1, 0)
    sirve = And(fact, 3 * cF + 2 * vF <= 2 * mu - 1,
                N <= T + phi, If(K >= 1, 1, 0) <= T + phi)
    return sirve, dict(cF=cF, vF=vF, N=N, K=K, T=T, nDHl=nDHl, nD2=nD2, X=X, fact=fact)


def z3_parametros(z3):
    mu, de, u, a, b, P = z3.Ints('mu de u a b P')
    return mu, de, u, a, b, P


def z3_hipotesis(z3, mu, de, u, a, b, P, mumin=2, n1=True, n2=True, n3=True, extra=None):
    h = [mu >= mumin, de >= 1, u >= 1, a >= 1, b >= 1, P >= 0]
    if n1:
        h.append(3 * b + 2 * a + 2 * u <= 2 * mu - 1 + 6 * de)
    if n2:
        h.append(a + b <= mu - 1 + 2 * de)
    if n3:
        h.append(u <= 3 * de - 2)
    if extra is not None:
        h += extra(mu, de, u, a, b, P)
    return h


def z3_consulta(nombre, opciones=OPCIONES, **kw):
    import z3
    mu, de, u, a, b, P = z3_parametros(z3)
    s = z3.Solver()
    s.add(*z3_hipotesis(z3, mu, de, u, a, b, P, **kw))
    for (x2, g) in opciones:
        sirve, _ = z3_opcion(z3, mu, de, u, a, b, P, x2, g)
        s.add(z3.Not(sirve))
    t0 = time.time()
    res = s.check()
    dt = time.time() - t0
    linea = f"{nombre}: {res} ({dt:.1f}s)"
    if res == z3.sat:
        mo = s.model()
        val = {str(v): mo.eval(v).as_long() for v in (mu, de, u, a, b, P)}
        linea += f" contraejemplo {val}"
        # control: Python debe dar la misma respuesta
        m = 2 * val['mu'] + 1
        py = [opcion(val['P'], val['de'], val['u'], val['a'], val['b'], m, x2, g)['sirve']
              for (x2, g) in opciones]
        linea += f" python_sirve={py}"
    print(linea, flush=True)
    return res


def z3_lecturas():
    """Las dos lecturas de 'sobra una terna' y de 'sobrante impar' dan lo mismo.

    Solo importa en las opciones factibles: x0 >= 0, x1 >= 0 y g <= a.
    """
    import z3
    mu, de, u, a, b, P = z3_parametros(z3)
    for (x2, g) in OPCIONES:
        s = z3.Solver()
        s.add(*z3_hipotesis(z3, mu, de, u, a, b, P))
        s1, d1 = z3_opcion(z3, mu, de, u, a, b, P, x2, g)
        s2, d2 = z3_opcion(z3, mu, de, u, a, b, P, x2, g, lectura_impar='>=1', lectura_sobra='==1')
        s.add(z3.And(d1['fact'], z3.Or(s1 != s2, d1['cF'] != d2['cF'], d1['vF'] != d2['vF'],
                                         d1['nDHl'] != d2['nDHl'], d1['nD2'] != d2['nD2'],
                                         d1['X'] != d2['X'])))
        print(f"lecturas alternativas, opcion {(x2, g)}: {s.check()} (unsat = coinciden)", flush=True)


def modo_z3():
    import z3
    print('z3', z3.get_version_string())
    print('--- consulta principal: ninguna opción sirve ---')
    z3_consulta('mu>=2 (m>=5), (N1)-(N3), P>=0')
    z3_consulta('mu>=3 (m>=7), (N1)-(N3), P>=0', mumin=3)
    z3_consulta('mu>=2, con n>=5 (P+delta>=2)', extra=lambda mu, de, u, a, b, P: [P + de >= 2])
    print('--- controles de no vacuidad (se espera sat) ---')
    z3_consulta('sin (N1)', n1=False)
    z3_consulta('sin (N2)', n2=False)
    z3_consulta('(N3) cambiada por u <= 3delta-1', n3=False,
                extra=lambda mu, de, u, a, b, P: [u <= 3 * de - 1])
    z3_consulta('solo (0,0)', opciones=OPCIONES[:1])
    z3_consulta('solo (0,0),(0,1)', opciones=OPCIONES[:2])
    z3_consulta('solo (0,0),(1,0)', opciones=(OPCIONES[0], OPCIONES[2]))
    z3_consulta('sin (1,1)', opciones=OPCIONES[:3])
    z3_consulta('sin (0,1)', opciones=(OPCIONES[0], OPCIONES[2], OPCIONES[3]))
    z3_consulta('mu>=1 (m=3)', mumin=1)
    z3_consulta('sin (0,0)', opciones=OPCIONES[1:])
    z3_consulta('sin (1,0)', opciones=(OPCIONES[0], OPCIONES[1], OPCIONES[3]))
    print('--- cada opción hace falta también con m>=7 y n>=5 (se espera sat) ---')
    n5 = lambda mu, de, u, a, b, P: [P + de >= 2]
    z3_consulta('m>=7, n>=5, solo (0,0)', opciones=OPCIONES[:1], mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (0,0)', opciones=OPCIONES[1:], mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (0,1)', opciones=(OPCIONES[0], OPCIONES[2], OPCIONES[3]), mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (1,0)', opciones=(OPCIONES[0], OPCIONES[1], OPCIONES[3]), mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (1,1)', opciones=OPCIONES[:3], mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (N1)', n1=False, mumin=3, extra=n5)
    z3_consulta('m>=7, n>=5, sin (N2)', n2=False, mumin=3, extra=n5)
    z3_consulta('(N3) cambiada por u <= 3delta', n3=False,
                extra=lambda mu, de, u, a, b, P: [u <= 3 * de])
    print('--- lecturas del texto ---')
    z3_lecturas()


def cruce(cantidad, semilla):
    """Compara la fórmula de z3 con Python en puntos al azar y en una caja chica."""
    import z3
    mu, de, u, a, b, P = z3_parametros(z3)
    expr = {o: z3_opcion(z3, mu, de, u, a, b, P, *o)[0] for o in OPCIONES}
    rnd = random.Random(semilla)
    puntos = []
    for _ in range(cantidad):
        dv = rnd.randint(1, 25)
        muv = rnd.randint(2, 60)
        uv = rnd.randint(1, 3 * dv)
        av = rnd.randint(1, muv + 2 * dv + 2)
        bv = rnd.randint(1, muv + 2 * dv + 2)
        Pv = rnd.randint(0, 3)
        puntos.append((muv, dv, uv, av, bv, Pv))
    for muv in range(2, 6):
        for dv in range(1, 5):
            for uv in range(1, 3 * dv + 1):
                for av in range(1, 9):
                    for bv in range(1, 9):
                        for Pv in (0, 1):
                            puntos.append((muv, dv, uv, av, bv, Pv))
    dif = 0
    for (muv, dv, uv, av, bv, Pv) in puntos:
        sub = [(mu, z3.IntVal(muv)), (de, z3.IntVal(dv)), (u, z3.IntVal(uv)),
               (a, z3.IntVal(av)), (b, z3.IntVal(bv)), (P, z3.IntVal(Pv))]
        for o in OPCIONES:
            vz = z3.is_true(z3.simplify(z3.substitute(expr[o], *sub)))
            vp = opcion(Pv, dv, uv, av, bv, 2 * muv + 1, *o)['sirve']
            if vz != vp:
                dif += 1
                if dif <= 10:
                    print('DIFERENCIA', (muv, dv, uv, av, bv, Pv), o, vz, vp, flush=True)
    print(f"cruce z3 contra Python: {len(puntos)} puntos x 4 opciones, diferencias={dif}")


def cruce_vectores(nmax, mmin):
    """Compara z3 con Python en cada vector de la franja alta con n <= nmax."""
    import z3
    mu, de, u, a, b, P = z3_parametros(z3)
    expr = {o: z3_opcion(z3, mu, de, u, a, b, P, *o)[0] for o in OPCIONES}
    tot = dif = 0
    vistos = set()
    for n in range(5, nmax + 1, 2):
        p = (n - 1) // 2
        for m in range(mmin, 2 * n + 2, 2):
            muv = (m - 1) // 2
            for (H, C, V, V3) in vectores_alta(n, m):
                dv = p * muv + 1 - C
                par = (muv, dv, H - (p - dv), V + 1, V3, p - dv)
                tot += 1
                if par in vistos:
                    continue
                vistos.add(par)
                sub = [(x, z3.IntVal(v)) for x, v in zip((mu, de, u, a, b, P), par)]
                for o in OPCIONES:
                    vz = z3.is_true(z3.simplify(z3.substitute(expr[o], *sub)))
                    vp = opcion(par[5], par[1], par[2], par[3], par[4], m, *o)['sirve']
                    if vz != vp:
                        dif += 1
                        if dif <= 10:
                            print('DIFERENCIA', (n, m, H, C, V, V3), o, vz, vp, flush=True)
        print(f"n<={n}: vectores={tot}, parametros distintos={len(vistos)}, diferencias={dif}", flush=True)
    print(f"cruce por vector: {tot} vectores, {len(vistos)} parametros distintos x 4 opciones, "
          f"diferencias={dif}")


def guia(mumax, demax):
    """'Por qué alcanza': con b >= S3 y a - g >= S2 vale la identidad y la cota."""
    casos = fal_id = fal_cota = sin_g = 0
    for mu in range(2, mumax + 1):
        m = 2 * mu + 1
        for de in range(1, demax + 1):
            for u in range(1, 3 * de - 1):
                for b in range(1, mu - 1 + 2 * de):
                    for a in range(1, mu - 1 + 2 * de - b + 1):
                        if 3 * b + 2 * a + 2 * u > m - 2 + 6 * de:
                            break
                        for (x2, g) in OPCIONES:
                            r = opcion(0, de, u, a, b, m, x2, g)
                            if not r['factible']:
                                continue
                            x0, x1 = r['x0'], r['x1']
                            S3, S2 = 2 * x0 + x1, x1 + x2
                            if b >= S3 and a >= S2:
                                lhs = 3 * r['cF'] + 2 * r['vF']
                                rhs = 3 * b + 2 * a - 6 * x0 - 5 * x1 - 2 * x2
                                if a - g >= S2:
                                    casos += 1
                                    if lhs != rhs:
                                        fal_id += 1
                                    if lhs > m - 2 - x1:
                                        fal_cota += 1
                                elif lhs != rhs:
                                    sin_g += 1
    print(f"guia: casos con b>=S3 y a-g>=S2: {casos}, fallas de la identidad: {fal_id}, "
          f"fallas de la cota m-2-x1: {fal_cota}")
    print(f"casos con b>=S3, a>=S2 pero a-g<S2 donde la identidad falla: {sin_g}")


def aritmetica(nmin, nmax, mmin):
    """Corre la elección en cada vector de la franja alta. Cuenta la opción usada."""
    t0 = time.time()
    tot = fallas = 0
    hist = {}
    for n in range(nmin, nmax + 1, 2):
        p = (n - 1) // 2
        cn = 0
        for m in range(mmin, 2 * n + 2, 2):
            for (H, C, V, V3) in vectores_alta(n, m):
                de = p * ((m - 1) // 2) + 1 - C
                r = eleccion_alta(p - de, de, H - (p - de), V + 1, V3, m)
                cn += 1
                if r is None:
                    fallas += 1
                    if fallas <= 20:
                        print('FALLA', (n, m, H, C, V, V3), flush=True)
                else:
                    key = (r['x2'], r['g'])
                    hist[key] = hist.get(key, 0) + 1
        tot += cn
        print(f"n={n} vectores={cn} acumulado={tot} fallas={fallas} t={time.time() - t0:.0f}s", flush=True)
    print(f"total {tot} fallas {fallas}")
    print('primera opcion que sirve (x2, g):', dict(sorted(hist.items())))


def apiladas(nmin, nmax, mmin):
    """Cuenta los vectores cuya cuadrícula tiene un bloque con h >= 2: no es de DS′."""
    tot = api = 0
    for n in range(nmin, nmax + 1, 2):
        p = (n - 1) // 2
        cn = an = 0
        for m in range(mmin, 2 * n + 2, 2):
            for (H, C, V, V3) in vectores_alta(n, m):
                de = p * ((m - 1) // 2) + 1 - C
                r = eleccion_alta(p - de, de, H - (p - de), V + 1, V3, m)
                cn += 1
                if r['x2'] + r['x3'] >= 1:
                    an += 1
        tot += cn
        api += an
        print(f"n={n} vectores={cn} con h>=2={an}", flush=True)
    print(f"total {tot}, con algun bloque de h >= 2: {api} ({100 * api / tot:.1f} %)")


def columnas_ds_prima(tipo, m):
    """Variante con la forma de DS′: [H]^1 S^s H^(h-1). Las h - 1 filas H bajan al pie."""
    mu = (m - 1) // 2
    if tipo == 'H':
        h, zl, zr, s = 1, [], [Z], mu
    else:
        h, zl, zr = TABLA[tipo]
        s = mu - 1
    L = list(zl) + [W] * min(h, 1) + [WA, W] * s + [W] * max(h - 1, 0)
    R = list(zr) + [A, Z] * s + [Z] * max(h - 1, 0)
    assert len(L) == m and len(R) == m
    return L, R


def reordenar(nmin, nmax, mmin):
    """Rehace cada cuadrícula de la §4 con la forma de DS′ y la verifica."""
    tot = fallas = cambian = sin_cadena = 0
    for n in range(nmin, nmax + 1, 2):
        cn = fn = sc = 0
        for m in range(mmin, 2 * n + 2, 2):
            for (H, C, V, V3) in vectores_alta(n, m):
                cols, r, seq = cuadricula_alta(n, m, H, C, V, V3)
                nuevas = []
                for t in seq:
                    L, R = columnas_ds_prima(t, m)
                    nuevas += [L, R]
                nuevas.append(list(cols[-1]))
                Rl = nuevas[n - 2]
                if Rl[m - 2] == A and Rl[m - 1] == Z:
                    Rl[m - 2], Rl[m - 1] = WA, W
                else:
                    sc += 1
                    continue
                cn += 1
                if r['x2'] + r['x3'] >= 1:
                    cambian += 1
                fv, usadas = verificar(nuevas, n, m, U={n - 3}, cuenta=(H, C, V, V3))
                if fv:
                    fn += 1
                    if fallas + fn <= 5:
                        print('FALLA', (n, m, H, C, V, V3), seq, [str(x) for x in fv[:3]], flush=True)
        tot += cn
        fallas += fn
        sin_cadena += sc
        print(f"n={n} armadas={cn} fallas={fn} ultimo bloque con h>=2, sin cadena es={sc}", flush=True)
    print(f"forma de DS′: {tot} cuadrículas armadas, {cambian} cambian, fallas {fallas}; "
          f"sin cadena es por el ultimo bloque: {sin_cadena}")


def conteo(nmin, nmax, mmin):
    """Cuenta vectores de la franja alta, con m impar de mmin a 2n+1."""
    tot = 0
    for n in range(nmin, nmax + 1, 2):
        p = (n - 1) // 2
        cn = 0
        for m in range(mmin, 2 * n + 2, 2):
            mu = (m - 1) // 2
            for de in range(1, p + 1):
                C = p * mu + 1 - de
                for u in range(1, 3 * de - 1):
                    H = p - de + u
                    holg = n * m - 4 * C - 2 * H
                    tope = mu - 2 + 2 * de
                    for V3 in range(1, tope + 1):
                        vmax = min(tope - V3, (holg - 3 * V3) // 2)
                        if vmax >= 0:
                            cn += vmax + 1
        tot += cn
        print(f"n={n} vectores={cn}", flush=True)
    print('total', tot)


def main():
    modo = sys.argv[1]
    if modo == 'cuadriculas':
        mmax = int(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != 'azar' else None
        modo_cuadriculas(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), mmax,
                         'azar' in sys.argv[5:])
    elif modo == 'caja':
        caja(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif modo == 'z3':
        modo_z3()
    elif modo == 'cruce':
        cruce(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'cruce_vectores':
        cruce_vectores(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'guia':
        guia(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'sin_n3':
        modo_sin_n3(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'aritmetica':
        aritmetica(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'apiladas':
        apiladas(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'reordenar':
        reordenar(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'conteo':
        conteo(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))


if __name__ == '__main__':
    from seguro import principal
    principal(main)
