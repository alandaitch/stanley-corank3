"""Control independiente de DANX1 y DANX2. Python 3.12."""
from collections import Counter
from itertools import accumulate, combinations
from bisect import bisect_left
from random import Random


def factores(A,modo,rng):
    v = list(A)
    n = len(A)
    if modo=='circular':
        rng.shuffle(v)
        F = [[(v[-1],v[i])]+[(v[(i+j)%(n-1)],v[(i-j)%(n-1)]) for j in range(1,n//2)]
             for i in range(n-1)]
    elif modo=='binario':
        F = [[(v[i],v[i^h]) for i in range(n) if i<i^h] for h in range(1,n)]
    else:
        q = n//2
        F = [[] for _ in range(n-1)]
        for i,j in combinations(range(n),2):
            a,e = divmod(i,2)
            b,f = divmod(j,2)
            h = (a+b)%q if a==b or e==f else q-1+((b-a if e==0 else a-b)%q)
            F[h].append((v[i],v[j]))
    assert len({tuple(sorted(t)) for fila in F for t in fila})==n*(n-1)//2
    for fila in F:
        assert sorted(i for t in fila for i in t)==sorted(A)
    rng.shuffle(F)
    return F


def alto(pares,w):
    """Tomar un negativo que quepa o, en su defecto, el mayor positivo."""
    def peso(p):
        return sum(w[i] for i in p)
    libres = sorted(pares,key=peso)
    S = sum(map(peso,libres))
    m = len(libres)
    amplitud = peso(libres[-1])-peso(libres[0])
    T = []
    z = 0
    while libres:
        j = 0 if z+m*peso(libres[0])>=S else -1
        v = libres.pop(j)
        T.append(v)
        z += m*peso(v)-S
        assert 0<=z<=m*amplitud
    return T


def revisar_serie(w,L,P):
    n = sum(w)
    K = (len(w)-1)*(len(w)-2)//2-len(L)
    assert len(set(P))==len(P)==K
    assert all(min(u)>0 and sum(u)==n for u in P)
    # Integrar la unión de cajas por franjas entre terceros extremos sucesivos.
    num = Counter()
    anterior = 0
    for z in sorted({u[2] for u in P}):
        h = 0
        for x,y in sorted(((x,y) for x,y,t in P if t>=z),reverse=True):
            if y<=h:
                continue
            for a,signo in ((anterior,1),(z,-1)):
                num[a+h] += signo
                num[a+y] -= signo
                num[a+h+x] -= signo
                num[a+y+x] += signo
            h = y
        anterior = z
    esperado = Counter({0:1,n:-K})
    for a in w:
        esperado[n-a] -= 1
    libres = set(combinations(range(len(w)),2))
    for t in L:
        for e in combinations(sorted(t),2):
            libres.remove(e)
    for t in L+list(libres):
        esperado[n-sum(w[i] for i in t)] -= 1
        for i in t:
            esperado[n-w[i]] += 1
    assert esperado==num


def cierre_final(w,G,variaciones,A,previa,stats):
    """Construir el último paso para a,b grandes."""
    b = w[1]
    d = variaciones[0]
    def masa(t):
        return sum(w[x] for x in t)
    q = masa(G[-1])
    s = len(A[0])//4
    primeras = G[:s]+G[-s:]
    p = min(map(masa,primeras))
    assert q==max(map(masa,primeras))
    if q>b:
        stats['herencia'] += 1
        return G+[(0,1)],True
    if p>4*d:
        stats['rotación'] += 1
        return [G[-1]]+G[:-1]+[(0,1)],False
    stats['subconjunto'] += 1
    H = sum(map(masa,previa[:s]))
    # Enumerar solo casos pequeños para independizar la selección del subconjunto.
    prefijos = {}
    for u in range(len(primeras)+1):
        for J in combinations(range(len(primeras)),u):
            prefijos[sum(masa(primeras[i]) for i in J)] = set(J)
    z = sorted(prefijos)
    assert all(y-x<=4*d for x,y in zip(z,z[1:]))
    j = bisect_left(z,H+4*sum(variaciones[1:]))
    assert z[j]<=H+b
    elegidos = prefijos[z[j]]
    P = [t for i,t in enumerate(primeras) if i in elegidos]
    S = [t for i,t in enumerate(primeras) if i not in elegidos]
    return P+G[s:-s]+S+[(0,1)],False


def ensayo(rng,modo,k,tamanos,inicio,empates,estadisticas):
    T = list(range(k))
    w = [0]*k
    A = []
    V = {}
    L = [tuple(T)] if inicio not in ['uniforme','abierta'] else []
    variaciones = []
    M = 9*sum(tamanos)
    for i,tam in enumerate(tamanos):
        u = len(w)
        B = list(range(u,u+tam))
        A.append(B)
        F = factores(B,modo,rng)
        for c in range(u):
            V[i,c] = F[c]
            L.extend((c,p,q) for p,q in F[c])
        if empates:
            w += [M+rng.randrange(4) for _ in B]
        else:
            w += rng.sample(range(M+u,M+u+tam),tam)
        variaciones.append(max(w[u:])-min(w[u:]))
    if inicio=='amplitud':
        for x in A[0]:
            w[x] = M+rng.randint(0,3*M)
        w[A[0][0]] = M
        w[A[0][1]] = 4*M
        variaciones[0] = 3*M
    R = sum(variaciones)
    for i,B in enumerate(A):
        assert min(w[x] for x in B)>=4*sum(variaciones[i+1:])
    if inicio=='uniforme':
        w[:k] = [4*R+1+i for i in range(k-1)]+[1]
    elif inicio in ('amplitud','corta','larga'):
        a = max(4*R,1)
        b = 2*max(w[k:]) if inicio=='larga' else a
        w[:3] = [a,b,rng.randint(1,2*M)]
        assert min(a,b)>=4*R
    else:
        a = (4*R or 1) if rng.randrange(2) else 2*min(w[k:])-2*R
        a = min(a,2*max(w[k:])+2*R-1)
        b = 2*max(w[k:])+2*R-a
        w[:3] = [a,b,rng.randint(1,2*M)]
        assert 4*R<=a<=2*min(w[k:])-2*R and a+b==2*max(w[k:])+2*R
    assert min(w)>0
    altas = {a:alto(f,w) for a,f in V.items()}
    primero = T[0]
    ordenes = []
    for i,B in enumerate(A):
        s = len(B)//4
        extremos = []
        for pareja in altas[i,primero]:
            extremos.extend(rng.sample(pareja,2))
        x = max(B,key=w.__getitem__)
        traslado = extremos.index(x)<2*s
        estadisticas['trasladada' if traslado else 'directa'] += 1
        extremos.remove(x)
        act = [None]*(4*s-1)
        act[::2] = extremos[:2*s]
        act[1::2] = extremos[2*s:][::-1]
        act.append(x)
        assert sorted(act)==B
        ordenes.append(act)
        primero = act[0]

    def centro(i,c,alta):
        bloques = []
        for u in reversed(range(i+1,len(A))):
            t = altas[u,c]
            s = len(t)//2
            bloques = t[:s]+bloques+t[s:]
        return bloques if alta else bloques[::-1]

    secuencia = []
    impura = False
    for i in reversed(range(-1,len(A))):
        lista = ordenes[i] if i>=0 else T
        izq,der = [],[]
        for j,c in enumerate(lista):
            if i==-1 and inicio in ('amplitud','corta','larga') and j==2:
                W,impura = cierre_final(w,centro(i,c,False),variaciones,A,
                                        secuencia[-1][1],estadisticas)
            elif i==-1 and inicio!='uniforme' and j==2:
                bloques = [(T[0],T[1])] if inicio=='recta' else [(T[0],),(T[1],)]
                W = bloques+centro(i,c,True)
            else:
                W = izq+centro(i,c,j%2==1)+der
            secuencia.append((c,W))
            if j%2==0:
                der = [(c,)]+der
            else:
                izq.append((c,))

    activos = set()
    por_centro = {v:[] for v in range(len(w))}
    for t in L:
        for p in t:
            por_centro[p].append(tuple(sorted(set(t)-{p})))
    anterior = [0]
    peso = 0
    total = sum(w)
    P = []
    for c,W in secuencia:
        assert sorted(i for t in W for i in t)==sorted(activos)
        assert sorted(tuple(sorted(t)) for t in W if len(t)==2)==sorted(
            t for t in por_centro[c] if set(t)<=activos)
        cortes = list(accumulate((sum(w[x] for x in v) for v in W),initial=0))
        D = cortes[-1]
        if impura and c==2:
            # La esquina heredada ya pertenece a P, con mayor altura.
            L0 = cortes[-2]
            assert anterior[-2]==L0
            cortes = [0]+[peso+x for x in cortes[:-2]]+[D]
            assert cortes[-2]<L0 and L0+peso<D
            for t in anterior[1:-1]:
                assert t==L0 or any(t<=x<=t+peso for x in cortes[1:-1])
        else:
            assert all(cortes[bisect_left(cortes,t)]<=t+peso for t in anterior)
        P.extend((t,D-t,total-D) for t in cortes[1:-1])
        anterior = cortes
        peso = w[c]
        activos.add(c)
    revisar_serie(w,L,P)
    estadisticas[modo] += 1
    estadisticas['sitios'] += len(P)


def ejecutar():
    rng = Random(34103)
    stats = Counter()
    for modo in ['circular','binario','residuos']:
        for n in range(1,5):
            for comienzo in ['recta','uniforme','abierta']:
                for empates in (True,False):
                    ensayo(rng,modo,3,[4*2**i for i in range(n)],comienzo,empates,stats)
    for _ in range(64):
        k = rng.randint(1,8)
        t = 4*((k+4)//4)
        ensayo(rng,'circular',k,[t,2*t+4],'uniforme',rng.randrange(2),stats)
    print('Control original',sorted(stats.items()))
    stats.clear()
    for modo in ['circular','binario','residuos']:
        for n in range(1,5):
            for comienzo in ['corta','larga','amplitud']:
                for empates in (True,False):
                    ensayo(rng,modo,3,[4*2**i for i in range(n)],comienzo,empates,stats)
    for _ in range(60):
        tam = 4*rng.randint(1,5)
        ensayo(rng,'circular',3,[tam,tam+4],'amplitud',rng.randrange(2),stats)
    print('Otra última fila',sorted(stats.items()))


if __name__=='__main__':
    ejecutar()
