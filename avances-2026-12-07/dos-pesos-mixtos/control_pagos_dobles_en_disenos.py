"""Verifica el criterio de cadenas de Reparto global sin expandir las filas."""
from math import isqrt
from collections import Counter


def tr(k):
    return k * (k - 1) // 2


class Capacidades:
    def __init__(self, n, h):
        self.n = n
        self.h = h
        self.libre = bytearray([1]) * n
        self.libre[0] = 0
        self.F = self.cima = n - 1
        self.suma = tr(n)
        self.W = self.z = 0

    def retirar(self, d, regular=False):
        assert 0 < d < self.n and self.libre[d]
        self.libre[d] = 0
        self.F -= 1
        self.suma -= d
        if not regular:
            self.z += 1
            assert self.z <= 2 * self.h

    def reservar(self, v):
        d = self.libre.find(b'\1', v)
        assert v <= d <= v + 2 * self.h
        self.retirar(d)
        self.W += d - v

    def mayores(self, p):
        assert self.F > p
        f = []
        pos = self.cima
        while len(f) <= p:
            if self.libre[pos]:
                f.append(pos)
            pos -= 1
        return f

    def regular(self, f, q):
        if q:
            for x in f[:q+1]:
                self.retirar(x, True)
            self.cima = f[q] - 1
            self.W += f[0] - f[1]


def parametros(n, lineas):
    assert sum(tr(k) * u for L in lineas for k, u in L) == tr(n)
    b = sum(u for L in lineas for k, u in L)
    h = sum(L[0][0] - 1 for L in lineas)
    R = [[sum(max(k-i-1, 0)*u for k, u in L)
          for i in range(1, L[0][0]-1)] for L in lineas]
    r = [isqrt(2*t[0]) for t in R]
    D = min(L[0][1] - u for L, u in zip(lineas, r)) - 2*h
    assert D >= 40*h
    P = 1 + isqrt(1 + 2304*h*h // D)
    assert b >= sum(r) + 14*h + 4*h*P + tr(P+1)
    assert sum(sum(a) + a[0] for a in R) + b == tr(n)
    K = max(L[0][0] for L in lineas)
    J = h - 1
    assert all(L[0][1] > 1 for L in lineas) and K >= 3
    assert b < (n-1)//2 + tr(J+1)
    return b, h, R, sum(r), D, P


def control(nombre, n, lineas):
    b, h, R, r, D, P = parametros(n, lineas)
    C = Capacidades(n, h)
    registro = Counter()
    entro_final = False
    for e, pedido in enumerate(R):
        cola = []
        nu = pedido.copy()
        sumas = [0]*len(nu)
        while nu or cola:
            p = len(nu)
            F = C.F
            if not entro_final and F < 32*h:
                entro_final = True
                niveles = p + sum(map(len, R[e+1:]))
                assert C.W <= r + 10*h and niveles <= P
                registro['vivos'] = niveles
            vivo = sum(nu) + (nu[0] if nu else 0)
            vivo += sum(sum(t)+t[0] for t in R[e+1:])
            assert vivo == C.suma + C.W - b
            assert all(a-b >= D for a,b in zip(nu, nu[1:]))
            pagos = nu.copy()
            sig = []
            q = 0
            if p:
                f = C.mayores(p)
                if F >= 32*h:
                    while q < p and nu[q] > 2*F - 18*h:
                        q += 1
                else:
                    while q < p and nu[q] >= f[q+1]:
                        q += 1
                C.regular(f, q)
                pagos[:q] = f[1:q+1]
                registro['regulares'] += q
                if F < 32*h:
                    for i in range(p-1, q-1, -1):
                        C.reservar(nu[i])
                        if i == 0:
                            C.reservar(nu[i])
                        registro['simples'] += 1
                elif q < p:
                    ult = cola[0] if cola else 0
                    anterior = ult
                    sig = [0]*(p-q)
                    for i in range(p-1, q-1, -1):
                        d = max(nu[i]//2 + 1, ult + 1)
                        x = max(d, anterior + 1)
                        while not C.libre[x] or not C.libre[nu[i]-x]:
                            x += 1
                            registro['rechazos'] += 1
                        y = nu[i]-x
                        assert 0 < y < x <= min(F-2*h, d+5*h)
                        C.retirar(x)
                        C.retirar(y)
                        pagos[i] = anterior = x
                        sig[i-q] = y
                        registro['dobles'] += 1
                    if not q:
                        C.reservar(pagos[0])
                        C.reservar(sig[0])
            cadena = pagos + cola
            assert all(x > y for x,y in zip(cadena, cadena[1:])) and cadena[-1] > 0
            for i, v in enumerate(cadena):
                sumas[i] += v
            nu = [x-y for x,y in zip(nu[:q], pagos)]
            if nu and nu[-1] == 0:
                nu.pop()
            assert all(x > 0 for x in nu)
            cola = sig
        assert pedido == sumas
    assert C.suma + C.W == b
    assert C.F == sum(C.libre)
    assert C.suma == sum(i for i, x in enumerate(C.libre) if x)
    print(nombre, 'n', n, 'b', b, 'h', h, 'D', D, 'P', P)
    print(dict(sorted(registro.items())), 'libres', C.F, 'desperdicio', C.W)


if __name__ == '__main__':
    q = 2048
    n = q*q + q + 1
    b1 = (n + 2)//3
    control('PG', n, [[(q+1, n-b1)], [(q+1, b1)]])
    m = q//2
    control('AG recortado', q*q-m,
            [[(q-1, m*q)], [(q, (q-m)*q + q-1), (q-m, 1)]])
