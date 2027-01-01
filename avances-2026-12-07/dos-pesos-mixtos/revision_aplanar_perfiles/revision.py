"""Control independiente de APLEX. Python 3.12."""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations, combinations_with_replacement, product
from random import Random
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from revision_duplicaciones_anidadas.revision import factores
from revision_cota_uniforme_de_duplicaciones.revision import intercalar





def perfil(u):
    return list(accumulate(u,initial=0))


def mayorada(b,x):
    u = perfil(sorted(b))
    v = perfil(sorted(x))
    return u[-1]==v[-1] and all(a>=c for a,c in zip(u,v))


def redondear(b,x):
    """Fusión con mínimos de intervalos de índices, controlados en cada paso."""
    assert mayorada(b,x)
    fijos = sorted(x)
    activos = [(z,i,i) for i,z in enumerate(fijos)]
    D = fijos[-1]-fijos[0]
    orden = []
    error = 0
    for z in b:
        j = bisect_left(activos,(z,-1,-1))
        v,i,r = activos.pop(j)
        if z!=v:
            assert j
            u,k,l = activos.pop(j-1)
            assert u<z<v and l<i
            # Los intervalos de representantes no tienen por qué cubrir las salidas.
            activos.insert(j-1,(u+v-z,k,r))
        orden.append(fijos[i])
        error += fijos[i]-z
        assert all(fijos[l]<=t<=fijos[r] for t,l,r in activos)
        assert all(a[2]<c[1] for a,c in zip(activos,activos[1:]))
        assert 0<=error==sum(t-fijos[l] for t,l,r in activos)<=D
    assert sorted(orden)==fijos and not error
    return orden


def control_uno():
    total = 0
    for n in range(1,7):
        grupos = {}
        for x in combinations_with_replacement(range(4),n):
            grupos.setdefault(sum(x),[]).append(x)
        for b in product(range(4),repeat=n):
            for x in grupos[sum(b)]:
                if mayorada(b,x):
                    redondear(b,x)
                    total += 1
    print('Fusiones completas',total)


def superior(base,mezcla,rng,stats,cota=None):
    """La lista de referencia suma permutaciones de base, evitando fracciones."""
    n = len(base)
    k = len(mezcla)
    asc = sorted(base)
    x = [k*t for t in asc]
    D = k*cota if cota is not None else max(x)-min(x)
    b = list(map(sum,zip(*mezcla)))
    U = perfil(x[::-1])
    B = perfil(b)
    arcos = []
    for fila in mezcla:
        assert sorted(fila)==asc
        for umbral,previo in zip(asc[1:],asc):
            if umbral==previo:
                continue
            unos = [t>=umbral for t in fila]
            s = sum(unos)
            faltan = [i for i in range(s) if not unos[i]]
            sobran = [j for j in range(s,n) if unos[j]]
            rng.shuffle(sobran)
            assert len(faltan)==len(sobran)
            arcos.extend((i,j,umbral-previo) for i,j in zip(faltan,sobran))
    cubierta = [0]*(n+1)
    for i,j,r in arcos:
        for t in range(i+1,j+1):
            cubierta[t] += r
    assert cubierta==[y-z for y,z in zip(U,B)]
    pedido = [min(z,3*D) for z in cubierta]
    rng.shuffle(arcos)
    c = b[:]
    for i,j,r in arcos:
        quitar = min(r,min(cubierta[t]-pedido[t] for t in range(i+1,j+1)))
        for t in range(i+1,j+1):
            cubierta[t] -= quitar
        c[i] += r-quitar
        c[j] -= r-quitar
    assert all(d<=y<=6*D for d,y in zip(pedido,cubierta))
    assert mayorada(c,x)
    assert perfil(c)==[u+v for u,v in zip(B,cubierta)]
    f = redondear(c,x)
    assert all(min(u,z+3*D)<=y<=z+7*D for y,u,z in zip(perfil(f),U,B))
    stats['perfiles'] += 1
    stats['demanda truncada'] += int(any(u>z+3*D for u,z in zip(U,B)))
    stats['exceso sobre demanda'] += int(any(c>d for c,d in zip(cubierta,pedido)))
    return f


