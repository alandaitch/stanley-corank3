"""Python 3. Verifica las ventanas de los pseudobosques y el ideal de la familia de seis colores."""
from itertools import chain,combinations,product,accumulate
from collections import Counter,defaultdict
from random import Random

rng=Random(53264)
contador=Counter()

def iniciales():
    """Un núcleo regular explícito para los tres órdenes del ejemplo."""
    A=[24,506,514,613,893,897]
    B=[701,151,845,81,656,140]
    C=[-a-b for a,b in zip(A,B)]
    P=[sorted(range(6),key=R.__getitem__) for R in (A,B,C)]
    assert P==[[0,1,2,3,4,5],[3,5,1,4,0,2],[4,2,5,0,3,1]]
    aristas={frozenset(t) for p in P for t in zip(p,p[1:])}
    assert len(aristas)==15
    for i,j in combinations(range(6),2):
        assert len({p.index(i)<p.index(j) for p in P})==2
    # El vértice f maximiza, por separado para cada i,
    # z_r+c_{i,r} con c_i=(0,A_i,A_i+B_i). Se comprueba factibilidad
    # estricta sumando las diferencias en los ciclos de longitud 2 y 3.
    mejores=[]
    for f in product(range(3),repeat=6):
        if len(set(f))<3:continue
        t=[[10**6]*3 for _ in range(3)]
        for i,j in enumerate(f):
            c=[0,A[i],-C[i]]
            for k in range(3):t[j][k]=min(t[j][k],c[j]-c[k])
        if any(t[j][k]+t[k][j]<=0 for j,k in combinations(range(3),2)):continue
        if any(t[0][j]+t[j][k]+t[k][0]<=0 for j,k in [(1,2),(2,1)]):continue
        mejores.append(f)
    assert len(mejores)==10
    return P,mejores

def sentido(V,C,w,pos):
    m=len(V)
    u=min(V,key=w.__getitem__)
    t=V.index(u)
    for h in (u,min([V[t-1],V[(t+1)%m]],key=w.__getitem__)):
        for d in (1,-1):
            i=V.index(h)
            Q=[V[(i+j*d)%m] for j in range(m)]
            D=[C[(i+j*d-int(d<0))%m] for j in range(m)]
            if w[Q[-2]]<w[h]:continue
            for j in range(1,m-1):
                if (pos[D[0]]-pos[D[j]])*(pos[D[-1]]-pos[D[0]])>=0 and w[Q[j]]>=w[h]:
                    return Q,D,j,pos[D[0]]>pos[D[-1]]
    raise AssertionError()

def cortes(G,w):
    return [0,*accumulate(sum(w[x] for x in grupo) for grupo in G)]

def fila(G,prev,u,h,V,C,j,hijos,colores,sitio,indice,w):
    # G es la palabra anterior en orientación c_1<B.
    W=list(chain.from_iterable(G))
    primer=C[0]
    B=C[-1]
    fin=V[-1]
    jmp=V[j]
    if prev==V[1]:
        W.remove(h)
        W.insert(W.index(primer)+1,h)
    if hijos[u]:
        assert prev==hijos[u][-1]
        c=colores[prev]
        for t in hijos[u][:-1]:
            r=colores[t]
            W.remove(t)
            W.insert(W.index(r)+int(indice[r]<indice[c]),t)
        W.insert(W.index(c),prev)
    elif prev is not None:
        c=colores[prev]
        W.insert(W.index(c)+int(sitio[prev]),prev)
    if prev==jmp:
        contador['inmediato' if u==fin else 'anticipado']+=1
        contador['hoja' if not hijos[u] else 'progenitor']+=1
        W.remove(h)
        W.insert(W.index(B)+int(indice[colores[hijos[fin][-1]]]>indice[B]),h)
    if u==fin and prev!=jmp:
        W.remove(h)
        W.insert(W.index(B)+int(indice[c]>indice[B]),h)
    pares=[(a,colores[a]) for a in hijos[u]]
    if u==fin:pares.append((h,B))
    fusion=set()
    for x,y in pares:
        a,b=sorted([W.index(x),W.index(y)])
        assert b==a+1
        fusion.add(b)
    L=[]
    for i,x in enumerate(W):
        if i in fusion:L[-1].append(x)
        else:L.append([x])
    if prev is not None:
        A=cortes(G,w)
        D=cortes(L,w)
        e=0
        for t in A:
            while D[e]<t:e+=1
            assert D[e]<=t+w[prev]
        contador['ventanas']+=len(A)
    return L

