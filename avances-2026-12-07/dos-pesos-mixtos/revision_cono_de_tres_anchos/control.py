"""Control independiente de los ciclos y de los dos signos. Python 3.12."""
from collections import Counter, defaultdict
from math import lcm


def contar(c, h, marcas):
    """Minimiza distancias a todas las marcas, con periodicidad vertical."""
    w = 3*c+4
    b = 2*c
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
        self.pasos.append((Y-X, r))

    def ajustar(self, objetivo):
        for _ in range(self.c):
            if (self.f[1]-objetivo) % self.c == 0:
                return
            self.paso(1, 1)
            self.paso(1, 0)
        raise AssertionError

    def cerrar(self):
        c = self.c
        h = (max(self.f)//c+7)*c
        for j in range(3):
            self.llenar(j, h+self.ini[j])
        hist = contar(c, h, self.marcas)
        ref = Counter(i+j for i in range(c) for v in self.anchos for j in range(v))
        dif = tuple(c*hist[j]-h*ref[j] for j in range(2*c+1))
        pred = [0]*(2*c+1)
        for signo, r in self.pasos:
            for j in range(c):
                pred[c+1+j] += signo*(c*(j < r)-r)
        assert tuple(pred) == dif
        return dif, hist.total(), len(self.pasos)


def cuadrado(c, a, b, sentido):
    S = 2*a+b
    Q = Ciclo(c, (c+2, c+1, c+1), (a, 0, (S-a) % c))
    bordes = [(a, b, 0), (b, a+1, 1), (a+1, b+1, 1), (b+1, a, 0)]
    if sentido:
        bordes = [(v, u, d) for u, v, d in reversed(bordes)]
    for u, v, d in bordes:
        assert (Q.f[0]-u) % c == 0
        Q.ajustar(v-d)
        Q.paso(0, d)
        assert (Q.f[0]-v) % c == 0
    Q.ajustar(0)
    return Q.cerrar()


def terminal(c, r, sentido):
    x, y = (c+1, c+2) if sentido else (c+2, c+1)
    Q = Ciclo(c, (c+1, x, y), (0, r, 0))
    Q.paso(1, 0)
    Q.paso(1, 0)
    return Q.cerrar()


def signos(c):
    q = contar(c, c, [(c, c), (2*c+2, c), (3*c+4, c)])
    assert q[c] == c*q[0]-1
    p = c+1
    H = lcm(p, 2*p-1)
    marcas = [(x, h) for h in range(p, H+1, p) for x in (p, 2*p)]
    for y in range(0, H, 2*p-1):
        marcas.extend(((3*p, y+p), (3*p+1, y+2*p-1)))
    q = contar(c, H, marcas)
    assert q[c] == (c+1)*q[0]
    return (H+c)*(3*c+4)


def contactos():
    n = 0
    for c in range(2, 401):
        for r in range(c):
            for da in (0, 1):
                for db in (0, 1):
                    a, b, S = r+da, db, 2*r
                    t = da
                    for u, v in ((a, b), (b, a)):
                        seg = (v-t) % c
                        ter = (S-u-seg) % c
                        h = 1+(ter-seg-1) % c
                        z = (u-seg-t*(c+1)) % c
                        assert z == (u-v) % c
                        assert z == 0 or h >= (z-1) % c
                        n += 1
    print("Enlaces orientados con contactos verificados", n)


def sustituciones(c):
    p = c+1
    x = p+1
    total = 0
    # Extremo derecho, altura, marcas, defecto respecto de c por marca.
    for W, H, M, s in (
            (p, p, [(p, p)], 1),
            (p, 2*c-1, [(c, c), (p, 2*c-1)], -1),
            (x, 2*c+1, [(p, p), (x, 2*c+1)], 2)):
        w = 3*c+4
        h = lcm(c, H)
        marcas = [(X, y) for X in (p, w-W) for y in range(c, h+1, c)]
        marcas.extend((w-W+u, t+v)
                      for t in range(0, h, H) for u, v in M)
        q = contar(c, h, marcas)
        assert q[0] == 2*(h//c)+len(M)*(h//H)
        assert q[c]-c*q[0] == s*(h//H)
        total += q.total()
    return total


def main():
    contactos()
    print("Celdas con cambios en el extremo", sum(sustituciones(c) for c in range(2, 31)))
    np = nc = operaciones = celdas = 0
    for c in range(2, 14):
        for r in range(c):
            for fun, args in ((cuadrado, (c, (2*r+1) % c, (r+1) % c)),
                              (terminal, (c, r))):
                u, a, m = fun(*args, False)
                v, b, n = fun(*args, True)
                if fun == terminal:
                    assert u == tuple(-t for t in v)
                    np += 2
                else:
                    # La inversión usa montos complementarios.
                    assert all(u[i] == -v[3*c+1-i] for i in range(c+1, 2*c+1))
                    nc += 2
                operaciones += m+n
                celdas += a+b
    print("Ciclos terminales y cuadrados orientados", np, nc)
    print("Operaciones no triviales y celdas de períodos", operaciones, celdas)
    print("Celdas de los dos signos", sum(signos(c) for c in range(2, 31)))


if __name__ == "__main__":
    main()
