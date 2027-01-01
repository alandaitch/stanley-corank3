"""Control independiente por recurrencia local de distancias. Python 3.10."""
from collections import Counter


def comparar(c, anchos, bases, cimas, marcas):
    """Las coordenadas del borde izquierdo terminan en x=0."""
    extremo = [0, anchos[1], sum(anchos[1:])]
    inferior = min(bases) - c
    superior = max(cimas) + c
    for x, b, h in zip(extremo, bases, cimas):
        marcas.update((x, y) for y in range(b, inferior - 1, -c))
        marcas.update((x, y) for y in range(h + c, superior + c + 1, c))
    infinito = 20 * sum(anchos)
    encima = {}
    q = [Counter(), Counter(), Counter()]
    for y in range(superior + c, inferior - 1, -1):
        derecha = infinito
        for i in [2, 1, 0]:
            borde = extremo[i]
            for x in range(borde, borde - anchos[i], -1):
                d = 0 if (x, y) in marcas else 1 + min(derecha, encima.get(x, infinito))
                derecha = encima[x] = d
                if y > superior:
                    continue
                assert d <= max(anchos) + c - 2
                if bases[i] < y <= cimas[i]:
                    q[i][d] += 1
                else:
                    fase = bases[i] if y <= bases[i] else cimas[i]
                    assert d == borde - x + (fase-y) % c, (anchos, x, y, d)
    total = q[0] + q[1] + q[2]
    assert all(total[j] == (j+1) * total[0] for j in range(c))
    assert sum(total.values()) == sum(
        a * (h-b) for a, h, b in zip(anchos, cimas, bases))
    return q


def bloque(c, ancho, a, y, h, medio, fase):
    p, l = c + 2, c + 3
    if medio:
        anchos = (p, p, l)
        bases = (fase, 0, 0)
        cimas = (fase, h, 0)
        inicio = 0
    else:
        anchos = (p, p + l - ancho, ancho)
        bases = (0, fase, 0)
        cimas = (0, fase, h)
        inicio = anchos[1]
    marcas = {(inicio + a, y), (inicio + ancho, h)}
    q = comparar(c, anchos, bases, cimas, marcas)[1 if medio else 2]
    assert q[0] == 2 and max(q) <= 2*c+1
    return c*q[0]-h, q[c]-2*c, q[c+1]-2*c


def cruce(c, A, positivo):
    p, l = c+2, c+3
    if positivo:
        r, H, d, h = 2, c+4, c, 2
        marcas = {(2,c), (p,c+4)}
    else:
        r, H, d, h = c-1, 3*c-3, c-3, c-1
        marcas = {(c-1,c), (c,2*c-1), (p,3*c-3)}
    marcas.update({(p+d,h), (p+l,h+d)})
    izq, centro, der = comparar(c, (A,p,l), (r,0,h-c), (c,H,h+d), marcas)
    assert izq == Counter(i+j for i in range(A) for j in range(r,c))
    assert der == Counter(i+j for i in range(l) for w in [c,d] for j in range(w))
    assert max(centro) <= 2*c+1
    # Otra partición de los rectángulos centrales.
    if positivo:
        regiones = [(0,2,c), (c,c,2), (0,p,4), (4,c,c-2)]
    else:
        regiones = [(0,c-1,c), (0,c,c-1), (c-1,1,1),
                    (c-3,3,c-1), (c-2,2,c), (0,p,c-2)]
    assert centro == Counter(esp+i+j for esp,u,v in regiones
                             for i in range(u) for j in range(v))
    # Módulo F_AP y rectángulos, la primera columna aporta -[P][r].
    q = centro + der
    q.subtract(i+j for i in range(p) for j in range(r))
    assert all(q[j] == (j+1)*q[0] for j in range(c))
    assert all(v == 0 or j <= 2*c+1 for j,v in q.items())
    return (H+d-r) % c, q[c]-c*q[0], q[c+1]-c*q[0]


if __name__ == '__main__':
    bloques = cruces = ampliaciones = 0
    for c in range(6, 21):
        p, l = c + 2, c + 3
        for fase in range(c):
            assert bloque(c, l, p, c, 2*c-1, False, fase) == (1,0,0)
            assert bloque(c, p, c, c+3, 2*c+1, False, fase) == (-1,0,0)
            assert bloque(c, p, c+1, c, 2*c-1, False, fase) == (1,0,-1)
            assert bloque(c, p, c, c+3, 2*c+1, True, fase) == (-1,0,0)
            bloques += 4
        for A in (p, l, l+1, 2*c+2, 4*c+1):
            assert cruce(c, A, True) == (2,1,2), (c, A, cruce(c,A,True))
            assert cruce(c, A, False) == ((-5) % c,-3,-5), (c, A, cruce(c,A,False))
            cruces += 2
        for A in range(p, 4*c+3):
            s = A + p + l
            j = c + s % c
            assert (s-j)*(p+l) - A*j == s*(p+l-j) > 0
            assert s >= max(A,l) + 2*c + 2
            ampliaciones += 1
    print('c de 6 a 20')
    print('Reemplazos con fases', bloques)
    print('Cruces con distintos anchos izquierdos', cruces)
    print('Comprobaciones de la ampliación', ampliaciones)
