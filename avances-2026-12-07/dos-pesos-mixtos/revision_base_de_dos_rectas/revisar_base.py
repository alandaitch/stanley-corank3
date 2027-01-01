"""Control por el ideal generado por sitios y por los complementos del dual."""

from math import comb
from collections import Counter


def geometria(q):
    # Elimine la recta del infinito y la recta vertical por cero.
    # Se usa de forma explícita solo en orden primo.
    if all(q % r for r in range(2, q)):
        puntos = [(x,y) for x in range(1,q) for y in range(q)]
        rectas = [{P for P in puntos if P[0]==a} for a in range(1,q)]
        rectas += [{P for P in puntos if (P[1]-a*P[0])%q==b}
                   for a in range(q) for b in range(q)]
        assert Counter(map(len,rectas)) == {q:q-1, q-1:q*q}
        assert all(sum(P in L for L in rectas) == q+1 for P in puntos)


def h_dual(q):
    m = q*(q-1)
    H = [0]*(m-2)
    for r in range(3,m+1):
        # Los no generadores de r puntos están en una recta única.
        cantidad = comb(m,r) - (q-1)*comb(q,r) - q*q*comb(q-1,r)
        for j in range(r-2):
            H[m-r+j] += (-1)**j * cantidad * comb(r-3,j)
    return H


def escalera(u,v,m,g):
    # Exhaustividad de los intervalos de g, por exceso hasta el próximo corte.
    c = u + (-u)%g
    return 0 < c < m and v <= m-c


def sitios(q):
    d = q-1
    m = q*d
    for u in range(1,d*d+1):
        col = (u-1)//d
        for h in range(d-col):
            z = h*d
            # Un sitio por extremo de columna, más otro si hay división.
            if u+z+d < m:
                yield u,m-u-z-d,z+d
            r,s = divmod(u-1,q)
            if h == 0:
                if not s:
                    continue
                v = d-s + int(d-s < r+1)
                # La letra r+1 se repite en el hueco r+1.
            else:
                v = d-1-(u-1)%(d-1)
            assert 1 <= v < d
            yield u,m-u-z-v,z+v


def control(q):
    d = q-1
    m = q*d
    geometria(q)
    Y = [[0]*(m+1) for i in range(m+1)]
    k = 0
    for u,y,v in sitios(q):
        assert min(u,y,v) > 0 and u+y+v == m
        assert not Y[u][v]
        Y[u][v] = y
        k += 1
    # Altura real por divisores de sitios, sin usar etiquetas ni contactos.
    h = [0]*(m-1)
    ancho = columnas = 0
    for u in range(m-1,0,-1):
        for v in range(m-u-1,0,-1):
            y = max(Y[u][v],Y[u+1][v],Y[u][v+1])
            Y[u][v] = y
            assert not y or escalera(u,v,m,d)
            if not y:
                continue
            assert escalera(u,y,m,q)
            assert escalera(v,y,m,d)
            ancho += y
            columnas += 1
            h[u+v-2] += 1
            h[u+v+y-2] -= 1
    for j in range(1,len(h)):
        h[j] += h[j-1]
    assert h[-1] == 0
    assert h[:-1] == h_dual(q)
    assert k == h[-2] and ancho == sum(h)
    print(q,m,k,columnas,ancho)


if __name__ == '__main__':
    assert __debug__
    print("q puntos sitios columnas celdas")
    for q in range(3,20):
        control(q)
