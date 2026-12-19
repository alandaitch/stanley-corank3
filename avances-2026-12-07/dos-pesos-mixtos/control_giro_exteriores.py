"""Control de GIRO_EXTERIORES. Ningún humano revisó este código."""
from collections import Counter
from itertools import product
from signal import alarm

from control import completar, exigir, pieza, pg
from control_arco import cadenas
from control_giro_dos_rectas import grid
from control_pila_arcoiris import alturas, probar


def largos(V,L):
    return sorted([len(V & F) for F in L if len(V & F)>=2],reverse=True)


def estrecho(V,L,b,c):
    ls = largos(V,L)
    if not ls or ls[0]==len(V):
        return set()
    n = len(V)
    k,C = cadenas(n,ls)
    fila = [(i,1+len(t)) for i,t in enumerate(C)]+[(None,1)]*(n-1-sum(1+len(t) for t in C))
    uno = set()
    for s in range(1,k+1):
        partes = [t for i,t in fila]
        exigir(sum(partes)==n-s and partes[0]*b>=c,'persistencia',s,partes)
        ancho = alturas(partes)
        uno.update((x,y,s-1) for x,t in enumerate(ancho) for y in range(t))
        if s==k:
            break
        activos = [j for j,(i,_) in enumerate(fila) if i is not None and s in C[i]]
        if not activos:
            fila.remove((None,1))
            continue
        nueva = []
        for j,(i,t) in enumerate(fila):
            if j not in activos:
                nueva.append((i,t))
            else:
                nueva.append((i if t>2 else None,t-1))
                if j!=activos[-1]:
                    nueva.append((None,1))
        fila = nueva
    G = {(x*b+i,y*b+j,z*b+l) for x,y,z in uno for i,j,l in product(range(b),repeat=3)}
    exigir(all(y+z+2<=n*b-c for x,y,z in G),'cara estrecha')
    return G


def giro(m,n,a,b,L,tot):
    c = a+b
    U,V = set(range(m)), set(range(m,m+n))
    gu = estrecho(U,L,a,c)
    gv = estrecho(V,L,b,c)
    P = [b]*max(n-m,0)+[c]*min(m,n)+[a]*max(m-n,0)
    if b>m*a:
        exigir(not gu,'pieza en masa extrema')
        base = {(y,x,z) for x,y,z in grid(a,b,m,n)}
        base.update((x,y,z+m*a) for x,y,z in gv)
        tot['masa extrema'] += 1
        return base,sorted(P,reverse=True)
    from itertools import accumulate
    reflejo = not any((m-1)*a<=t<=m*a for t in [0]+list(accumulate(P)))
    if reflejo:
        a,b,m,n,gu,gv = b,a,n,m,gv,gu
        P.reverse()
    tot['giro reflejado' if reflejo else 'giro directo'] += 1
    tot['dos exteriores'] += int(bool(gu) and bool(gv))
    todos = grid(a,b,m,n)
    todos.update((x,y+n*b,z) for x,y,z in gu)
    todos.update((x,y,z+m*a) for x,y,z in gv)
    l = (m-1)*a
    G = {(x,y,z) if z<l else (x,z-l,l+y) for x,y,z in todos}
    return G,P


def libre(m,n,a,b,L,tot):
    ls = largos(set(range(m,m+n)),L)
    k = n-ls[0]
    R = [sum(max(0,t-1-i) for t in ls[1:]) for i in range(1,ls[0]-1)]
    exigir(not R or R[0]<k,'cadena virtual',R,k)
    c = a+b
    P = [c]*min(m,n)+[a]*max(m-n,0)+[b]*max(n-m,0)
    G = {(x+n*b,y,z) for x,y,z in pieza(set(range(m)),L,a)}
    previo = alturas(P)
    for s in range(1,n+1):
        if s==1:
            fila = [a,b]*min(m,n-1)+[a]*max(m-n+1,0)+[b]*max(n-m-1,0)
        elif s<=k:
            t = 1+sum(j>=s-1 for j in R)
            fila = [t*b]+[b]*(n-s-t)+[a]*m
        else:
            fila = ([(n-s)*b] if s<n else [])+[a]*m
        actual = alturas(fila)
        exigir(sum(fila)==(n-s)*b+m*a and all(x<=y for x,y in zip(actual,previo)),'pila',s)
        G.update((x,y,z) for z,t in enumerate(actual) for y in range(t)
                 for x in range((s-1)*b,s*b))
        previo = actual
    tot['piso libre'] += 1
    return G,P


def bloques(X,t):
    if t=='recta':
        return [X] if len(X)>1 else []
    if t=='haz':
        return [X[:-1]]
    if t=='dos':
        return [X[:5],X[4:8]]
    if t=='sueltas':
        return [X[:5],X[4:8],X[8:11]]
    if t=='uniforme':
        return []
    puntos,rectas,_ = pg(t)
    exigir(len(puntos)==len(X),'plano')
    mapa = dict(zip(puntos,X))
    return [[mapa[p] for p in f] for f in rectas]


def ejemplo(m,n,d,a,b,A,f,g,R,tot):
    U,V,Q = list(range(m)),list(range(m,m+n)),list(range(m+n,m+n+d))
    X,Y = (U,V) if m<=n else (V,U)
    ternas = [(x,Y[(i+j)%len(Y)],q) for j,q in enumerate(Q) for i,x in enumerate(X)]
    L = completar(U+V+Q,bloques(U,f)+bloques(V,g)+[Q[:3]]+ternas[:R])
    metodo = libre if g in ('haz','dos','sueltas','uniforme') else giro
    gt,P = metodo(m,n,a,b,L,tot)
    perfiles = []
    exigir(all(y<alturas(P)[z] for x,y,z in gt),'cara final')
    for j in range(d):
        r = min(min(m,n),max(R-(d-1-j)*min(m,n),0))
        perfil = []
        for v in P:
            if v==a+b and not r:
                perfil.extend([a,b])
            else:
                perfil.append(v)
                r -= int(v==a+b)
        perfiles.append(perfil)
    probar('ejemplos',dict(enumerate([a]*m+[b]*n)),A,L,perfiles,gt,tot)
    tot['red completa'] += m==n==d and R==m*n


if __name__=='__main__':
    alarm(90)
    tot = Counter()
    for m,n,d,a,b,A,f,g in [
        (13,7,5,2,3,1,3,2),(13,13,5,1,2,1,3,3),(7,7,7,2,2,3,2,2),
        (5,7,6,4,5,3,'recta',2),(5,7,6,2,3,4,'recta',2),
        (13,4,5,2,3,1,3,'recta'),(2,7,5,1,4,3,'recta',2),
        (5,5,5,4,5,3,'uniforme','haz'),(7,8,5,2,3,4,2,'dos'),
        (11,11,4,2,3,1,'uniforme','sueltas'),(5,8,5,4,5,3,'recta','dos'),
        (8,5,6,4,5,3,'uniforme','uniforme')]:
        top = d*min(m,n)
        for R in [0,1,top-1,top]:
            ejemplo(m,n,d,a,b,A,f,g,R,tot)
    print(dict(tot))
