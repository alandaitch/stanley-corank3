"""Control independiente de los levantamientos y los circuitos de CDFX1."""
from itertools import product
from math import gcd


def paso(c, a, u, d, tipo):
    if tipo == 2:
        return (a, d, u), (1, (u-d) % c)
    return ((u+tipo) % c, (a-tipo) % c, d), (0, (a-u-tipo) % c)


def coordenada(D, i, m):
    """Coordenadas libres de dos funciones impares en el grupo cíclico."""
    u = m % D
    if 2*u % D == 0:
        return None, 0
    indice = i*((D-1)//2) + min(u, D-u)-1
    return indice, 1 if 2*u < D else -1


def levantar(c, t):
    """Por traslación común basta considerar la fase central nula."""
    D = gcd(c, t)
    cuenta = 0
    for a, d, tipo in product(range(c), range(c), range(3)):
        meta, valor = paso(D, a % D, 0, d % D, tipo)
        u, z = 0, d
        if tipo < 2:
            for _ in range(c//D):
                m = (a-u-tipo) % c
                if m < D:
                    break
                # Ajuste efectivo por IFC e IAL terminales.
                m1 = (u-z-t) % c
                u, z = (u-m1) % c, (z+m1) % c
                m2 = (u-z) % c
                u, z = z, u
                assert (m1+m2) % D == 0
            assert m < D
            if m:
                assert t+((z-u) % c or c) >= c+m
        real, aporte = paso(c, a, u, z, tipo)
        assert tuple(x % D for x in real) == meta
        assert coordenada(D, *aporte) == coordenada(D, *valor)
        assert (sum(real)-a-d) % c == 0
        cuenta += 1
    return cuenta


def circuito(D, x, y, orden):
    estado = (x, 0, (-y) % D)
    matriz = [0]*(2*((D-1)//2))
    for tipo in orden:
        estado, termino = paso(D, *estado, tipo)
        i, z = coordenada(D, *termino)
        if z:
            matriz[i] += z
    return estado, matriz


def rango(D):
    """Forma las ecuaciones directamente de los dos recorridos."""
    t12, t13 = (1, 0), (2, 1, 0, 2)
    pivotes = {}
    for x, y in product(range(D), repeat=2):
        final, v = circuito(D, x, y, t12+t13)
        otro, w = circuito(D, x, y, t13+t12)
        assert final == otro == ((x-2) % D, 1 % D, (1-y) % D)
        fila = [a-b for a, b in zip(v, w)]
        for i in range(len(fila)):
            if not fila[i]:
                continue
            if i not in pivotes:
                pivotes[i] = fila
                break
            piv = pivotes[i]
            fila = [piv[i]*a-fila[i]*b for a, b in zip(fila, piv)]
            divisor = gcd(*fila) or 1
            fila = [x//divisor for x in fila]
    assert len(pivotes) == 2*((D-1)//2)
    return len(pivotes)


if __name__ == "__main__":
    for c in range(2, 21):
        cantidad = sum(levantar(c, t) for t in range(c+2, 3*c+2))
        print(f"c={c}   levantamientos={cantidad}   "
              f"rango para D={c}: {rango(c)}   sin discrepancias")
    assert rango(1) == 0
