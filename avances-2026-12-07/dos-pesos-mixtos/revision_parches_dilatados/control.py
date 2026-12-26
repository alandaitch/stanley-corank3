"""Segunda construcción para Parches dilatados, Python 3 sin dependencias."""
from collections import Counter
from math import comb


def perfil(b, q, u):
    # Construcción desde la escalera de rango dos, con partes b y 1.
    s = 0
    ans = Counter()
    for a in [b]*q+[1]*u:
        for x in range(s):
            for y in range(a):
                ans[x+y] += 1
        s += a
    return ans


def hist(filas):
    res = Counter()
    ancho = len(filas[0])
    arriba = [10**6]*(ancho+1)
    for fila in reversed(filas):
        nueva = [10**6]*(ancho+1)
        for x in reversed(range(len(fila))):
            if fila[x]:
                nueva[x] = 0
            else:
                nueva[x] = 1+min(arriba[x],nueva[x+1])
            res[nueva[x]] += 1
        arriba = nueva
    assert max(res) < 10**6
    return res


def duro(b,q,u,v=None):
    filas = []
    W = b*q
    for z in [u,v]:
        if z:
            filas.extend([bytearray(W) for _ in range(z)])
            filas[-1][-1] = 1
    for y in range((q-1)*b):
        h = bytearray(W)
        for x in range(b-1,W,b):
            i, j = x//b, y//b
            if v is None:
                if i+j>=q-1 or (i+j==q-2 and y%b==b-1):
                    h[x]=1
            elif y%b==b-1 and (i==q-1 or j==q-2):
                h[x]=1
        filas.append(h)
    return filas


def blandopar(l):
    a,b = (l-1)//2,l//2
    p = []
    for y in range(2*a):
        v = bytearray(2*b)
        if y%2:
            for x in range(1,2*b,2):
                if x==2*b-1 or y==2*a-1:
                    v[x]=1
        p.append(v)
    if l%2:
        p[0][0]=1
    return p


def parches():
    n = 0
    for b in range(3, 10):
        for q in range(1,7):
            for u in range(0 if q>=2 else 1,b+1):
                aa = perfil(b,q,u)-perfil(b,0,u)
                for v in ([None] if q==1 else [None]+list(range(b+1))):
                    t = duro(b,q,u,v)
                    if v is None:
                        bb = Counter({i:b*comb(q,2) for i in range(b)})
                    else:
                        bb = perfil(b,q,v)-perfil(b,0,v)
                    assert hist(t) == aa+bb
                    # Todas las abscisas de marca y bordes.
                    assert all(not m or i%b==b-1 for f in t for i,m in enumerate(f))
                    assert all(t[-1][b-1::b])
                    assert all(any(f[-1] for f in t[y:y+b]) for y in range(len(t)))
                    n += 1
    print('Parches verificados',n)


def arreglar(tab, piezas, base, ancho, escala):
    # Orden por altura, iniciando un estante cuando no cabe la nueva pieza.
    # El tablero se deja inicialmente marcado salvo las barras horizontales.
    x, y, fin = 0,base,base
    disp = 0
    for w,h,forma in sorted(piezas,key=lambda p:-p[1]):
        if x+w > disp:
            y, fin = fin,fin+h
            disp = ancho[fin-1]
            x = 0
        assert x+w<=disp and len(forma)==h and len(forma[0])==escala*w
        for j,f in enumerate(forma):
            tab[y+j][escala*x:escala*(x+w)] = f
        x += w


def ejemplo(b, m, variante):
    D = 3*m*b
    g = [0]*(b+2)
    esp = Counter()
    N = T = duplas = 0
    pesados = []
    for i in range(m):
        r = i%(b+2) if variante else 0
        pesados.append({r,(r+1)%(b+2)})
        for j in range(b+2):
            g[j] += b if j in pesados[-1] else 1
        for h in range(i):
            comun = len(pesados[h]&pesados[-1])
            duplas += 4-comun
            N += 4*b-4+2*comun
    esp[(2,b)] = m
    esp[(2,0)] = duplas
    esp[(1,1)] = N
    esp[(0,2)] = (comb(m,2)*(b+2)*(b+1)-N-duplas)
    T = duplas*b+N+3*b*m
    Q = esp[(0,2)]+b//2*m
    assert N >= 7*D+b*(duplas+m)% (2*b)
    assert Q >= (10*b-3)*D+9*b*b+b*b//2
    ideal = Counter()
    for (q,u), mult in esp.items():
        for edad,c in perfil(b,q,u).items():
            ideal[edad] += c*mult
    # Construcción del sufijo tomando slots en orden decreciente de y y de x.
    tab, anchos, slots = [], [], []
    sobra = D
    for z in g:
        sobra -= z
        for i in range(z):
            y = len(tab)
            tab.append(bytearray([1])*sobra)
            anchos.append(sobra//b)
            for x in range(0,sobra-b+1,b):
                slots.append((y,x,0))
            if i%b==0 and i+b<=z:
                for x in range(b*(sobra//b),sobra):
                    slots.append((y,x,1))
    assert T<=len(slots) and len(slots)==sum(anchos)+sum(v for y,x,v in slots)
    y0 = slots[-T][0]
    for y,x,tipo in slots[-T:]:
        if tipo:
            for i in range(b-1):
                tab[y+i][x] = 0
        else:
            tab[y][x:x+b-1] = bytes(b-1)
    piezas = []
    a = [b]*m+[0]*duplas
    while a:
        u = a.pop()
        v = a.pop() if a else None
        forma = duro(b,2,u,v)
        piezas.append((2, len(forma), forma))
    arreglar(tab, piezas,y0+1,[max(0,j-1) for j in anchos],b)
    bloque = blandopar(b)
    assert m%2==0
    arreglar(tab,[(len(bloque[0]),len(bloque),bloque)]*(m//2),
             0,[len(f) for f in tab[:y0]],1)
    assert sum(map(len,tab)) == sum(ideal.values())
    assert hist(tab)==ideal
    print('Familia',b,m,variante,'y0',y0,'verticales',sum(t for y,x,t in slots[-T:]),
          'celdas',sum(ideal.values()))


if __name__ == '__main__':
    parches()
    for b in (3,4):
        for variante in (0,1):
            ejemplo(b,92,variante)
