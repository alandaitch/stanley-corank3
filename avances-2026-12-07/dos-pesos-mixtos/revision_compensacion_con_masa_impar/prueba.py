"""Revisión independiente de los cambios con una sola masa impar."""
from collections import Counter
from itertools import product

def reparto():
    cuenta = Counter()
    for masa in range(3,136,2):
        for c in range(masa//3+1):
            for b in range((masa-3*c)//2+1):
                a = masa - 3*c - 2*b
                bits = (1 << (a+1))-1
                for _ in range(b):
                    bits |= bits << 2
                for _ in range(c):
                    bits |= bits << 3
                for x in range(0,masa-2,2):
                    y = masa-x
                    falla = not ((bits >> x)&1)
                    key = (x%3,y%3,a,b)
                    assert falla == (key in ((1,2,0,0),(2,1,0,0),(1,1,0,1),(2,2,1,0)))
                    if falla:
                        assert y >=5
                        if masa>=85:
                            assert c>=28
                            assert x>=4 or x%3==2
                    cuenta[key if falla else 'ordinario'] += 1
    print('Repartos',sum(cuenta.values()))
    print('Ordinarios',cuenta.pop('ordinario'))
    for key in sorted(cuenta):
        print(key,cuenta[key])

def rotacion():
    # En x=0,1 se ubican las dos columnas de H. En x=2,3,4 se ubica V.
    matriz = {}
    for y,r in enumerate(['22432','11321','00432','321','210']):
        for x,v in enumerate(r,5-len(r)):
            matriz[x,y] = int(v)
    objetivo = Counter(i+j for i,j in product(range(3),repeat=2))
    objetivo += objetivo
    objetivo.update(range(3))
    assert Counter(matriz.values()) == objetivo
    n = 0
    # Toda sucesora externa admisible, incluso sin sucesora.
    for y2,y3,y4,v0,v1,v2 in product(range(1,6),range(6),range(6),range(6),range(6),range(1,6)):
        bordes = {(5,j):e for j,e in enumerate([1,0,y2,y3,y4])}
        bordes.update({(x,3):e for x,e in enumerate([v0,v1])})
        bordes[2,5] = v2
        for x,y in sorted(matriz,reverse=True):
            actual = 0
            if matriz[x,y]:
                actual = 1+min(bordes.get((x+1,y),9),bordes.get((x,y+1),9))
            assert actual == matriz[x,y]
            bordes[x,y] = actual
        assert min(bordes[x,0] for x in range(5))>=1
        assert all(bordes[2,y]>=2 for y in (3,4))
        n += 1
    print('Entornos de la nueva esquina',n)

def cotas():
    n = 0
    for a in range(28,501):
        for d in range(3):
            for b in range(a+1):
                if b*2<=a:
                    val = b*(3*a+d)
                else:
                    val = b*(2*a-b+d)+(a-b)*(a+b)
                assert 2*val<=3*a*a+4*a
                G = 3*a+d+2
                assert 2*(a*G-val) >= a*(G-2)
                assert 11*a*(G-2)>=280*G
                n += 1
    print('Controles de las cotas',n)

if __name__ == '__main__':
    reparto()
    rotacion()
    cotas()
