"""Revisión propia de DPUEX2. La fila 0 hereda el orden de T de la primera."""
from collections import Counter
from random import Random
from itertools import accumulate,combinations
from bisect import bisect_left
rng=Random(672513)
totales=Counter()


def correcta(v,m,a,e,delta):
    assert m>=25*a and a>=10*max(e,delta)
    n=sum(i<0 for i in v)
    assert n>=2
    L=len(v)-n
    t=sorted(i for i in v if i<0)
    q=sorted(i for i in v if i>=0)
    b=a+e
    def masa(B):
        return sum(v[i] for i in B)
    def balance(P,lo,hi):
        # Banda multiplicada por 2.
        if not P: return []
        r=[]
        total=sum(map(masa,P))
        k=len(P)
        p=P[:]
        rng.shuffle(p)
        x=0
        while p:
            j=next(i for i,h in enumerate(p) if lo*k<=x+2*(k*masa(h)-total)<=hi*k)
            g=p.pop(j)
            x+=2*(k*masa(g)-total)
            r.append(g)
        assert x==0
        return r
    tab=[{} for _ in q]
    perm=rng.sample(q,L)
    for x,y in combinations(q,2):
        c=(perm[x]+perm[y])%max(L,n)
        if c<n and rng.randrange(3):
            tab[y][x]=t[c]
    def prelim(k):
        T=rng.sample(t,n)
        Q=rng.sample(q[:k],k)
        R=tab[k]
        T=[j for j in T if j not in R.values()]
        Q=[j for j in Q if j not in R]
        if n>=25 and k<=n-6:
            T.sort(key=v.__getitem__,reverse=True)
        P=[(i,j) for i,j in R.items()]
        while T and Q:
            P.append((Q.pop(),T.pop()))
        U=[(i,) for i in Q]
        rng.shuffle(P)
        return P,T,U
    data=[None]+[prelim(k) for k in range(1,L)]
    inactivas={}
    for k in range(1,min(n,L)):
        d=n-k
        if d<13 or d%2 and k>1:
            continue
        Ks=[k] if d%2 or k+1==L else [k,k+1]
        necesarios=set()
        for j in Ks:
            P,T,U=data[j]
            necesarios|={h for _,h in P}|{max(T,key=lambda h:v[h])}
        J=min(n,2*k+14) if d%2==0 else 14
        V=sum(sorted((v[h] for h in t),reverse=True)[:J])
        activos=set(necesarios)
        rest=rng.sample(list(set(t)-activos),n-len(activos))
        if k<=2 or d%2:
            activos.update(sorted(rest,key=v.__getitem__,reverse=True)[:J-len(activos)])
        else:
            suma=masa(activos)
            for h in rest:
                if suma+v[h]<=V:
                    activos.add(h)
                    suma+=v[h]
            assert V-b<suma<=V
        cola=rng.sample(list(set(t)-activos),n-len(activos))
        for j in Ks:
            inactivas[j]=cola
        if cola:
            totales['colas']+=1

    def fila(k):
        d=abs(n-k)
        alta=d%2
        R=tab[k]
        P,T,U=data[k]
        ee=e+delta
        iz=der=[]
        if k<n:
            cola=inactivas.get(k,[])
            T=[h for h in T if h not in cola]
            h=max(T,key=v.__getitem__)
            T.remove(h)
            F=min(13,d)
            reserva=[h]+T[:F-1]
            resto=T[F-1:]
            assert len(resto)<=2*k
            iz=reserva if alta else []
            der=cola if alta else reserva[::-1]+cola
            P.sort(key=masa)
            rem=sorted(resto,key=v.__getitem__)
            z,h=divmod(len(rem),k)
            ajenas=[]
            for i in range(k):
                dim=z+int(i>=k-h)
                ajenas.append(rem[:dim])
                rem=rem[dim:]
            assert not rem
            P=[tuple([*g,*X]) for g,X in zip(P,ajenas)]
            totales['adicionales']+=len(resto)
            if any(len(x)==2 for x in ajenas):
                totales['dobles']+=1
            minimo=P.pop(0)
            assert all(masa(g)>=masa(minimo) for g in P)
            u=ee if d<=13 else 2*b+ee
            if alta:
                bloques=balance(P,0,2*u) if d==1 else balance(P,-2*u,0)
                bloques.append(minimo)
            else:
                bloques=[minimo]+balance(P,0,2*u)
        elif k==n:
            j=min(range(n),key=lambda i:masa(P[i]))
            bloques=[P.pop(j)]+balance(P,-2*ee,0)
        elif d<=5 or n<5:
            P=balance(P,0,2*ee) if d==1 else balance(P,-ee,ee)
            bloques=P+U if alta else U+P
        else:
            medio=balance(P[5:]+U[5:],-b-delta,b+delta)
            bloques=P[:5]+medio+U[:5] if alta else U[:5]+medio+P[:5]

        word=[(i,) for i in iz]
        for B in bloques:
            i=B[0]
            if i in R:
                assert B[1]==R[i]
                partes=[(i,B[1])]+[(j,) for j in B[2:]]
            else:
                partes=[(j,) for j in B]
            word.extend(reversed(partes) if alta else partes)
        word.extend((i,) for i in der)
        assert sorted(j for g in word for j in g)==t+q[:k]
        assert dict(g for g in word if len(g)==2)==R
        return word

    rows=[fila(k) for k in range(1,L)]
    inicial=[(i,) for g in rows[0] for i in g if i<0] if rows else [(i,) for i in t]
    rows.insert(0,inicial)
    def numerador(I,lines,N):
        p=Counter()
        inc=Counter()
        offset=N-masa(I)
        p[offset]+=1
        for g in lines:
            p[N-masa(g)]-=1
            inc.update(g)
        for j in I:
            p[N-v[j]]+=inc[j]-1
        p[N]-=sum(p.values())
        return p

    N=masa(v)
    P=numerador(t,list(combinations(t,2)),N)
    for k,word in enumerate(rows):
        ms=list(map(masa,word))
        cut=list(accumulate(ms,initial=0))
        if k:
            for x in old:
                assert cut[bisect_left(cut,x)]<=x+v[k-1]
                totales['ventanas']+=1
            for i,u in enumerate(word):
                if len(u)==2:
                    s=cut[i]
                    assert not any(s<o<s+masa(u)-v[k-1] for o in old)
                    totales['zonas']+=1
        old=cut
        for shift,sgn in ((N-cut[-1]-v[k],1),(N-cut[-1],-1)):
            P[shift]+=sgn
            P[shift+cut[-1]]+=sgn*(len(ms)-1)
            for u in ms:
                P[shift+cut[-1]-u]-=sgn
        totales['filas']+=1

    libres=set(combinations(sorted(v),2))
    lineas=[]
    for k,pares in enumerate(tab):
        for i,j in pares.items():
            tr=(j,i,k)
            lineas.append(tr)
            for g in combinations(tr,2):
                libres.remove(g)
    assert P==numerador(v,lineas+list(libres),N)
    totales['numeradores']+=1

for n in list(range(2,17))+[25,40,80]:
    for d in range(8):
        a=10*(1+d%3)
        e=0 if d==0 else a//10
        delta=0 if d==1 else a//10
        m=25*a
        w={-j:a+(e if j<=n//2 else 0) for j in range(1,n+1)}
        L=2*n+11
        w.update(enumerate(sorted(rng.choices(range(m,m+1+delta),k=L-1))+[1 if d%2 else 10000]))
        correcta(w,m,a,e,delta)
for k,c in sorted(totales.items()):
    print(k,c)