def control_dos():
    rng = Random(917)
    stats = Counter()
    for n in [8,16,32,64,128]:
        for k in [1,2,5]:
            for _ in range(10):
                base = [rng.randrange(8) for _ in range(n)]
                mezcla = [rng.sample(base,n) for _ in range(k)]
                superior(base,mezcla,rng,stats)
    print('Cobertura',sorted(stats.items()))

def medio(x,b,U,V,D,stats):
    n = len(x)
    q = n//2
    B = perfil(b)
    T = sorted(x,reverse=True)
    R = T[q:]+T[:q]
    W = [u-v for u,v in zip(U,V)]
    assert all(v<=z<=u for u,v,z in zip(U,V,perfil(R)))
    if D==0 or W[q]<D:
        stats['sin empalme'] += 1
        return R
    stats['con empalme'] += 1
    l = next(i for i in range(n+1) if W[i]>=D)-1
    t = next(i for i in reversed(range(n+1)) if W[i]>=D)+1
    extremos = R[:l]+R[t:]
    S = sum(x)
    for signo in (-1,1):
        assert sum(max(0,signo*(n*v-S)) for v in extremos)<=n*D
    orden = redondear(b,x)
    # Distinguir copias dando prioridad a quitar las de dentro del intervalo.
    restantes = Counter(extremos)
    elegidos = set()
    for j in list(range(l,t))+list(range(l))+list(range(t,n)):
        if restantes[orden[j]]:
            elegidos.add(j)
            restantes[orden[j]] -= 1
    libres = [orden[j] for j in range(n) if j not in elegidos and not l<=j<t]
    stats['huecos'] += len(libres)
    dz = sum(R[:l])-sum(orden[:l])
    z = R[:l]
    for j in range(l,t):
        v = orden[j]
        if j in elegidos:
            i = next((i for i,w in enumerate(libres) if (n*w<=S)==(dz>=0)),-1)
            if i<0:
                stats['sin signo preferido'] += 1
            u = libres.pop(i)
            dz += u-v
            assert -3*D<=dz<=2*D
            v = u
        z.append(v)
    z.extend(R[t:])
    Z = perfil(z)
    assert not libres and sorted(z)==sorted(x)
    assert all(-3*D<=u-v<=2*D for u,v in zip(Z,perfil(orden)))
    while True:
        for j in range(1,n):
            a,c = z[j-1],z[j]
            if (Z[j]>U[j] and a>c) or (Z[j]<V[j] and a<c):
                assert W[j]>=D
                antes = max(Z[j]-U[j],V[j]-Z[j])
                stats['subidas' if c>a else 'bajadas'] += 1
                z[j-1],z[j] = c,a
                Z[j] += c-a
                assert max(Z[j]-U[j],V[j]-Z[j])<antes
                break
        else:
            break
    assert all(v<=g<=u and abs(g-a)<=3*D for v,g,u,a in zip(V,Z,U,B))
    return z


