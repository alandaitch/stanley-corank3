"""Revisión de TIG1 y DMPX1. Construcción de circuitos completos."""
from collections import deque
from itertools import product


def rect(a, b, i):
    return max(0, min(a, b, i + 1, a + b - 1 - i))


class Pila:
    def __init__(self, c, anchos, inicial=(0, 0, 0)):
        self.c = c
        self.w = anchos
        self.inicio = inicial
        self.y = list(inicial)
        self.limites = [sum(anchos[:i + 1]) for i in range(3)]
        self.B = c + max(anchos) - 2
        self.marcas = set()
        self.error = [0] * (self.B + 1)  # multiplicado por c
        self.pasos = 0

    def fase(self):
        return tuple(a % self.c for a in self.y)

    def ordinario(self, i, y):
        assert y >= self.y[i] and (y - self.y[i]) % self.c == 0
        for altura in range(self.y[i] + self.c, y + 1, self.c):
            self.marcas.add((self.limites[i], altura))
        self.y[i] = y

    def injerto(self, col, bases, techos, marcas):
        c = self.c
        o = max(self.y) + 2 * self.B + c - min(bases)
        o += (self.y[col] - bases[0] - o) % c
        for i, (a, b) in enumerate(zip(bases, techos), col):
            self.ordinario(i, a + o)
            assert a <= b
            self.y[i] = b + o
        for x, y in marcas:
            par = (sum(self.w[:col]) + x, y + o)
            assert 1 <= par[0] <= self.limites[-1] and par not in self.marcas
            self.marcas.add(par)
        self.pasos += 1

    def destino(self, f, i, etiqueta):
        c = self.c
        X, Y = self.w[i:i + 2]
        r = (f[i] - f[i + 1] - Y * etiqueta) % c
        if i == 0 and r:
            h = (f[2] - f[1] - 1) % c + 1
            if self.w[2] + h < Y + (r - Y) % c:
                return None, None
        g = list(f)
        g[i] = (g[i] - r) % c
        g[i + 1] = (g[i + 1] + r) % c
        return tuple(g), r

    def tarifa(self, X, Y, r):
        c = self.c
        for d in range(self.B + 1):
            self.error[d] += (c * (rect(Y, r, d) - rect(X, r, d))
                              - r * (rect(Y, c, d) - rect(X, c, d)))

    def intercambio(self, i, etiqueta):
        c = self.c
        X, Y = self.w[i:i + 2]
        g, r = self.destino(self.fase(), i, etiqueta)
        assert g is not None
        if not r:
            return
        V = Y + (r - Y) % c
        puntos = [(X + Y, V)]
        if etiqueta:
            base, techo = Y + r - c, Y + c
            puntos += [(X, techo)]
        else:
            base, techo = V - c, V - r
        for j in range(r, V, c):
            puntos.append((X + j, Y if etiqueta else V - j))
        self.injerto(i, (base, 0), (techo, V), puntos)
        self.tarifa(X, Y, r)
        assert self.fase() == g

    def ajustar(self, destino, terminal=False):
        origen = self.fase()
        cola = deque([origen])
        rutas = {origen: []}
        while destino not in rutas:
            f = cola.popleft()
            for i, etiqueta in product(range(int(terminal), 2), range(2)):
                g, _ = self.destino(f, i, etiqueta)
                if g is not None and g not in rutas:
                    rutas[g] = rutas[f] + [(i, etiqueta)]
                    cola.append(g)
        for paso in rutas[destino]:
            self.intercambio(*paso)
        assert self.fase() == destino
    def aplicar(self, signo, j, inicial=False):
        c = self.c
        p = c + 1
        s = sum(self.fase()) % c
        for d in range(self.B + 1):
            self.error[d] += signo * (
                c * (int(c <= d < 2 * c) + (d == c + j)) - rect(p, c, d))
        if signo == -1:
            r = j + 1
            b = (s - r) % c
            f = (r % c, 0, b) if inicial else (b, r % c, 0)
            self.ajustar(f)
            self.injerto(0 if inicial else 1, (r, 0), (c, c + r - 1),
                         [(p + r, c), (2 * p, c + r - 1)])
        else:
            marcas = [(c, p), (p, 2 * c + 1)]
            if j == 0:
                self.ajustar(((s - 1) % c, 0, 1))
                self.injerto(1, (0, 1 - c), (2 * c + 1, c + 1),
                             marcas + [(2 * p - 1, 1), (2 * p, 1 + c)])
            elif j == 1:
                self.ajustar((0, 1, (s - 1) % c))
                self.injerto(0, (0,), (2 * c + 1,), marcas)
            else:
                r, t = j - 1, self.w[2]
                m = (t - r + c - 1) // c
                self.ajustar((0, j, 1))
                marcas += [(2 * p + r + c * k, 1 - c * k) for k in range(m)]
                marcas += [(2 * p + t, 1 + r)]
                self.injerto(0, (0, 1 - c + r, 1 - m * c),
                             (2 * c + 1, 1, 1 + r), marcas)
                self.tarifa(p, t, r)
        assert sum(self.fase()) % c == (s + signo) % c

    def comprobar(self, finita=False):
        self.ajustar(self.inicio)
        c, W, B = self.c, self.limites[-1], self.B
        H = ((max(self.y) + 2 * B) // c + 2) * c
        for i, a in enumerate(self.inicio):
            self.ordinario(i, H + a)
        if finita:
            assert self.inicio == (0, 0, 0)
        filas = [set() for _ in range(H)]
        for x, y in self.marcas:
            filas[(y - 1) % H].add(x)
        assert sum(map(len, filas)) == len(self.marcas)
        q = [0] * (B + 1)
        fila = [B + 1] * (W + 2)
        for y in range(H + (0 if finita else B), 0, -1):
            puntos = filas[(y - 1) % H]
            for x in range(W, 0, -1):
                fila[x] = 0 if x in puntos else 1 + min(fila[x], fila[x + 1])
                if y <= H:
                    assert fila[x] <= B
                    q[fila[x]] += 1
        assert q[:c] == [len(self.marcas) * (i + 1) for i in range(c)]
        real = [c * n - H * sum(rect(b, c, d) for b in self.w)
                for d, n in enumerate(q)]
        assert real == self.error
        return self.pasos, W * H

def enteras(c):
    w = (c + 1,) * 3
    for signo in [-1, 1]:
        z = Pila(c, w)
        for _ in range(c):
            z.aplicar(signo, 0)
        yield z.comprobar(True)
        assert z.error[0] == -signo * c
    for i, j in product(range(c), repeat=2):
        z = Pila(c, w)
        k = (j + 1) % c if j >= 2 else 1
        for _ in range(k):
            z.aplicar(1, 0)
        z.aplicar(1, j)
        z.aplicar(-1, i)
        for _ in range(k):
            z.aplicar(-1, 0)
        yield z.comprobar(True)
        assert z.error == [c * (int(d == c + j) - int(d == c + i))
                           for d in range(2 * c)]


def periodicas(c, t):
    p = c + 1
    for r in range(c):
        for inversa in [False, True]:
            aristas = [(r, 0, 0), (0, r + 1, 1), (r + 1, 1, 1), (1, r, 0)]
            if inversa:
                aristas = [(b, a, e) for a, b, e in reversed(aristas)]
            z = Pila(c, (t, p, p), (r, 0, r))
            for a, b, e in aristas:
                z.ajustar((a % c, (b - e) % c, (2 * r - a - b + e) % c),
                          terminal=True)
                z.intercambio(0, e)
                assert z.fase()[0] == b % c
            z.ajustar(z.inicio, terminal=True)
            yield z.comprobar()
        z = Pila(c, (t, p, p))
        for _ in range(c):
            z.aplicar(-1, r)
        yield z.comprobar()
        if r == 0:
            z = Pila(c, (t, p, p))
            for _ in range(c):
                z.aplicar(1, 0)
        else:
            z = Pila(c, (p, p, t), (0, r, 1))
            z.aplicar(1, r)
            z.aplicar(-1, 0, inicial=True)
        yield z.comprobar()


def total(nombre, datos):
    cantidad = pasos = celdas = 0
    for p, h in datos:
        cantidad += 1
        pasos += p
        celdas += h
    print(nombre, 'circuitos', cantidad, 'operaciones', pasos, 'celdas', celdas)


if __name__ == '__main__':
    total('TIG1', (d for c in range(2, 8) for d in enteras(c)))
    total('DMPX1', (d for c in range(2, 8)
                    for t in sorted({c + 1, c + 2, 2 * c, 2 * c + 1, 4 * c + 1})
                    for d in periodicas(c, t)))