def componente(inicio,V,C,ramas,w):
    pos={x:i for i,x in enumerate(inicio)}
    V,C,j,rev=sentido(V,C,w,pos)
    orden=inicio[::-1] if rev else inicio[:]
    indice={x:i for i,x in enumerate(orden)}
    hijos=defaultdict(list)
    colores={}
    for padre,hijo,color in ramas+list(zip(V[1:],V[:-1],C[:-1])):
        hijos[padre].append(hijo)
        colores[hijo]=color
    sitio={}
    post=[]
    def visitar(u):
        H=hijos[u]
        if H:
            H.sort(key=w.__getitem__)
            pivote=colores[H[-1]]
            for t in H:
                sitio[t]=indice[colores[t]]<indice[pivote]
                visitar(t)
        post.append(u)
    visitar(V[-1])
    G=[[x] for x in orden]
    previo=None
    filas=[]
    for u in post:
        G=fila(G,previo,u,V[0],V,C,j,hijos,colores,sitio,indice,w)
        filas.append((u,G[::-1] if rev else G))
        previo=u
    assert filas[0][1]==[[x] for x in inicio]
    return filas

def un_ciclo(m,N):
    S=list(range(N))
    V=list(range(N,N+m))
    a,b=rng.randint(1,N//2-1),rng.randint(N//2+1,N-2)
    C=[]
    for i in range(m):
        C.append(rng.choice([x for x in range(a,b+1) if x not in C[-1:] and (i<m-1 or x!=C[0])]))
    libres=list(range(a))+list(range(b+1,N))
    ramas=[]
    n=N+m
    for v in V:
        for c in rng.sample(libres,rng.randint(0,len(libres))):
            ramas.append((v,n,c))
            n+=1
            ult=c
            for _ in range(rng.randrange(3)):
                ant=ult
                ult=rng.choice([x for x in S if x!=ant])
                ramas.append((n-1,n,ult))
                n+=1
    w=[rng.randint(1,57) for _ in range(n)]
    componente(S,V,C,ramas,w)
    return n

def numerador(sitios,n):
    altos=[[0]*(n+1) for _ in range(n+1)]
    for x,y,z in sitios:
        assert min(x,y,z)>0 and x+y+z==n
        altos[x][y]=max(altos[x][y],z)
    delta=Counter()
    for x in range(n-2,0,-1):
        for y in range(n-x-1,0,-1):
            z=altos[x][y]=max(altos[x][y],altos[x+1][y],altos[x][y+1])
            if z:
                delta[x+y-2]+=1
                delta[x+y+z-2]-=1
    return {i:delta[i]-2*delta[i-1]+delta[i-2] for i in range(n+1)}

def completo(maximo):
    P,F=iniciales()
    w=[rng.randint(1,maximo) for _ in range(6)]
    sitios=[list(sum(w[i] for i,x in enumerate(f) if x==j) for j in range(3)) for f in F]
    triples=[]
    todos=list(range(6))
    n=sum(w)
    for eje in range(3):
        a,b,z=eje,(eje+1)%3,(eje+2)%3
        colores=[t for t in P[eje] if t<6]
        for i,j in zip(colores,colores[1:]):
            V=list(range(len(w),len(w)+4))
            w.extend(rng.randint(1,maximo) for _ in V)
            C=[i,j,i,j]
            ramas=[]
            for v in V:
                for color in range(6):
                    if color in (i,j):continue
                    ramas.append((v,len(w),color))
                    w.append(rng.randint(1,maximo))
            triples+=ramas+list(zip(V,V[1:]+V[:1],C))
            filas=componente(P[eje],V,C,ramas,w)
            for p,G in filas:
                assert set(chain.from_iterable(G))==set(todos)
                L=cortes(G,w)
                assert L[-1]==n
                if p==filas[0][0]:
                    for s in sitios:
                        assert any(s[a]<=t and s[b]<=n-t for t in L)
                c=w[p]
                for s in sitios:
                    s[z]+=c
                for t in L[1:-1]:
                    s=[0]*3
                    s[a],s[b],s[z]=t,n-t,c
                    sitios.append(s)
                P[eje]=[*chain.from_iterable(G),p]
                P[a-1 if a>0 else 2].insert(0,p)
                P[b].append(p)
                todos.append(p)
                n+=c
    f=[len(w)-1]*len(w)
    real=Counter({0:1})
    for i,j in combinations(todos,2):real[n-w[i]-w[j]]-=1
    for L in triples:
        for i in L:f[i]-=1
        for i,j in combinations(L,2):real[n-w[i]-w[j]]+=1
        real[n-sum(w[i] for i in L)]-=1
    for i,r in enumerate(f):real[n-w[i]]+=r-1
    T=sum(real.values())
    real[n]-=T
    assert len(sitios)==T
    D=numerador(sitios,n)
    assert all(D[i]==real[i] for i in D)
    print('Familia de seis colores, peso máximo',maximo,'puntos',len(w),'masa',n,'ternas',len(triples),'sitios',T)

if __name__=='__main__':
    print('Sitios del núcleo', [''.join(map(str,f)) for f in iniciales()[1]])
    for m in range(3,14):
        for _ in range(80):un_ciclo(m,rng.randint(7,12))
    print('880 ciclos',dict(contador))
    for b in (1,3,5):completo(b)
