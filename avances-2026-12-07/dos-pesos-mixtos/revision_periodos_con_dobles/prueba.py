"""Control de PCD1 por caminos mínimos y certificados enteros positivos."""
from collections import Counter, deque


def edades(w, h, marcas, pasos, otros):
    # Posiciones codificadas por y*w+x. Recorrido desde todas las marcas.
    assert marcas
    for x, y in marcas:
        for dx, dy in pasos + otros:
            assert ((x + dx) % w, (y + dy) % h) not in marcas
    dist = [-1] * (w * h)
    cola = deque()
    for x, y in marcas:
        dist[y*w + x] = 0
        cola.append(y*w + x)
    while cola:
        i = cola.popleft()
        y, x = divmod(i, w)
        for dx, dy in pasos:
            j = (y + dy) % h * w + (x + dx) % w
            if dist[j] == -1:
                dist[j] = dist[i]+1
                cola.append(j)
    assert min(dist) == 0
    q = Counter(dist)
    assert q[1] == 2*q[0]
    return dist, q


def triangulo(b, segundo=False):
    h = b if segundo else b - b % 2
    w, l = 2*b, h+b
    marcas = {(x, 0) for x in range(0, w, 2)} | {(0, h), (b, h)}
    for u in range(2, h-1, 2):
        for x in range(h-u, -1, -2):
            if segundo and x == 1:
                marcas.add((0, u))
            else:
                marcas.add((x, u))
    if segundo:
        assert b % 2 and b >= 5
        marcas.add((1, b-2))
    dist, q = edades(w, l, marcas, ((0, 1), (-1, 1)), ((1, 0),))
    assert max(q) <= b
    # La fila de la marca se deduce de la distancia, incluso en empates.
    parte = Counter(((i//w - d) % l, d) for i, d in enumerate(dist))
    for j in range(3 + segundo, b):
        assert parte[0, j] == 2*b-h+3-j-(j == h)
        assert parte[h, j] == 2*(1+j)
        for u in range(2, h-1, 2):
            assert parte[u, j] == 4
        if segundo:
            assert parte[b-2, j] == 2
        assert q[j] == 2*b+h+1+j-(j == h)
    if segundo and b == 5:
        assert [parte[u, 3] for u in (0,2,3,5)] == [5,4,2,8]
    return [q[j] for j in range(b+1)]


def borrado(b):
    m = 2*b-1
    # Una sola supresión por cuadrado de período 2m, mayor que 2b.
    # La zona afectada no cambia al ampliar el período a m*(2b+1).
    t = 2*m
    marcas = {(x, (x+j) % t) for x in range(t) for j in (0, m)} - {(0,0)}
    dist, q = edades(t, t, marcas, ((-1,0), (0,-1)), ((1,-1),))
    assert max(q) == b
    antes = [2*t]+[4*t]*(b-1)+[0]
    assert [q[j]-antes[j] for j in range(b+1)] == [-1,-2,-1]+[0]*(b-3)+[4]
    for d in range(b):
        assert dist[(-d) % t] == dist[t*((-d) % t)] == min(d+2, m-d)
    return [q[j] for j in range(b+1)]


def borrado_denso(b):
    m = 2*b-1
    t = 2*m
    marcas = {(x,(x+m)%t) for x in range(t)} | {(x,x) for x in range(1,t,2)}
    dist, q = edades(t, t, marcas, ((-1,0), (0,-1)), ((1,-1),))
    assert max(q) == b
    d = [3,6,7]+[8]*(b-3)+[4]
    assert [q[j] for j in range(b+1)] == [m*z for z in d]
    return d


def escala(v, c):
    return [x*c for x in v]


def mas(a, b):
    return [x+y for x,y in zip(a,b,strict=True)]


def coordenadas(q):
    """Doble de las coordenadas en la base C_1 a C_b."""
    return [2*q[0]-q[2]] + [x-y for x,y in zip(q[2:], q[3:]+[0], strict=True)]


def verifica(b):
    # Construir una combinación positiva P de los patrones auxiliares.
    p = [0]*(b+1)
    if b >= 5:
        f = triangulo(b)
        p = f
        if b % 2:
            g = triangulo(b, True)
            if b == 5:
                # El primer patrón no cambia la diferencia q4-q3.
                p = mas(f, g)
            else:
                p = mas(escala(f, 1+max(0,g[3]-g[4])), g)
        assert all(p[i+1] > p[i] for i in range(3,b-1))
    # Observación adicional, controlada aparte del certificado inicial.
    if b >= 5 and b % 2:
        assert 2*g[3] == 7*b+3
    assert sum(p) <= 2*b**3
    p_denso = p
    if b >= 3:
        p_denso = mas(p, escala(borrado_denso(b), 2*b**3+1))
    beta = coordenadas(p_denso)
    assert max(beta[:-2], default=-1) <= -1
    assert max(beta[-2:]) < 15*b**3
    if b >= 3:
        d = borrado(b)
        p = mas(p, escala(d, 1+max([0]+coordenadas(p)[:2])))
    cp = coordenadas(p)
    assert all(x < 0 for x in cp[:-2])
    r = [1]+[2]*(b-1)+[1]
    a = 1+max(0, *cp[-2:])
    # Escribir 2*a*R = 2*P + sum c_i*C_i con c_i>0.
    c = mas(escala(coordenadas(r),a), escala(cp,-1))
    assert min(c) >= 1
    total = escala(p,2)
    for i, ci in enumerate(c,1):
        total = mas(total, escala([1]+[2]*i+[0]*(b-i), ci))
    assert total == escala(r, 2*a)
    if b in (2,3,4,5,6,7,8,13,27,50,100,128):
        print(f'b={b}  2a={2*a}  min(c)={min(c)}  max(c)={max(c)}')


if __name__ == '__main__':
    assert __debug__
    for bb in range(2,129):
        verifica(bb)
    print('Comprobados 127 certificados positivos enteros, 126 borrados y 186 triángulos.')
