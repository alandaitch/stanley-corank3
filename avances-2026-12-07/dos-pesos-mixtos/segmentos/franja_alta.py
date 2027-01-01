"""Teorema de la franja alta (FRANJA.md, §4): la franja con H > p - delta.

Sea n = 2p + 1 >= 5, m = 2mu + 1 >= 5, C = p*mu + 1 - delta con 1 <= delta <= p,
y H = p - delta + u con u >= 1. Ponemos a = V + 1 y b = V3.
Hipótesis (Lema del modelo, FRANJA.md, §1):
  (N1) 3b + 2a + 2u <= m - 2 + 6 delta     (holgura >= 0)
  (N2) a + b <= mu - 1 + 2 delta
  (N3) u <= 3 delta - 2
Los pares son p - delta bloques H y delta bloques con un cuadrado menos.
Un bloque con un cuadrado menos lleva h = 0, 1, 2 o 3 filas H arriba de sus cuadrados.

Uso:
  python3 franja_alta.py aritmetica NMAX    controla la elección en todo vector, n <= NMAX
  python3 franja_alta.py cuadriculas NMAX   construye y verifica cada cuadrícula, n <= NMAX
  python3 franja_alta.py z3                 prueba la elección para todo parámetro (aritmética de Presburger)
"""
import sys
import collections

import bandas as B

# tipo: (h, ternas, verticales, zona L, zona R)
ZONAS = {
    'DT': (0, 2, 0, [2, 1, 0], [2, 1, 0]), 'D5': (0, 1, 1, [2, 1, 0], [1, 0, 0]),
    'D3': (0, 1, 0, [0, 0, 0], [2, 1, 0]), 'D4': (0, 0, 2, [1, 0, 0], [1, 0, 0]),
    'D2': (0, 0, 1, [1, 0, 0], [0, 0, 0]), 'D0': (0, 0, 0, [0, 0, 0], [0, 0, 0]),
    'DHt': (1, 1, 1, [1, 0], [2, 1, 0]), 'DHc': (1, 1, 0, [0, 0], [2, 1, 0]),
    'DHv': (1, 0, 2, [1, 0], [1, 0, 0]), 'DHl': (1, 0, 1, [1, 0], [0, 0, 0]),
    'DH0': (1, 0, 0, [0, 0], [0, 0, 0]),
    'DH2v': (2, 0, 1, [0], [1, 0]), 'DH2': (2, 0, 0, [0], [0, 0]),
    'H1': (3, 0, 0, [], []),
}
# clases para el orden: cadena (R[0] = 2a y L[0] != 0), necesitado (R[0] = 2a y L[0] = 0),
# terminal (sin 2a en R y L[0] != 0), neutro (sin 2a en R y L[0] = 0)
CLASE = {'H': 'terminal', 'H1': 'terminal', 'DT': 'cadena', 'DHt': 'cadena', 'D3': 'necesitado',
         'DHc': 'necesitado', 'D5': 'terminal', 'D4': 'terminal', 'D2': 'terminal', 'DHv': 'terminal',
         'DHl': 'terminal', 'D0': 'neutro', 'DH0': 'neutro', 'DH2v': 'neutro', 'DH2': 'neutro'}


def columnas(tipo, mu):
    """Las dos columnas de un bloque, sin la cadena. Las filas H van arriba de los cuadrados."""
    if tipo == 'H':
        return [3] + [4, 3] * mu, [0] + [1, 0] * mu
    h, _, _, zl, zr = ZONAS[tipo]
    s = mu - 1
    L = zl + [3] * h + [4, 3] * s
    R = zr + [0] * max(0, h - 1) + [1, 0] * s if h >= 1 else zr + [1, 0] * s
    if tipo == 'H1':
        R = [0] * 3 + [1, 0] * s
    return L, R


