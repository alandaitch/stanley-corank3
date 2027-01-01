"""Control por perfiles y composiciones. Ningún humano revisó este texto.

Cada perfil (d,b) describe d pares ordinarios y un indicador de pareja
del punto excepcional. Los controles no importan la construcción auditada.
"""
from itertools import accumulate, combinations_with_replacement, permutations, product
from bisect import bisect_left
import signal


def perfiles(k):
    return [(d,b) for d in range(k//2+1) for b in (0,1) if 2*d+b <= k-1]


def clave(modo, db):
    d,b = db
    if modo == 'diferencia':
        return d+b, -b
    if modo == 'excepcion':
        return d,b
    return b,d


def rayos(k, modo, db, w, x):
    d,b = db
    pares = [(w,w)] * d
    simples = [(w,)] * (k-1-2*d-b)
    especial = [(x,w) if b else (x,)]
    if modo == 'ordinario':
        return pares + simples + especial
    fila = pares + especial + simples
    return fila[::-1] if modo == 'diferencia' and x < w else fila


def verificar(origen, destino, delta):
    cortes = list(accumulate(origen))[:-1]
    for y in list(accumulate(destino))[:-1]:
        i = bisect_left(cortes,y)
        if i == len(cortes) or cortes[i]-y > delta:
            return False
    return True


def probar():
    n = cola = 0
    for k in range(3,16):
        for w,x in product(range(1,8),repeat=2):
            for modo,h in [('diferencia',abs(x-w)),('excepcion',x),('ordinario',w)]:
                orden = sorted(perfiles(k),key=lambda db:clave(modo,db))
                f = {db:rayos(k,modo,db,w,x) for db in orden}
                masas = {db:list(map(sum,row)) for db,row in f.items()}
                for a,b in combinations_with_replacement(orden,2):
                    libre = a == b or (modo == 'ordinario' and (a[1]==b[1] or a[0]<=b[0]))
                    libre |= modo == 'excepcion' and a[0]==b[0]
                    ventana = 1 if libre else max(1,h)
                    assert verificar(masas[a]+[ventana+1],masas[b]+[1],ventana)
                    n += 1
                for db,row in f.items():
                    puntos = [v for c in row for v in c]
                    for i,valor in enumerate(puntos):
                        if valor == max(w,x):
                            assert verificar(masas[db],puntos[:i]+puntos[i+1:],valor)
                            cola += 1
    print(n, 'transiciones entre perfiles y', cola, 'uniones al máximo.')


def barrera():
    n = 0
    for w,x,h in product(range(1,13),repeat=3):
        tipos = [(2*w,x), (w+x,w)]
        posible = any(verificar(a,b,h) for A,B in permutations(tipos)
                      for a in permutations(A+(h,)) for b in permutations(B))
        assert posible == (h >= min(w,x,abs(x-w)))
        n += 1
    print(n,'casos de tres puntos con ambos órdenes y todas las permutaciones permitidas.')


if __name__ == '__main__':
    signal.alarm(45)
    probar()
    barrera()
