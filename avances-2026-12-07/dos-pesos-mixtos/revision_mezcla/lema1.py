# Control del Lema 1 (conversión) y de la conversión sucesiva del Corolario 3.
# Uso:
#   python3 lema1.py azar SEMILLA CANTIDAD NMAX MMAX
#   python3 lema1.py exhaustivo NMAX MMAX
import sys
import random
from nucleo import (CERO, A, W, WA, W2, REBAJAS, NOMBRE, base, resta, no_positiva,
                    no_negativa, revisar, conteo, convertible, convertir, texto)


def opciones(n, m, j, i, d, r3p, r3pp):
    """Valores posibles de (j,i) dados la vecina derecha y la de abajo ya puestas."""
    out = []
    for x in REBAJAS:
        if not no_negativa(resta(base(n, m, j, i), x)):
            continue
        if j == n - 1 and x not in (CERO, A):
            continue
        if i == m - 1 and x not in (CERO, W, W2):
            continue
        if j < n - 1 and not no_positiva(resta(resta(x, d[j + 1][i]), W)):
            continue
        if i < m - 1 and not no_positiva(resta(resta(x, d[j][i + 1]), A)):
            continue
        h = resta(base(n, m, j, i), x)
        if x != CERO and h != (0, 0):
            ok = (j < n - 1 and d[j + 1][i] == resta(x, W)) or \
                 (i < m - 1 and d[j][i + 1] == resta(x, A))
            if not ok and r3p and i == m - 1 and x == W and j <= n - 3:
                ok = True
            if not ok and r3pp and j == n - 1 and x == A and i <= m - 3:
                ok = True
            if not ok:
                continue
        out.append(x)
    return out


def orden(n, m):
    return [(j, i) for j in range(n - 1, -1, -1) for i in range(m - 1, -1, -1)]


def generar(n, m, rng, forzadas, r3p=True, r3pp=True, pesos=None):
    d = [[None] * m for _ in range(n)]
    cel = orden(n, m)
    pasos = [0]

    def rec(k):
        pasos[0] += 1
        if pasos[0] > 20000:
            return False
        if k == len(cel):
            return True
        j, i = cel[k]
        ops = opciones(n, m, j, i, d, r3p, r3pp)
        if (j, i) in forzadas:
            ops = [x for x in ops if x == forzadas[(j, i)]]
        if pesos:
            ops = sorted(ops, key=lambda x: -rng.random() * pesos[x])
        else:
            rng.shuffle(ops)
        for x in ops:
            d[j][i] = x
            if rec(k + 1):
                return True
        d[j][i] = None
        return False

    return d if rec(0) else None


def todas(n, m, r3p=True, r3pp=True):
    d = [[None] * m for _ in range(n)]
    cel = orden(n, m)

    def rec(k):
        if k == len(cel):
            yield [col[:] for col in d]
            return
        j, i = cel[k]
        for x in opciones(n, m, j, i, d, r3p, r3pp):
            d[j][i] = x
            yield from rec(k + 1)
        d[j][i] = None

    yield from rec(0)


def pares_bloque(d):
    """Pares con el bloque (w,0) sobre (w,0), cumplan o no (a), (b) y (c)."""
    n, m = len(d), len(d[0])
    out = []
    for c in range(n - 1):
        for i in range(m - 1):
            if (d[c][i], d[c + 1][i], d[c][i + 1], d[c + 1][i + 1]) == (W, CERO, W, CERO):
                out.append((c, i))
    return out


def falla(d, c, i):
    n, m = len(d), len(d[0])
    f = []
    if i >= 1 and d[c + 1][i - 1] == A:
        f.append('a')
    if i >= 1 and d[c][i - 1] == WA:
        f.append('b')
    if c >= 1 and d[c - 1][i] == W2:
        f.append('c')
    return f


