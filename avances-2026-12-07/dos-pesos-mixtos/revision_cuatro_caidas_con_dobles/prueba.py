"""Controles independientes para Cuatro caídas con dobles, con Python 3.12."""
from collections import Counter
from itertools import combinations, product
from math import comb


def edades(w, h, marcas, tabla=None):
    d = {}
    for y in range(h-1, -1, -1):
        for x in range(w-1, -1, -1):
            d[x,y] = 0 if (x,y) in marcas else (
                1+min(d.get((x+1,y),10000),d.get((x,y+1),10000)))
            if tabla:
                assert d[x,y] == int(tabla[h-1-y][x])
            if x == 0 or y == 0:
                assert d[x,y] >= 1
            if x == w-1 or y == h-1:
                assert d[x,y] <= 2
    return Counter(d.values())


def piezas():
    modelos = [
        ('10210 21101 21012 32110 43221',0,1,2),
        ('210210 101101 211012 322110 432101 543212',1,2,3),
        ('102101010 211012121 102110210 213221101 104321012 215432110 210543221 101101010 212212121',2,3,4),
        ('210 321',0,0,1),
        ('100 211',0,0,0)]
    for lineas,x,y,z in modelos:
        tabla = lineas.split()
        w, h = len(tabla[0]), len(tabla)
        marcas = {(i,h-j-1) for j,f in enumerate(tabla) for i,c in enumerate(f) if c == '0'}
        q = edades(w,h,marcas,tabla)
        assert (q[5],q[4],q[3]) == (x,y,z)
        assert 2*q[0]-q[1] == (lineas == '100 211')
    for v in range(1,65):
        marcas = {(x,y) for x in range(1,8) for y in range(1,v+7)
                  if x < 2 or y < 2 or x+max(0,y-v-1) >= 6}
        q = edades(8,v+7,marcas)
        assert max(q) == 4 and (q[4],q[3]) == (v,v+1)
    print('Cinco piezas tabuladas. Piezas de ocho columnas con v de 1 a 64.')


def triangulo(a, grandes):
    m = len(a)
    aristas = list(combinations(range(m),2))
    largas = [frozenset(g) for g in grandes]
    lineas = largas + [frozenset(e) for e in aristas if not any(set(e) <= g for g in largas)]
    n = sum(a)
    r = n-3
    # Contar directamente los complementos generadores según su soporte.
    f = [0]*(r+1)
    for k in range(3,m+1):
        for S in combinations(range(m),k):
            if any(set(S) <= l for l in lineas):
                continue
            cuenta = {0:1}
            for p in S:
                otra = Counter()
                for t,u in cuenta.items():
                    for s in range(1,a[p]+1):
                        otra[t+s] += u*comb(a[p],s)
                cuenta = otra
            for t,u in cuenta.items():
                f[n-t] += u
    h = [sum((-1)**(j-i)*comb(r-i,j-i)*f[i] for i in range(j+1)) for j in range(r+1)]
    if r < 5 or h[-6]>h[-5] or h[-5]<=h[-4]:
        return None
    q = [h[-1]]+[h[-1-j]-h[-j] for j in range(1,5)]
    w = [sum(a[p] for p in l) for l in lineas]
    c = [v-6 for v in w if v>=7]
    W = n-6
    B = max(c,default=0)
    K = W-B
    g = c.count(1)
    l = len(c)-g
    delta = W-sum(c)
    f = [sum(p in L for L in lineas)-1 for p in range(m)]
    F = [sum(f[i] for i,v in enumerate(a) if v == j) for j in range(6)]
    assert all(K <= n-w[t] <= 6*(f[x]+f[y])
               for t,L in enumerate(lineas) for x,y in combinations(L,2))
    assert min(q) > 0
    assert delta == h[-5]-h[-6]
    assert q[4] == w.count(6)+g+l-1-delta
    assert q[3] == 2*q[4]+delta+w.count(5)-F[5]
    assert h[-5] == comb(W+1,2)-sum(comb(x+1,2) for x in c)
    assert F[1] == 2*q[0]-q[1]
    pesados = {p for p in range(m) if a[p]==5}
    if pesados:
        x = min(pesados)
        P = f[x]
        A = sum(max(U-6,0) for U,L in zip(w,lineas) if x not in L)
        assert P == delta+A and delta-g <= l-1+a.count(1)
        if len(pesados) <= 2:
            R = sum(U>=5 and L.isdisjoint(pesados) for U,L in zip(w,lineas))
            assert R == q[3]-q[4]
            if len(pesados)==1:
                assert q[4] == A+sum(U>=6 and x not in L for U,L in zip(w,lineas))
            else:
                y = max(pesados)
                M = n-w[next(i for i,L in enumerate(lineas) if pesados <= L)]
                assert M <= P+f[y] <= M+a.count(1)
    # Comprobar la pérdida en cada diagonal, incluidos los cortes grandes.
    alturas = list(range(W,0,-1))
    p = 0
    for d in sorted(c):
        alturas[p:p+d] = [W-p-d]*d
        p += d
    diag = Counter(x+y for x,v in enumerate(alturas) for y in range(v))
    assert all(diag[d]==h[d]-(h[d-1] if d else 0) for d in range(W))
    return len(pesados)


