"""Comprobación independiente por edades, ocupación mínima y columnas del ideal."""
from collections import Counter
from functools import cache
from itertools import accumulate, combinations, combinations_with_replacement


def edades(anchos,marcas):
    D = {}
    for y in reversed(range(len(anchos))):
        for x in reversed(range(anchos[y])):
            if (x,y) in marcas:
                D[x,y] = 0
            else:
                D[x,y] = 1+min(D.get((x,y+1),10**6),D.get((x+1,y),10**6))
                assert D[x,y]<10**6
    return D


@cache
def perfil(pesos):
    total = sum(pesos)
    D = Counter()
    h = 0
    for a in accumulate(pesos[:-1]):
        for y in range(h,a):
            for x in range(total-a):
                D[total-2-x-y] += 1
        h = a
    return D


@cache
def pieza(l,dos):
    if dos:
        W,H = (l-1,l-1) if l%2 else (l,l-2)
        M = {(W-1,y) for y in range(1,H,2)} | {(x,H-1) for x in range(1,W,2)}
        if l%2:
            M.add((0,0))
    elif l==3:
        W,H,M = 2,1,{(1,0)}
    else:
        W=H=l-2
        M = {(x,y) for x in range(W) for y in range(H) if x+y>=W}
    return W,H,M


def extra(l):
    return max(0,(l-2)**2-(l-1)**2//2)


def control_piezas(maximo):
    casos = 0
    for l in range(3,maximo+1):
        for dos in (True,False):
            W,H,M = pieza(l,dos)
            f = edades([W]*H,M)
            assert all(v<=1 for (x,y),v in f.items() if x==W-1 or y==H-1)
            g = perfil((2,)*(l//2)+(1,)*(l%2)).copy()
            if dos:
                g += g
            else:
                g[0] += extra(l)
            assert Counter(f.values())==g
            casos += 1
    print("Piezas hasta masa, casos",maximo,casos)


def merma(maxlado):
    consultas = igualdad = 0
    for H in range(1,maxlado+1):
        for subida in combinations_with_replacement(range(1,maxlado+1),H):
            anchos = subida[::-1]
            for U in range(1,4):
                for V in range(1,4):
                    @cache
                    def minimo(y,w,h):
                        # Ancho y altura de la próxima pieza, y de la franja.
                        if y+h>H:
                            return 0
                        capacidad = anchos[y+h-1]
                        if capacidad<w:
                            return 0
                        def costo(a,b):
                            # El siguiente estante empieza con a por b.
                            # Entre ambas se admite completar con piezas de ancho uno.
                            hueco = max(0,capacidad-a+1-w)
                            return w*h+hueco*b+minimo(y+h,a,b)
                        return min(costo(a,b) for a in range(1,U+1) for b in range(1,h+1))
                    gasto = min(minimo(0,w,h) for w in range(1,U+1) for h in range(1,V+1))
                    garantia = sum(anchos)-(V-1)*anchos[0]-(U-1)*H
                    assert gasto>=garantia
                    igualdad += gasto==garantia
                    consultas += 1
                    minimo.cache_clear()
    print("Tableros hasta lado, consultas, igualdades",maxlado,consultas,igualdad)


def plano(m,k,modo):
    # Familias del §5, columnas de izquierda a derecha en la cuadrícula.
    D = m*k
    t = k-1
    dobles = [(0 if modo==0 else i*i+i+1)%t for i in range(m)]
    pesos = {(i,j):1+int(dobles[i]==j) for i in range(m) for j in range(t)}
    g = [sum(pesos[i,j] for i in range(m)) for j in range(t)]
    ext = [tuple(pesos[i,j] for j in range(t)) for i in range(m)]
    ext += [(pesos[i,j],pesos[a,b]) for (i,j),(a,b) in combinations(pesos,2)
            if i!=a and j!=b]
    esperado = Counter()
    for L in ext:
        esperado.update(perfil(L))
    cantidades = Counter(map(sum,ext))
    Q = sum(linea.count(1)//2 for linea in ext)
    parches = []
    for l,n in cantidades.items():
        if l>=3:
            parches.extend([pieza(l,True)]*(n//2))
            if n%2:
                parches.append(pieza(l,False))
    parches.sort(key=lambda e:(e[1],e[0]),reverse=True)
    anchos = [D-a for j,a in enumerate(accumulate(g[:-1])) for _ in range(g[j])]
    W,H = anchos[0],len(anchos)
    assert Q>=(k-1)*(W+H)+sum(extra(l) for l,n in cantidades.items() if n%2)
    assert sum(w*h for w,h,_ in parches)==sum(anchos)-Q+sum(
        extra(l) for l,n in cantidades.items() if n%2)
    M = {(x,y) for y,w in enumerate(anchos) for x in range(w)}
    x = y = tope = 0
    for w,h,A in parches:
        if not tope or x+w>anchos[tope-1]:
            x,y,tope = 0,tope,tope+h
        assert tope<=H and x+w<=anchos[tope-1]
        for a in range(w):
            for b in range(h):
                if (a,b) not in A:
                    M.remove((x+a,y+b))
        x += w
    f = edades(anchos,M)
    assert Counter(f.values())==esperado
    for p in (1,3,2*D):
        N = D+p
        # Cada columna del ideal es un intervalo de alturas desde cero.
        pol = Counter()
        for (x,y),v in f.items():
            altura = N-2-x-y-v
            assert altura>=p
            pol[x+y] += 1
            pol[x+y+altura] -= 1
            if v:
                assert any(f.get(u)==v-1 for u in [(x+1,y),(x,y+1)])
        for _ in range(2):
            pol.subtract({i+1:n for i,n in pol.items()})
        # Numerador de puntos y rectas por incidencia.
        Hmax = sum(len(L)-1 for L in ext)+len(pesos)-(len(pesos)+1)+1
        mat = Counter({0:1,N:-Hmax,N-p:t-1})
        for a in g:
            mat[D-a] -= 1
        for L in ext:
            mat[N-sum(L)] -= 1
            for a in L:
                mat[N-a] += 1
        assert pol==mat
    return len(f),len(M)


if __name__=='__main__':
    assert __debug__
    control_piezas(90)
    merma(6)
    for m,k in [(18,5),(19,6),(20,7),(21,8),(18,11)]:
        for modo in (0,1):
            print("Filas, masa, modo, celdas, marcas",m,k,modo,*plano(m,k,modo))
