"""CDSX. Python 3.12. Ejecutar con -B y las aserciones activas."""
from collections import Counter, defaultdict
from itertools import combinations, product, permutations, accumulate
from random import Random
import json
import sys

cuenta = Counter()
I = range(3)


def lista(T, i=0):
    if isinstance(T, tuple):
        return list(T[::-1] if i==1 else T)
    if isinstance(T, int):
        return [T]
    return [p for h in ((i-1)%3, i, (i+1)%3) if h in T for p in lista(T[h],i)]


def sustituir(T, p, U):
    if isinstance(T, int):
        return U if T == p else T
    return {i:sustituir(h,p,U) for i,h in T.items()}


def unir(hijos):
    if len(hijos)==1:
        return hijos[0]
    j=len(hijos)//2
    return {0:unir(hijos[:j]), 1:unir(hijos[j:])}


def libre(L, lado, otro=None):
    if len(L)==1:
        return L[0]
    a,b=lado, (lado+1)%3 if otro is None or otro==lado else otro
    if (a+1)%3!=b:
        a,b=b,a
    j=len(L)//2
    return {a:libre(L[:j],a,b), b:libre(L[j:],a,b)}


def bloques(partes,lado,con_terna=False):
    indices=[(lado-1)%3,lado,(lado+1)%3][-len(partes):]
    if not con_terna:
        return {i:libre(L,lado,i) for i,L in zip(indices,partes)}
    return {i:una(L,terna,lado) for i,(L,terna) in zip(indices,partes)}


def una(L,terna,lado):
    if not terna:
        return libre(L,lado)
    a,b,c=sorted(L.index(p) for p in terna)
    return bloques([L[:b],L[b:c],L[c:]],lado)


def insertar(T,p,lado,k):
    L=lista(T,lado)
    if k==len(L):
        return sustituir(T,L[-1],libre([L[-1],p],lado))
    return sustituir(T,L[k],libre([p,L[k]],lado))


def grafo(S):
    apar=defaultdict(list)
    for i,t in enumerate(S):
        for p in t:
            apar[p].append(i)
    G=[{} for t in S]
    term=[]
    for p,U in sorted(apar.items()):
        if len(U)==1:
            term.append((U[0],p))
        else:
            i,j=U
            assert j not in G[i]
            G[i][j]=G[j][i]=p
    return G,term


def explorar(G,x,ignorar=(),permitir=None):
    padres={x:x}
    cola=[x]
    for v in cola:
        for u,p in G[v].items():
            if p in ignorar or u in padres or (permitir is not None and u not in permitir):
                continue
            padres[u]=v
            cola.append(u)
    return padres


def ruta(padres,u):
    camino=[u]
    while padres[u]!=u:
        u=padres[u]
        camino.append(u)
    return camino[::-1]


def componentes(G,V):
    falta=set(V)
    while falta:
        aux=explorar(G,min(falta),permitir=falta)
        falta.difference_update(aux)
        yield sorted(aux)


def ciclo(G):
    cola=[[x] for x in range(len(G))]
    for L in cola:
        x=L[0]
        for y in G[L[-1]]:
            if y==x and len(L)>=4 and len(L)%2==0:
                return L
            if y>x and y not in L:
                cola.append(L+[y])
    raise AssertionError('Falta ciclo par')


def theta(G):
    C=ciclo(G)
    for U in componentes(G,set(range(len(G)))-set(C)):
        padre=explorar(G,U[0],permitir=set(U))
        enlace=[(i,ruta(padre,y)) for i,x in enumerate(C) for y in G[x] if y in padre]
        for (i,L),(j,R) in combinations(enlace,2):
            if (j-i+len(L)-len(R))%2:
                continue
            k=0
            while k<min(len(L),len(R)) and L[k]==R[k]:
                k+=1
            puente=[C[i]]+L[k-1:][::-1]+R[k:]+[C[j]]
            return [C[i:j+1],(C[j:]+C[:i+1])[::-1],puente]
    raise AssertionError('Faltan los brazos')


def subarbol(S,P):
    G,_=grafo(S)
    ramas=[armar([S[i] for i in C]) for C in componentes(G,range(len(S)))]
    return unir(ramas+sorted(set(P)-set().union(*S)))


