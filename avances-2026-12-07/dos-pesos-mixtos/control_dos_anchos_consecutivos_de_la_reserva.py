"""Cilindros de CPTX1. Adaptación del control de CRTX2. Python 3.12."""
from collections import Counter, defaultdict


def contar(c, h, marcas, w, b):
    """Minimiza distancias a todas las marcas, con periodicidad vertical."""
    filas = defaultdict(set)
    for x, y in marcas:
        assert 1 <= x <= w
        assert x not in filas[y % h]
        filas[y % h].add(x)
    hist = Counter()
    d = [b+1]*(w+2)
    for y in range(h+b-1, -1, -1):
        m = filas.get(y % h, ())
        for x in range(w, 0, -1):
            d[x] = 0 if x in m else 1+min(d[x], d[x+1])
        if y < h:
            hist.update(d[1:w+1])
    assert hist.total() == h*w and max(hist) <= b
    assert hist[0] == len(marcas)
    assert all(hist[j] == (j+1)*hist[0] for j in range(c))
    return hist


class Ciclo:
    def __init__(self, c, anchos, fases):
        self.c, self.anchos = c, anchos
        self.ini = tuple(fases)
        self.f = list(fases)
        self.est = [sum(anchos[:j+1]) for j in range(3)]
        self.marcas, self.pasos = [], []

    def llenar(self, i, fin):
        c = self.c
        assert fin >= self.f[i] and (fin-self.f[i]) % c == 0
        self.marcas.extend((self.est[i], y) for y in range(self.f[i]+c, fin+1, c))
        self.f[i] = fin

    def paso(self, i, etiquetas):
        c, w = self.c, self.anchos
        X, Y = w[i:i+2]
        r = (self.f[i]-self.f[i+1]-etiquetas*Y) % c
        if not r:
            return
        techo = Y+(r-Y) % c
        if i == 0:
            tercera = 1+(self.f[2]-self.f[1]-1) % c
            assert techo <= tercera+w[2]
        base = max(self.f)+5*c
        base += (self.f[i+1]-base) % c
        for j in range(3):
            if j == i:
                self.llenar(j, base+(Y+r if etiquetas else techo)-c)
            elif j == i+1:
                self.llenar(j, base)
            else:
                self.llenar(j, base-(base-self.f[j]) % c)
        x = self.est[i]
        self.marcas.append((x+Y, base+techo))
        for u in range(r, techo, c):
            self.marcas.append((x+u, base+(Y if etiquetas else techo-u)))
        self.f[i] = base+(Y+c if etiquetas else techo-r)
        if etiquetas:
            self.marcas.append((x, self.f[i]))
        self.f[i+1] = base+techo
        self.pasos.append((X, Y, r))

    def cerrar(self):
        c = self.c
        h = (max(self.f)//c+7)*c
        for j in range(3):
            self.llenar(j, h+self.ini[j])
        b = c+max(self.anchos)-2
        hist = contar(c, h, self.marcas, sum(self.anchos), b)
        ref = Counter(i+j for i in range(c) for v in self.anchos for j in range(v))
        dif = tuple(c*hist[j]-h*ref[j] for j in range(b+1))
        pred = [0]*(b+1)
        for X, Y, r in self.pasos:
            for k in range(min(X, Y), max(X, Y)):
                for j in range(c):
                    pred[k+j] += (1 if X < Y else -1)*(c*(j < r)-r)
        assert tuple(pred) == dif
        return hist.total(), len(self.pasos)


def verificar(c, t):
    p, x = c+1, c+2
    A, B, C, D = (0, 0), (0, 1), (1, 0), (1, 1)
    if c % 2:
        m = (c+1)//2
        camino = [A]+[D, C]*m+[B]+[C, D]*m
        for r in range(c):
            yield (t, p, x), (r, 0, r-2), camino
        for r in range(c):
            yield (t, p, x), (0, r, 0), [C]+[D, C]*(m*(-r) % c)
    else:
        camino = [A, B, C, D, B, A, D, C]
        for r in range(1, c-2):
            yield (t, x, p), (r, 0, r), camino[::-1] if r == 1 else camino
        pares = [(1, 1)] if c == 4 else [(r, 2) for r in range(1, c-3)]
        for r, s in pares:
            for u, v in ((p, x), (x, p)):
                yield (u, v, t), (r+s, s, 0), [A, C]*3


def main():
    n = celdas = pasos = 0
    for c in range(3, 16):
        for t in sorted({c+3, 2*c, 3*c+1}):
            for w, inicial, recorrido in verificar(c, t):
                pila = Ciclo(c, w, inicial)
                for i, tipo in recorrido:
                    pila.paso(i, tipo)
                assert all((y-z) % c == 0 for y, z in zip(pila.f, inicial))
                m, l = pila.cerrar()
                n += 1
                celdas += m
                pasos += l
    print("Cilindros, transferencias, celdas", n, pasos, celdas)


if __name__ == "__main__":
    main()
