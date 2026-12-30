"""Control auxiliar de TDFR1. Python 3.12 con aserciones activas."""
from fractions import Fraction
from random import Random


def medir(filas, ancho, k):
    # Reconstrucción por propagación simultánea en todo el tablero.
    resto = list(ancho)
    frente = filas
    hist = []
    for _ in range(k+1):
        hist.append(sum(m.bit_count() for m in frente))
        resto = [m ^ f for m, f in zip(resto, frente)]
        frente = [((l >> 1) | u) & r for l, u, r in
                  zip(frente, frente[1:]+[0], resto)]
    assert not any(resto)
    return hist


def simular(a, n, azar):
    d = 2*a-1
    k = 2*a+1
    P = (12*k//(a*(a+1))+1)*a*(a+1)
    cuerpo = set((i, j) for i in range(n) for j in range(n-i))
    libres = sorted((i, j) for i, j in cuerpo if i and j and i+j <= n-3)
    ancho = [(1 << (P*(n-y//P)))-1 for y in range(n*P)]

    def mascara(tipo):
        # Tipos 0, 1, 2 para los rectángulos. Tipo 3 con marca en cada celda.
        if tipo == 3:
            return [(1 << P)-1]*P
        if tipo in (0, 1, 2):
            u = a+int(tipo == 1)
            v = a+int(tipo == 2)
            return [sum(1 << x for x in range(u-1, P, u))
                    if (j+1) % v == 0 else 0 for j in range(P)]
        filas = mascara(0)
        y = x = 5*k//a*a+a
        alto = a+tipo-3
        borde = ((1 << (a*alto))-1) << x
        for j in range(y, y+a*alto):
            filas[j] &= ~borde
            if (j-y+1) % alto == 0:
                filas[j] |= sum(1 << i for i in range(x+a-1, x+a*alto, a))
        return filas

    placas = [mascara(i) for i in range(7)]
    hist = [medir(v, [(1 << P)-1]*P, k) for v in placas]
    assert hist[5][d+1] > 0 and hist[6][k] > 0

    def armar(asignacion):
        filas = [0]*(n*P)
        for i, j in cuerpo:
            tipo = asignacion.get((i, j), 3 if i+j == n-1 else 0)
            for h, v in enumerate(placas[tipo]):
                filas[j*P+h] |= v << (i*P)
        return medir(filas, ancho, k)

    h = armar({})
    azar.shuffle(libres)
    clave = libres[0]
    cambio = libres[1]
    tipos = {clave: 6, cambio: 4, libres[2]: 5}
    for i, c in enumerate(sorted(libres[3:])):
        tipos[c] = i*3//(len(libres)-3)
    v = armar(tipos)
    for j in range(a):
        assert v[j]-h[j] == (j+1)*(v[0]-h[0])
    for j in range(d+1, k+1):
        assert v[j] == h[j]+hist[5][j]+hist[6][j]
    tipos[cambio] = 0
    w = armar(tipos)
    assert [p-q for p, q in zip(v, w)] == [
        p-q for p, q in zip(hist[4], hist[0])]
    return sum(h)


def redondear(azar):
    x = [Fraction(azar.randrange(1, 10000), azar.randrange(1, 9))
         for _ in range(azar.randrange(3, 40))]
    N = int(sum(x))+azar.randrange(-20, 21)
    if N <= 0:
        return
    r = [u*N/sum(x) for u in x]
    z = [int(u) for u in r]
    faltan = N-sum(z)
    assert 0 <= faltan < len(x)
    for j in range(faltan):
        z[j] += 1
    assert sum(z) == N
    assert sum(abs(u-v) for u, v in zip(x, z)) <= len(x)+21


if __name__ == "__main__":
    azar = Random(617)
    datos = [simular(a, n, azar) for a in range(2, 8) for n in (8, 9, 10)]
    print("Tableros", len(datos))
    print("Celdas", sum(datos))
    for _ in range(500):
        redondear(azar)
    print("Redondeos", 500)