def rellenar(p, delta, x0, x1, x2, x3, a, b, g):
    """Reparte b ternas y a verticales (g de ellas quedan en la columna libre)."""
    blq = collections.Counter({'H': p - delta, 'H1': x3})
    a -= g
    kT = min(x0, b // 2); b -= 2 * kT
    r1 = min(x1, b); b -= r1
    r0 = 1 if (b >= 1 and x0 - kT >= 1) else 0; b -= r0
    t1v = min(r1, a); a -= t1v
    blq['DHt'] += t1v; blq['DHc'] += r1 - t1v
    if r0:
        if a >= 1:
            blq['D5'] += 1; a -= 1
        else:
            blq['D3'] += 1
    blq['DT'] += kT
    for _ in range(x1 - r1):
        if a >= 2:
            blq['DHv'] += 1; a -= 2
        elif a == 1:
            blq['DHl'] += 1; a -= 1
        else:
            blq['DH0'] += 1
    for _ in range(x0 - kT - r0):
        if a >= 2:
            blq['D4'] += 1; a -= 2
        elif a == 1:
            blq['D2'] += 1; a -= 1
        else:
            blq['D0'] += 1
    for _ in range(x2):
        if a >= 1:
            blq['DH2v'] += 1; a -= 1
        else:
            blq['DH2'] += 1
    return {k: c for k, c in blq.items() if c}, b, a + g


def orden_posible(blq, phi):
    cuenta = collections.Counter()
    for k, c in blq.items():
        cuenta[CLASE[k]] += c
    return max(cuenta['necesitado'], 1 if cuenta['cadena'] else 0) <= cuenta['terminal'] + phi


def eleccion(n, m, H, C, V, V3):
    """La elección de la §5: (x2, g) en ese orden; x3 por la fórmula. Devuelve bloques, cF, vF."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    u = H - (p - delta)
    a, b = V + 1, V3
    cdiv = lambda x, y: -(-x // y)
    for x2, g in ((0, 0), (0, 1), (1, 0), (1, 1)):
        x3 = max(0, cdiv(u - delta - x2, 2), cdiv(u - 2 * x2 - a, 3))
        x1 = u - 2 * x2 - 3 * x3
        x0 = delta - x1 - x2 - x3
        if x1 < 0 or x0 < 0 or g > a:
            continue
        blq, cF, vF = rellenar(p, delta, x0, x1, x2, x3, a, b, g)
        if 3 * cF + 2 * vF <= m - 2 and orden_posible(blq, 1 if cF + vF >= 1 else 0):
            return (x0, x1, x2, x3, g), blq, cF, vF
    return None


def ordenar(blq, phi):
    """Neutros; cada necesitado con un terminal detrás; los demás terminales; la cadena al final."""
    cnt = collections.Counter(blq)
    lista = lambda clase: [k for k in sorted(cnt) for _ in range(cnt[k]) if CLASE[k] == clase]
    neu, nec, ter, cad = lista('neutro'), lista('necesitado'), lista('terminal'), lista('cadena')
    seq = list(neu)
    # el último necesitado va delante de la cadena; si phi = 0, la cadena cierra con un terminal
    ultimo = nec.pop() if nec else None
    for x in nec:
        seq += [x, ter.pop()]
    reserva = ter.pop() if (not phi and (cad or ultimo)) else None
    seq += ter
    if ultimo:
        seq.append(ultimo)
    seq += cad
    if reserva:
        seq.append(reserva)
    return seq


def construir(n, m, H, C, V, V3):
    p, mu = n // 2, m // 2
    _, blq, cF, vF = eleccion(n, m, H, C, V, V3)
    seq = ordenar(blq, 1 if cF + vF >= 1 else 0)
    assert len(seq) == p, (seq, p)
    P = []
    for i, tipo in enumerate(seq):
        L, R = columnas(tipo, mu)
        assert len(L) == m and len(R) == m and R[m - 2:] == [1, 0] and L[m - 2:] == [4, 3], tipo
        if i == p - 1:
            R[m - 2], R[m - 1] = 4, 3
        P += [L, R]
    F = [2, 1, 0] * cF + [1, 0] * vF
    P.append(F + [0] * (m - 2 - len(F)) + [1, 0])
    B.verificar_cuadricula(P, n, m, H, C, V, V3, tuple(3 * i for i in range(cF)), {n - 3})
    return seq


def vectores(nmax):
    """Todo vector con m >= 5 impar, V3 >= 1, 1 <= delta <= p, H > p - delta, (N1), (N2) y (N3)."""
    for n in range(5, nmax + 1, 2):
        p = n // 2
        for m in range(5, 2 * n + 2, 2):
            mu = m // 2
            for delta in range(1, p + 1):
                C = p * mu + 1 - delta
                for V3 in range(1, mu - 1 + 2 * delta):
                    for V in range(0, mu - 1 + 2 * delta - V3):
                        for u in range(1, 3 * delta - 1):
                            a, b = V + 1, V3
                            if 3 * b + 2 * a + 2 * u > m - 2 + 6 * delta:
                                break
                            yield n, m, p - delta + u, C, V, V3


def aritmetica(nmax):
    est = collections.Counter()
    for v in vectores(nmax):
        r = eleccion(*v)
        if r is None:
            est['FALLA'] += 1
            print('FALLA', v, flush=True)
        else:
            est['x2 = %d, g = %d' % (r[0][2], r[0][4])] += 1
    print('n <=', nmax, dict(sorted(est.items())), flush=True)


def cuadriculas(nmax):
    est = collections.Counter()
    for v in vectores(nmax):
        construir(*v)
        est['verificadas'] += 1
    print('n <=', nmax, dict(est), flush=True)


def opciones_z3(mu, delta, u, a, b, T0):
    """Las cuatro opciones de la elección como fórmulas de z3 (lineales, con cocientes por constantes)."""
    import z3
    Min = lambda x, y: z3.If(x <= y, x, y)
    Max = lambda x, y: z3.If(x >= y, x, y)
    cdiv = lambda x, k: -((-x) / k)          # en z3, / entre enteros con divisor positivo es la parte entera inferior
    oks = []
    for x2, g in ((0, 0), (0, 1), (1, 0), (1, 1)):
        x3 = Max(0, Max(cdiv(u - delta - x2, 2), cdiv(u - 2 * x2 - a, 3)))
        x1 = u - 2 * x2 - 3 * x3
        x0 = delta - x1 - x2 - x3
        a1 = a - g
        kT = Min(x0, b / 2); b1 = b - 2 * kT
        r1 = Min(x1, b1); b2 = b1 - r1
        r0 = z3.If(z3.And(b2 >= 1, x0 - kT >= 1), 1, 0); b3 = b2 - r0
        t1v = Min(r1, a1); a2 = a1 - t1v
        D5 = z3.If(z3.And(r0 == 1, a2 >= 1), 1, 0); D3 = r0 - D5; a3 = a2 - D5
        libre1 = x1 - r1
        DHv = Min(libre1, a3 / 2); a4 = a3 - 2 * DHv
        DHl = z3.If(z3.And(libre1 > DHv, a4 >= 1), 1, 0); a5 = a4 - DHl
        libre0 = x0 - kT - r0
        D4 = Min(libre0, a5 / 2); a6 = a5 - 2 * D4
        D2 = z3.If(z3.And(libre0 > D4, a6 >= 1), 1, 0); a7 = a6 - D2
        DH2v = z3.If(z3.And(x2 == 1, a7 >= 1), 1, 0); a8 = a7 - DH2v
        cF, vF = b3, a8 + g
        phi = z3.If(cF + vF >= 1, 1, 0)
        nec = D3 + (r1 - t1v)
        cad = kT + t1v
        ter = T0 + x3 + D5 + D4 + D2 + DHv + DHl
        oks.append(z3.And(x1 >= 0, x0 >= 0, g <= a, 3 * cF + 2 * vF <= 2 * mu - 1,
                          Max(nec, z3.If(cad >= 1, 1, 0)) <= ter + phi))
    return oks


def opciones_python(n, m, H, C, V, V3):
    """Las mismas cuatro opciones, con rellenar() y orden_posible()."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    u, a, b = H - (p - delta), V + 1, V3
    cdiv = lambda x, y: -(-x // y)
    oks = []
    for x2, g in ((0, 0), (0, 1), (1, 0), (1, 1)):
        x3 = max(0, cdiv(u - delta - x2, 2), cdiv(u - 2 * x2 - a, 3))
        x1 = u - 2 * x2 - 3 * x3
        x0 = delta - x1 - x2 - x3
        if x1 < 0 or x0 < 0 or g > a:
            oks.append(False)
            continue
        blq, cF, vF = rellenar(p, delta, x0, x1, x2, x3, a, b, g)
        oks.append(3 * cF + 2 * vF <= m - 2 and orden_posible(blq, 1 if cF + vF >= 1 else 0))
    return oks


def prueba_z3():
    """Niega el teorema: parámetros con (N1), (N2), (N3) donde las cuatro opciones fallan. Espera unsat.
    Antes compara las fórmulas con el programa en todo vector con n <= 13."""
    import z3
    malos = total = 0
    for v in vectores(13):
        n, m, H, C, V, V3 = v
        p, mu = n // 2, m // 2
        delta = p * mu + 1 - C
        val = [z3.is_true(z3.simplify(f)) for f in
               opciones_z3(z3.IntVal(mu), z3.IntVal(delta), z3.IntVal(H - p + delta), z3.IntVal(V + 1),
                           z3.IntVal(V3), z3.IntVal(p - delta))]
        total += 1
        if val != opciones_python(*v):
            malos += 1
            print('DISTINTAS', v, val, opciones_python(*v), flush=True)
    print('fórmulas y programa coinciden en', total - malos, 'de', total, 'vectores', flush=True)
    mu, delta, u, a, b, T0 = z3.Ints('mu delta u a b T0')
    s = z3.Solver()
    s.add(mu >= 2, delta >= 1, u >= 1, a >= 1, b >= 1, T0 >= 0)
    s.add(3 * b + 2 * a + 2 * u <= 2 * mu - 1 + 6 * delta, a + b <= mu - 1 + 2 * delta, u <= 3 * delta - 2)
    s.add(z3.And([z3.Not(f) for f in opciones_z3(mu, delta, u, a, b, T0)]))
    r = s.check()
    print('negación del teorema:', r, flush=True)
    if r == z3.sat:
        print('contraejemplo', s.model(), flush=True)
    return r == z3.unsat and malos == 0


if __name__ == '__main__':
    if sys.argv[1] == 'z3':
        prueba_z3()
    else:
        {'aritmetica': aritmetica, 'cuadriculas': cuadriculas}[sys.argv[1]](int(sys.argv[2]))