def caminos(S,G,rutas,terminales=()):
    interior=set().union(*map(set,rutas))
    brazos=[[G[x][y] for x,y in zip(L,L[1:])] for L in rutas]
    if terminales:
        brazos[0]=[terminales[0]]+brazos[0]+[terminales[1]]
    A=set().union(*S)-set().union(*map(set,brazos))
    TA=subarbol([s for i,s in enumerate(S) if i not in interior],A)
    # Base siete. Una suma alternada tiene coeficientes de magnitud a lo sumo dos.
    z={p:7**i for i,p in enumerate(lista(TA,0))}
    valor={}
    for L,U in zip(rutas,brazos):
        valor[U[0]]=0
        for x,p,q in zip(L if terminales else L[1:-1],U,U[1:]):
            s,=S[x]-{p,q}
            valor[q]=-z[s]-valor[p]
        for j in (0,1):
            assert len(set(valor[p] for p in U[j::2]))==len(U[j::2])
    B=[p for U in brazos for p in U[::2]]
    D=[p for U in brazos for p in U[1::2]]
    signo={valor[U[-1]]>0 for U in brazos if len(U)>1}
    impar=not terminales and len(brazos[0])%2
    # Se desplazan los brazos para separar todos los empates.
    M=10*(1+max(map(abs,valor.values())))
    for j,U in enumerate(brazos):
        mov=20*M*j
        if impar and len(signo)==1:
            mov=0 if len(U)==1 else -5*valor[U[-1]]+j+1
        for i,p in enumerate(U):
            valor[p]=10*valor[p]+(-1)**i*mov
    for L in (B,D):
        L.sort(key=valor.get)
        assert all(valor[p]<valor[q] for p,q in zip(L,L[1:]))
    if terminales:
        cuenta['camino']+=1
        return {0:TA,1:libre(B,1),2:libre(D,2)}
    ini=[U[0] for U in brazos]
    fin=[U[-1] for U in brazos]
    if not impar:
        cuenta['theta par']+=1
        return {0:TA,1:una(B,ini,1),2:una(D,fin,2)}
    if len(signo)==2:
        cuenta['theta impar mixta']+=1
        TB=bloques([sorted(U[::2],key=valor.get) for U in brazos],1)
    else:
        if False in signo:
            ini,fin=fin,ini
        comun=set(ini)&set(fin)
        i=max(B.index(p) for p in ini)+1
        if comun:
            cuenta['theta impar corta']+=1
            j=max(B.index(p) for p in fin)
            TB=bloques([(B[:i],ini),(B[i:j],[]),(B[j:],[])],1,True)
        else:
            cuenta['theta impar larga']+=1
            TB=bloques([(B[:i],ini),(B[i:],fin)],1,True)
    return {0:TA,1:TB,2:libre(D,2)}


def armar(S):
    G,term=grafo(S)
    V=set(range(len(G)))
    if len(term)>=2:
        L,p,q=min(((ruta(explorar(G,u),v),p,q) for (u,p),(v,q) in combinations(term,2)),
                  key=lambda t:len(t[0]))
        return caminos(S,G,[L],[p,q])
    aristas=sorted((u,v,p) for u in V for v,p in G[u].items() if u<v)
    for u,v,p in aristas:
        X=set(explorar(G,u,(p,)))
        if v not in X:
            cuenta['puente']+=1
            return sustituir(armar([S[i] for i in sorted(X)]),p,armar([S[i] for i in sorted(V-X)]))
    lados=[]
    for (u,v,p),(_,_,q) in combinations(aristas,2):
        X=set(explorar(G,u,(p,q)))
        if v not in X:
            for Y in (X,V-X):
                if not term or (term[0][0] not in Y and len(V-Y)>1):
                    lados.append((Y,p,q))
    if not lados:
        return caminos(S,G,theta(G))
    X,p,q=min(lados,key=lambda t:len(t[0]))
    R=armar([S[i] for i in sorted(V-X)])
    Q=[S[i] for i in sorted(X)]
    if len(Q)!=4:
        cuenta['corte doble']+=1
        return sustituir(armar([{p if x==q else x for x in t} for t in Q]),p,R)
    cuenta['cierre Pasch']+=1
    if lista(R).index(p)<lista(R).index(q):
        p,q=q,p
    a,b=sorted(next(t-{p} for t in Q if p in t))
    c,d=sorted(next(t-{q} for t in Q if q in t))
    z,=set().union(*Q)-{p,q,a,b,c,d}
    if {z,a,c} in Q:
        c,d=d,c
    return {0:insertar(R,z,0,lista(R).index(p)),1:libre([a,c],1),2:libre([b,d],2)}


