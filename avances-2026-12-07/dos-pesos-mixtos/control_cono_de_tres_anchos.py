"""Comprobación finita del cuadrado y de las densidades de CRTX1."""
from collections import Counter


def error(c, r):
    return tuple(c*(i < r % c)-r % c for i in range(c))


def enlace(c, S, a, b, tau):
    fases = [a, b-tau, S-a-b+tau]
    for inicio, fin in ((a, b), (b, a)):
        r = (fases[0]-fases[1]-tau) % c
        assert r == (inicio-fin) % c
        h = (fases[2]-fases[1]-1) % c+1
        assert r == 0 or h >= (r-1) % c
        fases[0] -= r
        fases[1] += r
        assert fases[0] % c == fin % c


def cuadrado(c, a, b):
    S = 2*a+b
    for i in (0, 1):
        for j in (0, 1):
            enlace(c, S, a+i, b+j, i*(c+1))
    # Se suman las dos correcciones de la pareja terminal que
    # sustituyen el error de los enlaces recorridos en sentido inverso.
    r = a-b
    filas = [error(c, d) for d in (r, -r-1, r, 1-r)]
    suma = list(map(sum, zip(*filas)))
    for d in (r+1, r-1):
        for i, (u, v) in enumerate(zip(error(c, d), error(c, -d))):
            suma[i] -= u+v
    assert suma == [2*u-v-w for u, v, w in
                    zip(error(c, r), error(c, r+1), error(c, r-1))]


def alturas(c, w, h, marcas, objetivo):
    # Se mide una copia, permitiendo usar también la siguiente.
    destinos = marcas+[(a, b+h) for a, b in marcas]
    hist = Counter()
    for x in range(1, w+1):
        for y in range(1, h+1):
            k = min(a+b-x-y for a, b in destinos if a >= x and b >= y)
            hist[k] += 1
    assert max(hist) <= 2*c
    assert all(hist[j] == (j+1)*len(marcas) for j in range(c))
    assert hist[c] == objetivo
    return hist.total()


def main():
    cuadrados = celdas = 0
    for c in range(2, 161):
        # Cada diferencia se ensaya en una traslación.
        for r in range(c):
            a = (r*r-1) % c
            cuadrado(c, a, a-r)
            cuadrados += 1
        p, x = c+1, c+2
        W = x+2*p
        celdas += alturas(c, W, c, [(c, c), (c+x, c), (W, c)], 3*c-1)
        celdas += alturas(c, p, p, [(p, p)], p)
        celdas += alturas(c, p, 2*c-1, [(c, c), (p, 2*c-1)], 2*c-1)
        celdas += alturas(c, x, 2*c+1, [(p, p), (x, 2*c+1)], 2*p)
    print("Módulos de 2 a 160. Cuadrados", cuadrados)
    print("Celdas en las cuatro comparaciones", celdas)


if __name__ == "__main__":
    main()