def geometrias():
    lineas = [(),((0,1,2),),((0,1,2,3),),((0,1,2),(0,3,4))]
    cuenta = Counter()
    for familia in lineas:
        for pesos in product(range(1,6),repeat=5):
            valor = triangulo(pesos, familia)
            if valor is not None:
                cuenta[valor] += 1
    print('Geometrías de cinco puntos que pasan el filtro de cuatro caídas.')
    for t,v in sorted(cuenta.items()):
        print(f'Puntos de peso cinco = {t}. Cantidad = {v}.')


def extensiones():
    cantidad = 0
    for grandes in [(),(3,),(2,5),(4,4,7)]:
        for d,g in product(range(14),range(14)):
            W = sum(grandes)+d+g
            for G in range(g+1):
                D = d+G
                for p4 in range(D//4+1):
                    for p3 in range((D-4*p4)//3+1):
                        n = D-4*p4-3*p3
                        p2 = n//2
                        grupos = [2]*p2+[3]*p3+[4]*p4+[1]*(n%2)
                        cortes = list(grandes)+[1]*(g-G)
                        originales = [W-i for i in range(W)]
                        nuevas = originales.copy()
                        u = 0
                        for a in grupos:
                            nuevas[u:u+a] = [W-u]*a
                            u += a
                        for i in range(G):
                            originales[i] -= 1
                        for c in cortes:
                            nuevas[u:u+c] = originales[u:u+c] = [W-u-c]*c
                            u+=c
                        assert u==W
                        extra = Counter(x+y-W+1 for x,(p,q) in enumerate(zip(originales,nuevas))
                                        for y in range(p,q))
                        assert [extra[j] for j in range(4)] == [G,p2+2*p3+3*p4,p3+2*p4,p4]
                        assert sum(extra.values()) == G+p2+3*p3+6*p4
                        cantidad+=1
    print(f'{cantidad} extensiones, comparando las diagonales una a una.')


def regimen_I():
    ajustes = 0
    total = 0
    for g,delta,l in product(range(48),range(48),range(1,15)):
        if delta-g > l-1+6:
            continue
        # Mínimo q4 permitido por m6>=0 y por la caída estricta.
        q4 = max(1,g+l-1-delta)
        G = max(0,(g-delta+1)//2)
        D = delta+2*G-g
        assert D >= 0
        j = g-G
        usados = min(D,l-1)
        if D-usados == 1:
            if usados:
                usados -= 1
            else:
                assert D == l == 1
                if not j:
                    continue
                G += 1
                D += 2
                ajustes += 1
        extra = D-usados
        assert extra in (0,2,3,4,5,6,7)
        Y = q4+extra-(extra+3)//4
        assert 2*Y >= 3*G
        total += 1
    print(f'Régimen I. Casos = {total}. Ajustes con D=l=1 = {ajustes}.')


if __name__ == '__main__':
    assert __debug__
    piezas()
    geometrias()
    extensiones()
    regimen_I()