def repartir(T,S):
    L=[lista(T[i],i) if i in T else [] for i in I]
    ind={p:(i,k) for i in I for k,p in enumerate(L[i])}
    assert len(ind)==sum(map(len,L))
    dentro=[[] for _ in I]
    cruz=[]
    for t in S:
        filas=sorted(ind[p] for p in t)
        if filas[0][0]==filas[-1][0]:
            dentro[filas[0][0]].append(t)
        else:
            assert [i for i,k in filas]==list(I)
            cruz.append(tuple(k for i,k in filas))
    for u,v in combinations(cruz,2):
        assert min(a-b for a,b in zip(u,v))<0<max(a-b for a,b in zip(u,v))
    return L,dentro,cruz


def restaurar(T,S,a,b,c):
    L,dentro,cruz=repartir(T,S)
    i,j=next(i for i in I if b in L[i]),next(j for j in I if c in L[j])
    if i==j:
        return {**T, i:restaurar(T[i],dentro[i],a,b,c)}
    k=3-i-j
    if k not in T:
        cuenta['nuevo hijo']+=1
        return {**T,k:a}
    cuenta['hueco']+=1
    x,y=L[i].index(b),L[j].index(c)
    h=max((q[k]+1 for q in cruz if q[i]>=x and q[j]>=y),default=0)
    assert all(q[k]>=h for q in cruz if q[i]<=x and q[j]<=y)
    return {**T,k:insertar(T[k],a,k,h)}


def sitios(w,T,S):
    if isinstance(T,tuple):
        assert len(S)==4
        c=list(accumulate([w[p] for p in T],initial=0))
        return {(c[i+1],c[j]-c[i+1],c[-1]-c[j])
                for i,j in combinations(range(6),2) if i+1<j
                and not any({T[i],T[j]}<=t and set(T[i+1:j])&t for t in S)}
    if isinstance(T,int):
        assert not S
        return set()
    L,dentro,cruz=repartir(T,S)
    pref=[list(accumulate([w[p] for p in U],initial=0)) for U in L]
    W=[U[-1] for U in pref]
    n=sum(W)
    ideal=set()
    for q in cruz:
        ideal.update(product(*(range(x+1) for x in q)))
    R=set()
    for q in product(*(range(len(U)) for U in pref)):
        antes=tuple(x-1 for x in q)
        if q in ideal or antes in cruz or (min(q)>0 and antes not in ideal):
            continue
        x,y,z=[pref[i][q[i]] for i in I]
        v=W[1]-y+z,W[2]-z+x,W[0]-x+y
        if min(v)>0:
            R.add(v)
    for i in T:
        for v in sitios(w,T[i],dentro[i]):
            R.add(tuple(v[j]+(i==j)*(n-W[i]) for j in I))
    return R


def comprobar(w,S,R):
    m,n=len(w),sum(w)
    pares=set(combinations(range(m),2))
    for t in S:
        for par in combinations(sorted(t),2):
            pares.remove(par)
    assert len(R)==1-m+2*len(S)+len(pares)
    assert all(min(t)>0 and sum(t)==n for t in R)
    num=Counter({0:1,n:-len(R)})
    for p in range(m):
        num[n-w[p]]-=1
    for t in list(pares)+S:
        num[n-sum(w[p] for p in t)]-=1
        for p in t:
            num[n-w[p]]+=1
    marcas={(x,y):z for x,y,z in R}
    cola=[0]*(n+1)
    h=[0]*(n+1)
    for x in range(n-1,0,-1):
        for y in range(n-x,0,-1):
            cola[y]=max(cola[y],cola[y+1],marcas.get((x,y),0))
            h[x+y-2]+=1
            h[x+y-2+cola[y]]-=1
    h=list(accumulate(h))
    s=h
    for _ in I:
        s=[a-b for a,b in zip(s,[0]+s)]
    assert s==[num[i] for i in range(n+1)]
    return h[:n-2]