def terna(mezclas,rng,stats,d):
    k = len(mezclas[0])
    b = list(map(sum,zip(*mezclas[0])))
    assert all(list(map(sum,zip(*M)))==b for M in mezclas)
    X = [[k*t for t in M[0]] for M in mezclas]
    n = len(b)
    q = n//2
    i = min(range(3),key=lambda i:sum(sorted(X[i])[-q:]))
    f,h = [j for j in range(3) if j!=i]
    D = k*d
    U = perfil(sorted(X[f],reverse=True))
    V = perfil(sorted(X[h]))
    G = medio(X[i],b,U,V,D,stats)
    F = superior(mezclas[f][0],mezclas[f],rng,stats,d)
    invertidas = [[-t for t in v] for v in mezclas[h]]
    H = [-v for v in superior(invertidas[0],invertidas,rng,stats,d)]
    assert all(u>=v>=w and abs(v-z)<=3*D for u,v,w,z in
               zip(perfil(F),perfil(G),perfil(H),perfil(b)))
    assert F[0]==max(F) and H[-1]==max(H)
    return [(j,[u//k for u in L]) for j,L in [(f,F),(i,G),(h,H)]]


def control_tres():
    rng = Random(709)
    stats = Counter()
    for m in [2,4,6,10,20,32,50,64]:
        for modo in range(60):
            centros = [rng.randrange(30) for _ in range(m//2)]
            base = [v for v in centros for _ in range(2)]
            if modo%4==0:
                base.sort()
            elif modo%4==1:
                base.sort(reverse=True)
            perm = list(range(m))
            if modo%4>=2:
                rng.shuffle(perm)
            grupos = []
            for u in range(3):
                desv = [rng.randrange(modo%9+1) for _ in centros]
                delta = [v for a in desv for v in (a,-a)]
                grupos.append([[base[j]+s*delta[j] for j in perm] for s in [1,-1]])
            d = max(max(g[0])-min(g[0]) for g in grupos)
            terna(grupos,rng,stats,d)
    print('Ternas',sorted(stats.items()))

def comprobar(w,longas,sitios):
    """Numerador por barrido de extremos frente al de incidencia de las rectas."""
    P = sorted(sitios,reverse=True)
    n = sum(w)
    k = comb(len(w)-1,2)-sum(comb(len(e)-1,2) for e in longas)
    assert len(set(P))==len(P)==k
    assert all(min(t)>0 and sum(t)==n for t in P)
    rectas = set(combinations(range(len(w)),2))
    for e in longas:
        for par in combinations(sorted(e),2):
            rectas.remove(par)
    previsto = Counter({0:1,n:-k})
    for x in w:
        previsto[n-x] -= 1
    for e in longas+list(rectas):
        previsto[n-sum(w[x] for x in e)] -= 1
        for i in e:
            previsto[n-w[i]] += 1
    obtenido = Counter()
    inicio = 0
    for fin in sorted({z for _,_,z in P}):
        altura = 0
        for x,y,z in P:
            if z<fin or y<=altura:
                continue
            for a,signo in [(inicio,1),(fin,-1)]:
                obtenido[a+altura] += signo
                obtenido[a+altura+x] -= signo
                obtenido[a+y] -= signo
                obtenido[a+y+x] += signo
            altura = y
        inicio = fin
    assert previsto==obtenido


def apilar(w,longas,filas):
    """Cada fila es el centro, los huecos y el diccionario de edades por posición."""
    previos = set()
    esquinas = set()
    puntos = []
    n = sum(w)
    M = 0
    for v,huecos,edades in filas:
        grupos = []
        usados = set()
        for e in longas:
            if v in e:
                t = previos.intersection(e)
                if t:
                    assert usados.isdisjoint(t)
                    usados.update(t)
                    grupos.append(sum(w[x] for x in t))
        grupos.extend(w[x] for x in previos-usados)
        assert sorted(grupos+list(edades.values()))==sorted(huecos)
        assert sum(huecos)==M+sum(edades.values())
        esquina_nueva = set()
        x,y = 0,M
        for j,h in enumerate(huecos):
            delta = edades.get(j,0)
            assert h>max(edades.get(j-1,0),delta)
            a,b = x+h-delta,M-x-h
            assert a>x and b<y
            x,y = a,b
            if y:
                esquina_nueva.add((x,y))
                if delta:
                    assert (x,y) in esquinas
                else:
                    puntos.append((x,y,n-M))
        assert (x,y)==(M,0)
        for a,b in esquinas:
            assert any(x>=a and y>=b for x,y in esquina_nueva)
        esquinas = esquina_nueva
        assert v not in previos
        previos.add(v)
        M += w[v]
    assert M==n
    comprobar(w,longas,puntos)
    return len(puntos)


def recortar(v,D):
    m = len(v)
    s = sum(v)
    v = v[:]
    while True:
        p = 0
        for j in range(1,m):
            x,y = v[j-1],v[j]
            p += m*x-s
            if (p>m*D and m*x>s>=m*y) or (p<-m*D and m*x<s<=m*y):
                v[j-1],v[j] = y,x
                break
        else:
            break
    assert max(abs(m*z-j*s) for j,z in enumerate(perfil(v)))<=m*D
    return v


def unica(X,d):
    q = len(X[0])//2
    i = min(range(3),key=lambda i:sum(sorted(X[i])[-q:]))
    f,h = [j for j in range(3) if j!=i]
    U = sorted(X[f],reverse=True)
    V = sorted(X[h])
    R = sorted(X[i],reverse=True)
    F = recortar(U,2*d)
    G = recortar(R[q:]+R[:q],d)
    H = recortar(V,2*d)
    assert all(x>=y>=z for x,y,z in zip(perfil(F),perfil(G),perfil(H)))
    assert F[0]==max(F) and H[-1]==max(H)
    return [(f,F),(i,G),(h,H)]


def linea(rng,tamanos,k,escala,stats):
    """Una recta con una preparatoria y dos o más ternas completas."""
    n = len(tamanos)
    D = 2*rng.randint(1,4)
    delta = D//2
    M = escala*delta
    T = list(range(k))
    w = [M+rng.randint(0,delta) for _ in T]
    L = [tuple(T)]
    A = []
    V = {}
    for i,tam in enumerate(tamanos):
        u = len(w)
        B = list(range(u,u+tam))
        A.append(B)
        F = factores(B,'circular',rng)
        for c in range(u):
            V[i,c] = F[c]
            L.extend((c,p,q) for p,q in F[c])
        w.extend([M,M+delta])
        w.extend(M+rng.randint(0,delta) for _ in B[2:])

    def masa(t):
        return sum(w[x] for x in t)

    # Elegir de adentro afuera las primeras filas bajas de cada parte.
    bajas = {}
    orden = []
    c = 0
    for i,B in enumerate(A):
        s = len(B)//4
        E = intercalar(V,c,w,i,0,D,delta,'mitad')
        bajas[i] = E[::-1]
        extremos = [z for e in E[:s]+E[-s:] for z in rng.sample(e,2)]
        x = max(B,key=w.__getitem__)
        extremos.remove(x)
        o = [None]*(4*s-1)
        o[::2] = extremos[:2*s]
        o[1::2] = extremos[2*s:][::-1]
        orden.append(o+[x])
        c = o[0]
    filas = []
    for i in reversed(range(n)):
        izq,der = [],[]
        for j,c in enumerate(orden[i]):
            E = intercalar(V,c,w,i+1,0,D,0)
            if not j%2:
                E = bajas.get(i+1,[]) if j==0 else E[::-1]
            filas.append((c,izq+list(map(masa,E))+der,{}))
            if j%2:
                izq.append(w[c])
            else:
                der.insert(0,w[c])
    filas.append((0,list(map(masa,bajas[0])),{}))

    def mezclar(c):
        # Promediar las rotaciones simultáneas de las listas de cada capa.
        R = [[] for _ in range(tamanos[-1]//2)]
        for i in reversed(range(n)):
            pares = list(map(masa,V[i,c]))
            m = len(pares)
            for j,u in enumerate(R):
                t = [pares[(r+j)%m] for r in range(m)]
                R[j] = t[:m//2]+u+t[m//2:]
        return R

    listas = {c:mezclar(c) for c in range(1,k)}
    centros = sorted(listas,key=lambda c:max(listas[c][0]))
    a = w[0]
    anterior = None
    for i in range(0,len(centros),3):
        grupo = centros[i:i+3]
        Y = [listas[c] for c in grupo]
        if n==1:
            R = unica([t[0] for t in Y],D)
        else:
            R = terna(Y,rng,stats,D)
        (f,F),(g,G),(h,H) = R
        u,v,z = [grupo[i] for i in [f,g,h]]
        b,s = w[u],w[u]+w[v]
        if anterior:
            assert min(x-y for x,y in zip(perfil(F)[1:],perfil(anterior)))>=anterior[-1]
        filas.append((u,F+[a],{}))
        assert G[-1]>b
        filas.append((v,[b]+G+[a+b],{len(G):b}))
        if H[-1]>s:
            stats['dos continuaciones'] += 1
            filas.append((z,[s]+H+[a+s],{len(H):s}))
        else:
            stats['una continuación'] += 1
            filas.append((z,H+[a+s],{}))
        a += s+w[z]
        anterior = H
    stats['sistemas'] += 1
    stats['sitios'] += apilar(w,L,filas)


def control_cuatro():
    rng = Random(9776)
    for n in [1,2,3]:
        stats = Counter()
        for i in range(6):
            t = [16,32,64][i%3] if n==1 else [8,12][i%2]
            k = 7 if t==8 else 10
            linea(rng,[t*2**j for j in range(n)],k,10 if n==1 else 30,stats)
        print('Capas',n,sorted(stats.items()))


if __name__=='__main__':
    control_uno()
    control_dos()
    control_tres()
    control_cuatro()
