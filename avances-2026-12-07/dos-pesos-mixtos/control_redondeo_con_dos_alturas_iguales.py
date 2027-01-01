"""Controles locales del desdoblamiento. No intervienen en la prueba."""
from itertools import permutations, product
from collections import Counter


def terminos():
    # Una palabra por camino positivo. Las letras j se sitúan antes y
    # después de D. La palabra terminal se lee de izquierda a derecha.
    n, validos = 0, 0
    for m in range(2, 6):
        R = tuple(range(m))
        for P in product('ABD', repeat=m):
            A, B, D = ([k for k in R if P[k] == letra] for letra in 'ABD')
            if not A or not B:
                continue
            for U, V in product(permutations(D), repeat=2):
                for i, j in product(range(m+1), repeat=2):
                    n += 1
                    # Se cuentan todas las incidencias k -> l en ambos
                    # caminos positivos. Se admiten palabras de prueba
                    # que podrían no proceder de una geometría.
                    counts = Counter()
                    for limit, terminal, order in ((i,A,U),(j,B,V)):
                        rest = Counter(R) + Counter(range(limit))
                        rest.subtract(terminal)
                        rest.subtract(order)
                        W = sorted(rest.elements(),reverse=True) + list(order) + terminal[::-1]
                        for a,k in enumerate(W):
                            for l in W[a+1:]:
                                counts[k,l] += 1
                    if all(counts[k,l] <= (k<i)+(k<j) for k in R for l in R if l>k):
                        validos += 1
                        assert D == list(range(len(D)))
                        assert list(U) == list(V) == D[::-1]
                        assert min(i,j) >= len(D)
    print('Distribuciones y órdenes',n,'compatibles con las cotas',validos)


def signos():
    eventos = 'ABabuv'
    # A,B son esquinas negativas. a,b son huecos no enteros y
    # u,v los enteros de los caminos positivos.
    aceptados=Counter()
    for orden in permutations(eventos):
        if orden.index('A') > orden.index('B'):
            continue
        cruces = [k for k in orden if k in 'ABab']
        slope = {k:(-1 if i%2 else 1) * (-1 if k in 'AB' else 1)
                 for i,k in enumerate(cruces)}
        if slope['A'] != -slope['B']:
            continue
        for c in range(len(orden) + 1):
            principio = orden.index('A')
            final = orden.index('B')
            if slope['A'] == 1:
                if c != 0:
                    continue
                tramo = orden[:principio]
            else:
                if not principio < c <= final:
                    continue
                tramo = orden[principio+1:c]
            lam = sum(k in 'uv' for k in tramo)
            mu = sum(1 if k in 'au' else -1 for k in tramo)
            if lam != 0 or mu != 1:
                continue
            assert slope['a'] == slope['A'] and slope['b'] == slope['B']
            aceptados[slope['A']] += 1
    assert min(aceptados.values()) > 0 and len(aceptados) == 2
    print('Lecturas con los dos signos',sorted(aceptados.items()))


def etiquetas():
    # Magnitudes en unidades pequeñas. Las sumas son suficientes
    # aquí porque solo se comprueban los cambios de cada paso.
    n=0
    for a,b,h,c,e in product(range(3,8), range(9,14), range(7), range(1,5),range(1,5)):
        D=list(range(17,17+h))
        J=41
        t=c
        I=43+e
        P=J+a+b+sum(D)-I
        assert P>0
        def camino(masa, pasos, destino):
            r=[]
            for p in pasos:
                masa-=p
                r.append(masa)
            assert masa==destino
            return r
        H=sum(D)
        q=camino(2*J+a+H,[J-t]+D+[J-t,2*t],a)
        r=camino(2*J+b+H,[J-t,2*t]+D+[J-t],b)
        assert q[0]==J+a+H+t and q[-2:]==[a+2*t,a]
        assert r[:2]==[J+b+H+t,J+b+H-t] and r[-1]==b
        for i in range(h):
            assert q[i+1]==J+a+sum(D[i+1:])+t
            assert r[i+2]==J+b+sum(D[i+1:])-t
        assert camino(J+a+b+H+t,[2*t,I-t],P)==[P+I-t,P]
        assert camino(J+a+b+H-t,[I-t],P)==[P]
        assert camino(a+I+J,[J-t,2*t,I-t],a)==[a+I+t,a+I-t,a]
        n+=1
    print('Cambios de caminos',n)


if __name__=='__main__':
    terminos()
    signos()
    etiquetas()