def certificado(pesos,ternas,pelar=False):
    w=pesos
    # Puntos desde cero. Con pelado solo se admiten hojas individuales en el núcleo.
    assert all(isinstance(x,int) and x>0 for x in w)
    S=[set(t) for t in ternas]
    assert all(len(t)==3 and 0<=min(t)<=max(t)<len(w) for t in S)
    assert all(len(t&u)<=1 for t,u in combinations(S,2))
    P=set(range(len(w)))
    Q=S.copy()
    pila=[]
    while pelar:
        f=Counter(p for t in Q for p in t)
        a=next((p for p in sorted(P) if f[p]==1),None)
        if a is None:
            break
        t=next(t for t in Q if a in t)
        pila.append((a,*sorted(t-{a})))
        P.remove(a)
        Q.remove(t)
    G,_=grafo(Q)
    hojas=[]
    omitir=set()
    for C in componentes(G,range(len(Q))):
        if len(C)!=4 or any(len(G[i])!=3 for i in C):
            continue
        if pila:
            raise ValueError('CDSX3 exige un núcleo sin componente cerrada de Pasch.')
        omitir.update(C)
        pts=sorted(set().union(*(Q[i] for i in C)))
        modelo=[(0,1,2),(0,3,4),(1,3,5),(2,4,5)]
        p=next(p for p in permutations(pts)
               if w[p[4]]==min(w[x] for x in pts) and w[p[3]]<=w[p[2]]
               and all({p[j] for j in t} in Q for t in modelo))
        hojas.append(tuple(p[i] for i in (0,1,2,4,3,5)))
        P.difference_update(pts)
        cuenta['hoja Pasch']+=1
    if P:
        hojas.append(subarbol([t for i,t in enumerate(Q) if i not in omitir],P))
    T=unir(hojas)
    for a,b,c in pila[::-1]:
        T=restaurar(T,Q,a,b,c)
        Q.append({a,b,c})
    assert sorted(lista(T))==list(range(len(w)))
    R=sitios(w,T,S)
    h=comprobar(w,S,R)
    return dict(pesos=w,ternas=[sorted(t) for t in S],h=h,
                maximales=[[x-1 for x in v] for v in sorted(R)])


def estrellas(n,aristas):
    D=[[] for _ in range(n)]
    for p,(i,j) in enumerate(aristas):
        D[i].append(p)
        D[j].append(p)
    k=len(aristas)
    for t in D:
        while len(t)<3:
            t.append(k)
            k+=1
    return k,D


def petersen():
    E=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]
    E.extend((5+i,5+(i+2)%5) for i in range(5))
    m,S=estrellas(10,E)
    return certificado(list(range(1,m+1)),S)


def controles():
    rng=Random(310126)
    Z=petersen()
    print('Petersen, masa',sum(Z['pesos']),'maximales',len(Z['maximales']))
    m,S=estrellas(4,list(combinations(range(4),2)))
    certificado([1,5,3,7,2,9],S)
    certificado([2]*12,S+[[x+6 for x in t] for t in S])
    # Dos K4 con una arista subdividida en cada uno y un puente entre subdivisiones.
    E=[(i,j) for i,j in combinations(range(4),2) if (i,j)!=(0,1)]+[(0,4),(1,4)]
    m,S=estrellas(10,E+[(i+5,j+5) for i,j in E]+[(4,9)])
    certificado(list(range(1,m+1)),S)
    N=0
    tot=0
    for n in range(6,19,2):
        for j in range(60):
            E=[(i,(i+1)%n) for i in range(n)]
            while True:
                X=rng.sample(range(n),n)
                if all((x-y)%n not in [1,n-1] for x,y in zip(X[::2],X[1::2])):
                    break
            E+=list(zip(X[::2],X[1::2]))
            if j%3==1:
                i,k=E.pop()
                E.extend([(i,n),(k,n)])
            if j%3==2:
                E=E[:-rng.randint(1,n//2)]
            m,S=estrellas(n+int(j%3==1),E)
            if j%2:
                for _ in range(7):
                    usados={p for t in S if 0 in t for p in t}
                    libres=sorted(set(range(1,m))-usados)
                    if not libres:
                        break
                    S.append([0,rng.choice(libres),m])
                    m+=1
            Z=certificado([rng.randint(1,4) for _ in range(m)],S,bool(j%2))
            tot+=len(Z['maximales'])
            N+=1
    print('Ensayos adicionales',N,'maximales',tot)
    for nombre in sorted(cuenta):
        print(nombre,cuenta[nombre])


if __name__=='__main__':
    if sys.argv[1:]==['--petersen']:
        print(json.dumps(petersen()))
    elif sys.argv[1:]==['--entrada']:
        print(json.dumps(certificado(**json.load(sys.stdin))))
    else:
        controles()
