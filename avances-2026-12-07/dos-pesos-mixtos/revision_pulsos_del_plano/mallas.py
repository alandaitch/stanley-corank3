"""Control de pulsos sin elegir de antemano el color de cada pieza."""
from collections import Counter, defaultdict

datos = Counter()


def comprobar(q, R):
    L, s = divmod(R, q+1)
    H = q*R
    n = H+1
    b = n*R//(q+1)
    A = H-s*q
    u = s*(s-1)//(q+1)
    # Guarda las entradas positivas como (pulso, magnitud).
    filas = [dict() for _ in range(n)]
    grupos = defaultdict(list)
    longitud = [0]*(2*q+1)
    triangular = tuple(range(1,q+1)) + tuple(range(q,0,-1))
    for i in range(R):
        for j in range(L*q):
            inicio = i*q+j*(q+1)
            if inicio >= H:
                continue
            parte = triangular[:H-inicio]
            longitud[len(parte)] += 1
            clave = (i,j)
            grupos[len(parte)].append((clave,Counter(parte)))
            for t, valor in enumerate(parte,inicio+1):
                d = j-i
                assert d not in filas[t]
                filas[t][d] = clave, valor
    assert set(longitud[1:2*q]) == {L}
    costes = []
    for v, lista in grupos.items():
        if v > q and v < 2*q:
            continue
        for idx, (p, c) in enumerate(lista):
            if v < q:
                c += grupos[2*q-v][idx][1]
            assert sorted(c) == list(range(1,q+1))
            assert len(set(c.values())) == 1
            costes.append(c[1])
    # Soporte del polinomio de todas las elecciones de grupos.
    posibles = 1
    for coste in costes:
        posibles |= posibles << coste
    assert posibles == (1 << (sum(costes)+1))-1
    resto = Counter()
    for k in range(s):
        for v in range(1,q+1):
            t = A + k*q + v
            pie = L*q-k
            for j in range(k+1):
                a = v
                if k == s-1 and j < u//2:
                    a = 0
                elif k == s-1 and j == u//2 and u % 2:
                    a = max(0,v-(q+1)//2)
                for d, valor in ((pie+2*j,a),(pie+2*j+1,q-a)):
                    if d > L*q+k or not valor:
                        continue
                    assert d not in filas[t]
                    filas[t][d] = None, valor
                    resto[valor] += 1
    assert all(resto[j] + sum(costes) == b for j in range(1,q+1))
    assert sum(costes) >= b//2
    # Aun si se asignaran colores diferentes a las dos piezas vecinas
    # en el tiempo, el salto en d sigue siendo un único cambio.
    for t in range(1,n):
        ahora, antes = filas[t], filas[t-1]
        prefijo = 0
        for d in sorted(ahora.keys() | antes.keys()):
            assert 1-R <= d <= L*q+s-1
            clave, x = ahora.get(d, (None,0))
            anterior, y = antes.get(d, (None,0))
            if x and y:
                assert clave == anterior
            prefijo += x-y
            assert prefijo in (0,1)
        assert prefijo == 1 and sum(x for _,x in ahora.values()) == t
    assert 2*R-L-1 <= H
    datos['perfiles'] += 1
    datos['opciones de b1'] += b+1
    datos['u impar' if u%2 else ('u par positivo' if u else 'u nulo')] += 1


if __name__ == '__main__':
    for q in range(2, 19):
        for R in range(q+1,4*(q+1)+1):
            if R*(R-1) % (q+1) == 0:
                comprobar(q,R)
    for q, R in ((2,66),(3,69),(12,91),(29,51),(35,64)):
        assert R*(R-1)%(q+1) == 0
        comprobar(q,R)
    print(dict(sorted(datos.items())))
    print('OK')