class Tabla:
    def __init__(self):
        self.grillas = 0
        self.pares = 0
        self.fallas = 0
        self.secuencias = 0
        self.neg = {}
        self.ejemplos = []

    def controlar(self, d, rng):
        err, S, K, P = revisar(d, r3p=True, r3pp=True)
        if err:
            raise RuntimeError('generador dio una cuadrícula inválida\n' + texto(d))
        self.grillas += 1
        c0 = conteo(d)
        for (c, i) in pares_bloque(d):
            f = falla(d, c, i)
            e = convertir(d, c, i)
            err2, S2, K2, P2 = revisar(e, r3p=True, r3pp=True)
            if not f:
                assert convertible(d, c, i)
                self.pares += 1
                c1 = conteo(e)
                cambio = {x: c1.get(x, 0) - c0.get(x, 0) for x in REBAJAS}
                bien = (not err2 and S2 == S and K2 == K and P2 == P and
                        cambio == {CERO: -1, A: 1, W: -1, WA: 1, W2: 0})
                if not bien:
                    self.fallas += 1
                    if len(self.ejemplos) < 5:
                        self.ejemplos.append((texto(d), (c, i), err2))
            else:
                clave = ''.join(f)
                valida_igual = (not err2 and S2 == S and K2 == K and P2 == P)
                t = self.neg.setdefault(clave, [0, 0])
                t[0] += 1
                if not valida_igual:
                    t[1] += 1
        # conversión sucesiva de pares que no se tocan, en orden al azar
        pares = [(c, i) for (c, i) in pares_bloque(d) if convertible(d, c, i)]
        rng.shuffle(pares)
        usados = set()
        elegidos = []
        for (c, i) in pares:
            celdas = {(c, i), (c + 1, i), (c, i + 1), (c + 1, i + 1)}
            if celdas & usados:
                continue
            usados |= celdas
            elegidos.append((c, i))
        e = d
        for (c, i) in elegidos:
            if not convertible(e, c, i):
                self.fallas += 1
                self.ejemplos.append((texto(d), ('secuencia', elegidos), 'deja de ser convertible'))
                return
            e = convertir(e, c, i)
        if elegidos:
            err2, S2, K2, P2 = revisar(e, r3p=True, r3pp=True)
            if err2 or (S2, K2, P2) != (S, K, P):
                self.fallas += 1
                self.ejemplos.append((texto(d), ('secuencia', elegidos), err2))
            self.secuencias += 1

    def informe(self, titulo):
        print(titulo)
        print('  cuadrículas válidas:', self.grillas)
        print('  pares convertibles controlados:', self.pares)
        print('  secuencias de pares que no se tocan:', self.secuencias)
        print('  fallas:', self.fallas)
        for k in sorted(self.neg):
            t = self.neg[k]
            print('  control negativo, falla la hipótesis (%s): %d pares, %d dan una cuadrícula inválida o con otras unidades'
                  % (k, t[0], t[1]))
        for ej in self.ejemplos:
            print(ej)


def azar(semilla, cantidad, nmax, mmax):
    rng = random.Random(semilla)
    T = Tabla()
    intentos = 0
    while T.grillas < cantidad:
        intentos += 1
        n = rng.randint(2, nmax)
        m = rng.randint(2, mmax)
        forz = {}
        # plantamos bloques (w,0) sobre (w,0) y alrededores
        for _ in range(rng.randint(1, 4)):
            c = rng.randint(0, n - 2)
            i = rng.randint(0, m - 2)
            forz[(c, i)] = W
            forz[(c + 1, i)] = CERO
            forz[(c, i + 1)] = W
            forz[(c + 1, i + 1)] = CERO
            r = rng.random()
            if r < 0.2 and i >= 1:
                forz[(c + 1, i - 1)] = A
            elif r < 0.4 and i >= 1:
                forz[(c, i - 1)] = WA
            elif r < 0.6 and c >= 1:
                forz[(c - 1, i)] = W2
        pesos = {CERO: 1.0, A: rng.uniform(0.5, 3), W: rng.uniform(0.5, 3),
                 WA: rng.uniform(0.5, 3), W2: rng.uniform(0.2, 2)}
        d = generar(n, m, rng, forz, pesos=pesos)
        if d is None:
            continue
        T.controlar(d, rng)
    T.informe('Lema 1 al azar: semilla %d, n <= %d, m <= %d, %d intentos' % (semilla, nmax, mmax, intentos))


def exhaustivo(nmax, mmax):
    rng = random.Random(0)
    T = Tabla()
    for n in range(2, nmax + 1):
        for m in range(2, mmax + 1):
            for d in todas(n, m):
                T.controlar(d, rng)
    T.informe('Lema 1 exhaustivo: toda cuadrícula válida con n <= %d y m <= %d' % (nmax, mmax))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'azar':
        azar(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif modo == 'exhaustivo':
        exhaustivo(int(sys.argv[2]), int(sys.argv[3]))
