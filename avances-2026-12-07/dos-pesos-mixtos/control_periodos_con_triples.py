"""Comprobaciones de Períodos con triples. Usar sin -O."""
from collections import Counter, deque


def histograma(valores):
    cuenta = Counter(valores)
    return [cuenta[j] for j in range(max(cuenta)+1)]


def comprobar(p, q, r, s, t, esperado):
    assert p+q+r == s+t and min(s,t) > max(p,q,r)
    u = t-r
    v = s-p
    assert 0 < u < p and 0 < v < r and u+v == q
    d = p*r - (p-u)*(r-v)
    # Identificar las clases por la matriz adjunta, reducida módulo d.
    def clase(x,y):
        return ((r*x + (p-u)*y) % d, ((r-v)*x + p*y) % d)
    pendientes = deque([(0,0)])
    dist = {clase(0,0): 0}
    while pendientes:
        x, y = pendientes.popleft()
        for i,j in ((x+1,y), (x,y+1)):
            c = clase(i,j)
            if c not in dist:
                dist[c] = i+j
                pendientes.append((i,j))
    assert len(dist) == d
    simbolos = {clase(x,y): x+y for x in range(p) for y in range(r)
                if x < u or y < v}
    assert simbolos == dist
    assert histograma(dist.values()) == esperado


def reticulas(limite):
    total = 0
    for k in range(2, limite+1):
        prefijo = [1,2]+[3]*(k-1)
        comprobar(3, k+1, k+1, k+2, k+3, prefijo+[1])
        comprobar(3, k+1, k+2, k+3, k+3, prefijo+[2])
        total += 2
        if k >= 4:
            comprobar(4, k, k+2, k+3, k+3, [1,2,3]+[4]*(k-3)+[3,2])
            total += 1
        if k >= 5:
            comprobar(5, k, k, k+2, k+3, [1,2,3,4]+[5]*(k-4)+[3,1])
            total += 1
        if k >= 6:
            comprobar(6, k, k, k+3, k+3, [1,2,3,4,5]+[6]*(k-5)+[4,2])
            total += 1
    print(f'Retículas ensayadas hasta {limite} inclusive. Total {total}.')


def siete():
    marcas = [(2,0),(6,1),(2,3),(5,4),(8,4),(3,7),(7,7)]
    dist = {}
    for j in range(5):
        for x,y in marcas:
            for u in range(j+1):
                k, f = divmod(y-j+u,8)
                dist.setdefault(((x-u+2*k) % 9, f), j)
    assert histograma(dist.values()) == [7,14,21,18,12]
    print('Patrón de siete marcas.')
    for y in range(8):
        print(*(dist[x,y] for x in range(9)))


def triangulo(a, b):
    h = a*((b+a-1)//a)
    w = 2*a*b
    l = h+b
    marcas = [set() for _ in range(l)]
    marcas[0] = set(range(0,w,a))
    marcas[h] = set(range(0,w,b))
    for s in range(a,h,a):
        for c in range(0,w,2*b):
            marcas[s].update(range(c,c+h-s+1,a))
    # Partir con la última fila marcada. A partir de distancia b-1
    # ninguna marca anterior permite acortar un camino a esa fila.
    anterior = [b+a]*w
    frecuencias = Counter()
    for u in range(h, h+2*l):
        fila = [min(x,y)+1 for x,y in zip(anterior,anterior[1:]+anterior[:1])]
        for x in marcas[u % l]:
            fila[x] = 0
        if u == h+l-1:
            antes = fila
        if u >= h+l:
            frecuencias.update(fila)
        anterior = fila
    assert antes == anterior
    assert sum(frecuencias.values()) == w*l and max(frecuencias) <= b+a-2
    for j in range(a):
        assert frecuencias[j] == (j+1)*frecuencias[0]
    for j in range(2*a-1, b):
        assert frecuencias[j] == a*(2*b+h+1+j)
    return frecuencias


if __name__ == '__main__':
    assert __debug__
    reticulas(125)
    siete()
    casos = 0
    for a in range(2, 10):
        limite = 75 if a == 3 else 32
        for b in range(2*a,limite+1):
            triangulo(a,b)
            casos += 1
    print(f'Triángulos comprobados con a de 2 a 9. Total {casos}.')
