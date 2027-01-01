"""Prueba de inserción tropical por perfiles. Python 3.10 o posterior."""
from collections import Counter
from itertools import combinations, product, accumulate


def buscar(G, d):
    """G enumera máximos, d lista masas de rayos. Devuelve camino y cortes."""
    D = sum(d)
    assert G and len(d) >= 2 and min(d)>0
    g = [[0]*(D+1) for _ in range(D+1)]
    for x,y,z in G:
        assert min(x,y,z)>=0 and x+y+z==D-3
        g[x][y] = max(g[x][y], z+1)
    for x in reversed(range(D)):
        for y in reversed(range(D-x)):
            g[x][y] = max(g[x][y],g[x+1][y],g[x][y+1])
    k = max(d)
    saldo = tuple(sum(t>a for t in d)-(a==0) for a in range(k))
    # Dirección de salida 0 para x, 1 para y y 2 en el extremo auxiliar.
    capa = {(x,0,2,saldo): None for x in range(D)}
    niveles = [capa]
    for l in range(D-1,0,-1):
        T = D-1-l
        nueva = {}
        for estado in capa:
            x,a,s,c = estado
            y = l-x
            for i in range(2):
                if (x,y)[i]==0:
                    continue
                X,Y = x-(i==0),y-(i==1)
                # Intervalo en el punto de llegada al retroceder.
                if (X,Y)[1-i]>0:
                    u,v = X-(i==1),Y-(i==0)
                    if g[X][Y]>max(T-a,g[u+(i==0)][v+(i==1)],g[u][v]-1):
                        continue
                obliga = False
                if s!=2 and a==0:
                    if x*y>0 and g[x-1][y-1]<T:
                        continue
                    if (x,y)[1-s]>0 and g[x-(s==1)][y-(s==0)]<T:
                        if i!=s:
                            obliga=True
                        elif g[x-1][y-1]<T+1:
                            continue
                opciones = [0] if obliga else [0,min(T+1-g[X][Y],1+a)]
                for b in opciones:
                    if b>=k or c[b]==0:
                        continue
                    resto = c[:b]+(c[b]-1,)+c[b+1:]
                    nueva.setdefault((X,b,i,resto),estado)
        if not nueva:
            return None
        niveles.append(nueva)
        capa = nueva
    estado = next(iter(capa))
    assert sum(estado[-1])==0
    P,Z = [],[]
    for l,capa in enumerate(reversed(niveles)):
        x,a,s,c = estado
        P.append((x,l-x))
        if not a and s!=2:
            Z.append(l)
        estado = capa[estado]
    return tuple(P),tuple(Z)


def particiones(n,t=1):
    if not n:
        yield ()
    for k in range(t,n+1):
        for p in particiones(n-k,k):
            yield (k,)+p


def divisores(sitios):
    return set().union(*(set(product(*(range(k+1) for k in p))) for p in sitios))


def mover(v,P):
    x,y,z=v
    return (x+1,y,z) if x>=P[x+y+1][0] else (x,y+1,z)


def directo(G,P,Z):
    D=len(P)
    V=divisores(G)
    A={(x,y,z) for x,y,z in V if P[x+y]==(x,y)}
    for l in Z:
        for i in range(l+1):
            A.update(P[i]+(z,) for z in range(D-1-l))
    h=[sum(p[:2]==u for p in A) for u in P]
    a=sorted(D-1-l-w for l,w in enumerate(h))
    for j in (1,2):
        V={mover(v,P) for v in V}|A
        maximos=[v for v in V if sum(v)==D-3+j]
        if V!=divisores(maximos):
            return None
        if j==1:
            P=P+((P[-1][0]+1,P[-1][1]),)
    return tuple(a)


def barrido(D):
    capa=[(x,y,D-3-x-y) for x in range(D-2) for y in range(D-2-x)]
    casos=exitos=0
    dlist=[(p,tuple(sorted(j for u in p for j in range(u)))) for p in particiones(D) if len(p)>1]
    for k in range(1,len(capa)+1):
        for G in combinations(capa,k):
            vistos=set()
            for bits in product((0,1),repeat=D-1):
                P=tuple((x,l-x) for l,x in enumerate(accumulate((0,)+bits)))
                for r in range(1,D):
                    for Z in combinations(range(D-1),r):
                        perfil=directo(G,P,Z)
                        if perfil is not None:
                            vistos.add(perfil)
            for p,perfil in dlist:
                casos+=1
                solucion=buscar(G,p)
                assert bool(solucion)==(perfil in vistos)
                if solucion:
                    assert directo(G,*solucion)==perfil
                    exitos+=1
    print('Masa',D,'consultas',casos,'éxitos',exitos)


def ejemplos():
    for D,faltan,rayos in [(6,[(1,1,1),(2,1,0)],(3,3)),
                            (7,[(2,2,0),(0,0,4),(1,1,2)],(3,1,3)),
                            (9,[(6,0,0),(0,6,0),(0,0,6)],(3,3,3))]:
        G=[(x,y,D-3-x-y) for x in range(D-2) for y in range(D-2-x)
           if (x,y,D-3-x-y) not in faltan]
        res=buscar(G,rayos)
        print('Ejemplo',D,res)
        if res:
            assert directo(G,*res)==tuple(sorted(j for u in rayos for j in range(u)))
        assert bool(res)==(D!=9)


if __name__=='__main__':
    assert __debug__
    for D in (3,4,5):
        barrido(D)
    ejemplos()
