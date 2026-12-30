"""Control de BPCX1 y BPCX2, adaptación de DBCO. Python 3.10 o posterior, sin -O."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random


def listas(e, azar,solo_pares):
    """Los grupos se asignan a centros disjuntos o a rectas libres."""
    pares = set(combinations(range(e), 2))
    familias = []
    while pares:
        a,b = azar.choice(sorted(pares))
        grupo = {a,b}
        for x in range(0 if solo_pares else e):
            if azar.randrange(2) and all(tuple(sorted([x,y])) in pares for y in grupo):
                grupo.add(x)
        pares.difference_update(combinations(sorted(grupo), 2))
        juntos = [i for i,(d,L) in enumerate(familias)
                  if d and all(not (g & grupo) for g in L)]
        if juntos and azar.randrange(2):
            familias[azar.choice(juntos)][1].append(grupo)
        else:
            familias.append((azar.choice([0,1,4,39,104]),[grupo]))
    return familias


def comprobar(c,pesos,mults,azar,total):
    k=len(pesos)
    pares=pesos[0]>pesos[1]
    g=gcd(c,pesos[0])
    if pares:
        assert all(gcd(c,x)==g and x>c for x in pesos)
        assert all(x-y==g for x,y in zip(pesos,pesos[1:]))
    else:
        x,y=pesos
        assert c<x<y and y%g==0 and y-x>=gcd(c,y)-g
        m,n=mults
    bmax=max(pesos)
    e=sum(mults)
    B=[x for x,nx in zip(pesos,mults) for _ in range(nx)]
    X=[sum(B[:i+1]) for i in range(e)]
    bloques=[(sum(mults[:j]),sum(mults[:j+1])) for j in range(k)]
    finales=dict(bloques)
    familias=listas(e,azar,pares)
    if not pares:
        familias.sort(key=lambda L:not any(set(range(m))<=G for G in L[1]))
    D=2*bmax+1
    altura=[D]*e
    marcas=[set() for _ in range(X[-1]+1)]
    q=Counter()

    def rect(a,h,n=1):
        for i in range(a):
            for j in range(h):
                q[i+j]+=n

    for i,u in enumerate(X):
        marcas[u].add(D)
        rect(B[i],D)

    def subir(f,r):
        return f+(r-f)%c

    def ordinarios(i,h):
        assert h>=altura[i] and (h-altura[i])%c==0
        marcas[X[i]].update(range(altura[i]+c,h+1,c))
        altura[i]=h

    def fase(i):
        return (X[i]+altura[i])%c

    def operar(i,diagonal=False):
        assert B[i]==B[i+1]
        b=B[i]
        s=(fase(i)-fase(i+1))%c
        U=b+s-(b+s)%c
        v=(s-b)%c
        if (not diagonal and not s) or (diagonal and U==b+s):
            return
        if i+2 in finales:
            j=i+2
            h=gcd(c,B[j])
            t=c-(altura[i+1]-D)%h
            ajustar(j,(X[j]+altura[i+1]+t)%c,finales[j])
            assert (altura[j]-altura[i+1]-t)%c==0
            assert B[j]+t>=b+c-g
            total['guardias']+=1
            total['guardias_desfasadas']+=int(t<c)
        F=subir(max(altura)+3*bmax,altura[i+1])
        ordinarios(i,F+b+s-c)
        ordinarios(i+1,F)
        if diagonal:
            altura[i]=F+U
            altura[i+1]=F+b+s
            for p in range((b+s)%c,U,c):
                marcas[X[i]+p].add(F+b+s-p)
            marcas[X[i+1]].add(F+b+s)
            total['diagonales']+=1
        else:
            altura[i]=F+b+c
            altura[i+1]=F+b+v
            for p in range(s,b,c):
                marcas[X[i]+p].add(F+b)
            marcas[X[i]].add(altura[i])
            marcas[X[i+1]].add(altura[i+1])
            total['intercambios']+=1

    def ajustar(i,t,fin):
        for j in range(c):
            if fase(i)==t:
                return
            assert i<fin-1
            if i==fin-2:
                operar(i)
                operar(i,True)
            else:
                ajustar(i+1,(fase(i)-B[i])%c,fin)
                operar(i)
        raise AssertionError()

    def fijar(T):
        for a,b in bloques:
            for i in range(a,b-1):
                ajustar(i,(X[i]+T[i])%c,b)
        assert all((T[i]-altura[i])%c==0 for i in range(e))

    for d,L in familias:
        G=L+[{i} for i in range(e) if all(i not in h for h in L)]
        for grupo in G:
            masa=d
            for k in sorted(grupo):
                rect(B[k],masa)
                masa+=B[k]
        if not pares:
            U,V=[],[]
            for grupo in G:
                i=sum(h<m for h in grupo)
                j=len(grupo)-i
                if i:
                    U.append([l*x+j*y for l in reversed(range(i))])
                if j:
                    V.append([l*y for l in reversed(range(j))])
            P=max(U)
            Q=max(V)
            U.remove(P)
            V.remove(Q)
            inc=sorted(sum(U,[]))+P+Q+sorted(sum(V,[]))
            i,J=len(P),len(Q)
            T=[D]*e
            if i<m:
                T[0]+=sum(altura[:m])-m*D
            if J<n:
                T[-1]+=sum(altura[m:])-n*D
        else:
            inc=[]
            T=[D]*e
            for a,b in bloques:
                internos=0
                otros=[]
                for grupo in G:
                    I=sorted(grupo)
                    if len(I)==2 and a<=I[0] and I[1]<b:
                        internos+=1
                    else:
                        for l in I:
                            if a<=l<b:
                                otros.append(0 if l==I[-1] else B[I[-1]])
                inc+=[B[a],0]*internos+sorted(otros)
                if a and inc[a-1]>inc[a]:
                    assert internos==0
                    T[a]=T[a-1]
                    total['uniones']+=1
                r=(sum(altura[a:b])-sum(T[a:b]))%c
                assert r%g==0
                if otros:
                    T[b-1]+=r
                else:
                    total['mitades']+=1
                    t=next(t for t in range(0,c,g) if (2*t-r)%c==0)
                    T[b-1]+=t
                    T[b-2]+=t
        for i in range(1,e):
            assert inc[i-1]-inc[i]<=B[i]
            if inc[i-1]>inc[i]:
                assert (T[i-1]-T[i])%c==0
        fijar(T)
        D+=d
        z=max(altura)+3*bmax
        for k in reversed(range(e)):
            z=subir(z,altura[k])
            ordinarios(k,z)
            if d+inc[k]:
                altura[k]+=d+inc[k]
                marcas[X[k]].add(altura[k])

    T=[D+X[-1]-p for p in X]
    fijar(T)
    R=(max(altura)+3*bmax+c-D+c-1)//c
    for i,t in enumerate(T):
        ordinarios(i,t+R*c)
        rect(B[i],c,R)
    hist=[0]*(max(q)+1)
    v=[10**9]*(altura[0]+1)
    for j in reversed(range(e)):
        for u in range(X[j],X[j]-B[j],-1):
            t=10**9
            for h in range(altura[j],0,-1):
                t=0 if h in marcas[u] else min(t,v[h])+1
                v[h]=t
                hist[t]+=1
    assert hist==[q[i] for i in range(max(q)+1)]
    total.update(tableros=1,celdas=sum(hist),listas=len(familias))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    azar=Random(309)
    total=Counter()
    for c,x,y in [(2,3,4),(4,5,8),(4,6,8),(6,8,10),(6,8,12),(6,7,9)]:
        for m,n in [(2,2),(2,3),(3,2)]:
            comprobar(c,[x,y],[m,n],azar,total)
    for c,p in [(3,[5,4]),(5,[8,7,6]),(6,[10,8]),(5,[9,8,7,6])]:
        comprobar(c,p,[2]*len(p),azar,total)
        if len(p)<=3:
            comprobar(c,p,[3]+[2]*(len(p)-1),azar,total)
    for k in sorted(total):
        print(k,total[k])
    print('Sin diferencias.')
