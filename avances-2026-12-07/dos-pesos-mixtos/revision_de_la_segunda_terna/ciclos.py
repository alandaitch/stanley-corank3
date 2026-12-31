"""Revisión independiente de CRTX2. Python 3.12, sin bibliotecas externas."""
from collections import Counter
from math import gcd


def medir(ancho, H, marcas, c):
    # Barrido vertical con continuación periódica por arriba.
    top = [10**8]*(ancho+1)
    hist = Counter()
    for y in range(H+2*c+1, 0, -1):
        der = 10**8
        for x in range(ancho, 0, -1):
            if (x, y % H) in marcas:
                der = 0
            else:
                der = 1+min(der, top[x])
            top[x] = der
            if y <= H:
                hist[der] += 1
    assert max(hist) <= 2*c and hist[0] == len(marcas)
    assert all(hist[j] == (j+1)*hist[0] for j in range(c))
    return hist


class Ciclo:
    def __init__(self, c, anchos, fases, fisico):
        self.c = c
        self.w = anchos
        self.inicial = [a % c for a in fases]
        self.f = self.inicial[:]
        self.n = 0
        self.error = Counter()
        self.dibujo = fisico
        if fisico:
            self.y = self.inicial[:]
            self.cortes = [sum(anchos[:k+1]) for k in range(3)]
            self.m = set()

    def llenar(self, i, fin):
        assert fin >= self.y[i] and (fin-self.y[i]) % self.c == 0
        for y in range(self.y[i]+self.c, fin+1, self.c):
            self.m.add((self.cortes[i], y))
        self.y[i] = fin

    def paso(self, i, etiqueta):
        c, a = self.c, self.f
        L, Y = self.w[i:i+2]
        r = (a[i]-a[i+1]-(Y if etiqueta else 0)) % c
        if not r:
            return 0
        self.n += 1
        V = r
        while V < Y:
            V += c
        if i == 0:
            h = (a[2]-a[1]-1) % c+1
            assert V <= self.w[2]+h
        a[i], a[i+1] = (a[i]-r) % c, (a[i+1]+r) % c
        self.error[r] += Y-L
        if self.dibujo:
            b = self.y[i+1]
            b += c*(8+(max(self.y)-b)//c)
            p = self.cortes[i]
            t = Y+r-c if etiqueta else V-c
            self.llenar(i, b+t)
            self.llenar(i+1, b)
            self.m.add((p+Y, b+V))
            for j in range(r, V, c):
                self.m.add((p+j, b+(Y if etiqueta else V-j)))
            if etiqueta:
                self.m.add((p, b+Y+c))
            self.y[i] = b+(Y+c if etiqueta else V-r)
            self.y[i+1] = b+V
            assert [v % c for v in self.y] == a
        return r

    def ajustar(self, segunda):
        # IFC seguida de IAL en las columnas iguales de la derecha.
        assert self.w[1] == self.w[2]
        for _ in range(self.c):
            if self.f[1] == segunda % self.c:
                return
            self.paso(1, True)
            self.paso(1, False)
        raise AssertionError("fase inaccesible")

    def cerrar(self, deseado):
        c = self.c
        assert self.f == self.inicial
        # Imparidad en el cociente, sin asumirla al evaluar las celdas.
        for i in range(1, (c+1)//2):
            assert self.error[i]-self.error[c-i] == deseado[i]-deseado[c-i]
        if not self.dibujo:
            return 0
        H = c*(max(self.y)//c+8)
        for i in range(3):
            self.llenar(i, self.inicial[i]+H)
        marcas = {(x, y % H) for x, y in self.m}
        q = medir(sum(self.w), H, marcas, c)
        normal = Counter(i+j for w in self.w for i in range(w) for j in range(c))
        for j in range(2*c+1):
            v = j-(c+1)
            err = 0
            if 0 <= v < c:
                err = sum(m*(c*(v < r)-r) for r, m in self.error.items())
            assert c*q[j] == H*normal[j]+err
        return q.total()


def cortos(c):
    x, p = c+2, c+1
    a = Ciclo(c, (x, x, p), (0, 0, 0), c <= 15)
    primer = [a.paso(i, t) for i, t in [(1, 1), (0, 0), (0, 1), (1, 1), (1, 0), (0, 1)]]
    assert primer == [c-1]*4+[2]*2
    b = Ciclo(c, (x, p, x), (2, 1, 0), c <= 15)
    segundo = [b.paso(i % 2, 0) for i in range(6)]
    assert segundo == [1, 2, 1, c-1, c-2, c-1]
    return a.cerrar(Counter({1: 2, 2: -1}))+b.cerrar(Counter({1: -4, 2: 2}))


def cuadrado(c, r, signo):
    b = (r*r+c//2) % c
    a = r+b
    z = Ciclo(c, (c+1, c+2, c+2), (a, b, a), c <= 12)
    rec = [(0, 0, 1), (1, 0, -1), (1, 1, 1), (0, 1, -1)]
    if signo < 0:
        rec = [(i, j, -s) for i, j, s in reversed(rec)]
    for i, j, sentido in rec:
        inicio, fin = a+2*i, b+2*j
        if sentido < 0:
            inicio, fin = fin, inicio
        assert z.f[0] == inicio % c
        z.ajustar(fin-2*i)
        assert z.paso(0, i) == (inicio-fin) % c
        assert z.f[0] == fin % c
    z.ajustar(b)
    target = Counter()
    target[r] += 2*signo
    target[(r-2) % c] -= signo
    target[(r+2) % c] -= signo
    return z.cerrar(target), z.n


def densidad(c):
    a, b, d = c, c+2, c+3
    h = 2*c-1
    q = medir(d, h, {(c+2, c), (c+3, 0)}, c)
    assert q[c] == 2*c
    n = q.total()
    if c <= 25:
        H = h*c//gcd(h, c)
        m = {(x, y) for x in [a, a+b] for y in range(0, H, c)}
        for y in range(0, H, h):
            m.add((a+b+c+2, y+c))
            m.add((a+b+d, y))
        total = medir(a+b+d, H, m, c)
        assert total[c] == (2*c-1)*(H//c)+q[c]*(H//h)
        assert total[c] < 3*H
        n += total.total()
    return n


def main():
    numero = fisico = cortas = largos = celdas = pasos = 0
    for c in range(2, 102):
        if c >= 3:
            cortas += cortos(c)
        for r in range(2, c-1):
            for sentido in (1, -1):
                k, m = cuadrado(c, r, sentido)
                numero += 1
                fisico += int(k > 0)
                largos += k
                pasos += m
        celdas += densidad(c)
    print("Circuitos cortos, celdas", 2*99, cortas)
    print("Cuadrados orientados, pasos no triviales", numero, pasos)
    print("Cuadrados con medición física, celdas", fisico, largos)
    print("Celdas de la comprobación de densidad", celdas)


if __name__ == "__main__":
    main()
