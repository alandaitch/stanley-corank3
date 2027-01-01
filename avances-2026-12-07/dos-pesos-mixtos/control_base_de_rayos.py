"""Base de rayos de puntos de peso uno. Alturas, contactos y proyecciones."""

from collections import Counter


def ordinaria(k, b, u):
    # Grupo de b columnas de altura k*b. u va de 1 a b.
    corte = b-u
    partes = [r for r in (corte, b-1-corte) if r]
    fila = partes*k
    pos = 0 if k >= b-1 else len(partes)
    return fila[:pos] + [k] + fila[pos:]


def modulo(b, u):
    h = b*(b-1)
    cortes = {0, h}
    for t in range(1, b):
        cortes.add(t*b-u)
        cortes.add(t*(b-1) if t<u else t*b)
    orden = sorted(cortes)
    return [y-x for x,y in zip(orden,orden[1:])]


def partes(k, b, u, especial):
    if especial:
        assert k % b == 0
        return [k] + modulo(b,u)*(k//b)
    return ordinaria(k,b,u)


def base(q,b,especial):
    assert 2 <= b <= q
    if especial:
        assert (q-1)%b == 0
    m = q*b
    alturas = Counter()
    previo = set()
    sitios = []
    for k in range(q-1, -1, -1):
        for u in range(1, b+1):
            x = (q-1-k)*b+u
            lista = partes(k,b,u,especial and k==q-1) if k else []
            assert sum(lista) == k*b
            if u<b:
                lista.append(b-u)
            alturas.update(lista)
            z = 0
            cortes = set()
            for a in lista:
                assert a>0
                z += a
                assert not previo or z in previo or z+1 in previo
                cortes.add(z)
                y = m-x-z
                if y:
                    assert y>0
                    assert x+(-x)%b+z <= m
                    assert x+(-x)%b+y <= m
                    if especial:
                        assert z+(-z)%b+y <= m
                    sitios.append((x,y,z))
            assert z==m-x
            previo=cortes
    esperado = Counter({r:q*q for r in range(1,b)})
    esperado.update({r:b for r in range(1,q)})
    assert alturas==esperado
    return sitios


def vector_h(q,b,sitios):
    m = q*b
    columna = [[0]*(m+1) for i in range(m+1)]
    for x,y,z in sitios:
        columna[x][z] = y
    D = [0]*(m-1)
    for x in range(m-1,0,-1):
        for z in range(m-x-1,0,-1):
            alto = max(columna[x][z],columna[x+1][z],columna[x][z+1])
            columna[x][z] = alto
            D[x+z-2] += 1
            D[x+z+alto-2] -= 1
    s = 0
    H = []
    for d in range(m-2):
        s += D[d]
        H.append(s)
    assert H[-1]==len(sitios)
    num = Counter({0:1})
    num[m-q] -= b
    num[m-b] -= q*q
    num[m-1] += m*q
    num[m] -= len(sitios)
    T = H + [0]*3
    for j in range(m+1):
        assert T[j]-3*T[j-1]+3*T[j-2]-T[j-3] == num[j]
    return sum(H)


if __name__ == '__main__':
    assert __debug__
    for q in range(3,26):
        casos = 0
        for b in range(2,q+1):
            for especial in (False,True):
                if especial and (q-1)%b:
                    continue
                S = base(q,b,especial)
                casos += 1
                if q<=12 or (q,b,especial)==(19,6,True):
                    total = vector_h(q,b,S)
                    if (q,b,especial)==(19,6,True):
                        print("tres proyecciones q=19 b=6", "sitios",len(S),"celdas",total)
        print("q",q,"casos",casos)
