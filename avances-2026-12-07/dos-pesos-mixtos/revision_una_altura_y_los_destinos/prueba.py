"""Verificación independiente de la clasificación de los destinos."""
from collections import Counter
from itertools import combinations, product


def support():
    count = 0
    for k in range(5,23):
        forms = [tuple(int(x==i) for x in range(k)) for i in range(k)]
        forms += [(0,)*k,(1,)*k]
        seen = set()
        for f,g in combinations(forms,2):
            d = tuple(x-y for x,y in zip(f,g))
            assert any(d)
            if next(j for j in d if j)<0:
                d = tuple(-x for x in d)
            assert d not in seen
            seen.add(d)
            count += 1
    print('Pares de clases antes de pasar al cociente',count)


def counters():
    count = Counter()
    for k in range(5,21):
        for u in range(1,21):
            for Q in range(0,k*u+4):
                # Dos clases iguales y una pareja cambiada.
                if Q<=1:
                    for t in (-1,0,1):
                        assert Q+u<k*u-abs(t)
                        count['dos clases'] += 1
                    # Un punto de clase cero.
                    for t in range(-u-20,30):
                        if t<-u:
                            if -u-t>Q:
                                continue
                            assert Q+t+u<(k-1)*u-2
                            count['coeficiente pequeño'] += 1
                        else:
                            # Otra recta con un máximo de K-2 puntos.
                            assert Q+(k-3)*u<(k-1)*u
                            count['segunda recta más corta'] += 1
                # Destino B desde una duración.
                if Q<=2+u:
                    assert Q+u<k*u
                    count['duración hacia B'] += 1
                # Destino B desde una recta por el negativo mínimo.
                assert 1+u<k*u and 1<(k-1)*u
                if Q+u>=k*u:
                    assert (k-1)*Q>=(k-1)**2
                    count['muchos huecos'] += 1
    for name,n in sorted(count.items()):
        print(name,n)
    det = Counter()
    for r in range(1,9):
        # Partir una fila de la identidad en dos columnas idénticas.
        # Basta ensayar la última ecuación en esas dos columnas.
        for i,x,y in product(range(r),(-1,0,1),(-1,0,1)):
            matrix = [[int(p==j) for j in range(r)]+[int(i==p)] for p in range(r)]
            matrix.append([x if j==i else -1 for j in range(r)]+[y])
            for j in range(r):
                row = matrix[-1]
                matrix[-1] = [a-b*row[j] for a,b in zip(row,matrix[j])]
            d = matrix[-1][-1]
            assert d==y-x
            det[abs(d)] += 1
    print('Módulos de determinantes',sorted(det.items()))


def boxes():
    totals = Counter()
    for n in range(5,11):
        corners = [(a,b,n-a-b) for a in range(1,n) for b in range(1,n-a)]
        for P in combinations(corners,3):
            # Filtrar por el numerador sin utilizar caminos ni secciones.
            U = Counter()
            for k in (1,2,3):
                for A in combinations(P,k):
                    v = tuple(map(min,zip(*A)))
                    for j in range(4):
                        for I in combinations(v,j):
                            U[sum(I)] += (-1)**(k+j+1)
            unif = set()
            for a in range(1,n):
                for b in range(a,n):
                    for c in range(b,(n-a-b)//2+1):
                        w = a,b,c,n-a-b-c
                        T = Counter({0:1,n:-3})
                        for x in w:
                            T[n-x] += 2
                        for x,y in combinations(w,2):
                            T[n-x-y] -= 1
                        if U==T:
                            unif.add(sorted((x+y for x,y in combinations(w,2)))[-2])
            if not unif:
                continue
            w2 = min(unif)
            totals['ternas compatibles con el uniforme'] += 1
            for i in range(3):
                for p in P:
                    s = max([0]+[v[i] for v in P if v!=p and
                                 all(v[j]>=p[j] for j in range(3) if j!=i)])
                    assert p[i]-s<w2
                    totals['duraciones'] += 1
                    if p[i]-s==w2-1:
                        totals['a una unidad de la cota'] += 1
    for name,n in sorted(totals.items()):
        print(name,n)


if __name__=='__main__':
    assert __debug__
    support()
    counters()
    boxes()
