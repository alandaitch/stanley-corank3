"""Pilas por rayos reales y comparación con el numerador de las rectas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random


def geometria(a,L):
    libres=set(combinations(range(len(a)),2))
    for r in L:
        assert len(r)>=3 and set(combinations(r,2))<=libres
        libres.difference_update(combinations(r,2))
    return list(L)+sorted(libres)


from control_centros_de_caminos import intercalar


def menor(z,t,modo):
    """z < lambda*t, sin aproximaciones."""
    if modo:return z**3 < 2*t*z*z+4*t*t*z+8*t**3
    return z*z < 2*t*z+4*t*t


def valido(a,r,modo):
    return all(not menor(a[r[i]],a[r[i-1]],modo) for i in range(2,len(r)))


def orden(a,L,hist,modo):
    assert a==sorted(a) and min(a)>0
    assert all(valido(a,r,modo) for r in L)
    rectas=geometria(a,L)
    m=len(a)
    P=[[] for _ in a]
    for r in rectas:
        for k in range(1,len(r)):P[r[k]].append(r[:k])
    def w(G):return sum(a[i] for i in G)
    def masa(p):return sum(map(w,p))
    def viejos(i):return [G for G in P[i] if w(G)>a[i-1]+1]
    def otros(i):return [G for G in viejos(i) if i-1 not in G]
    def cortes(p):return list(accumulate(map(w,p),initial=0))
    pila=[[],P[1]]
    for i in range(2,m):
        g=a[i-1]
        p=pila[-1]
        H=otros(i)
        G=next(G for G in P[i] if i-1 in G)
        def maximo(q):return max(map(w,q),default=0)
        if not H:
            V=sorted(P[i],key=w,reverse=True)
            if viejos(i):
                assert maximo(p)>=w(G)-g
                if w(p[0])!=maximo(p):V.reverse()
                hist['solo nuevo']+=1
            pila.append(V)
            continue
        A=viejos(i-1)
        inv=bool(A and w(p[0])==maximo(p))
        if inv:p=p[::-1]
        libres=p[:-len(A)] if A else p[:]
        fijos=p[len(libres):]
        assert set(fijos)==set(A)
        assert not A or w(fijos[-1])==maximo(p)
        if len(G)>1 and not A:
            libres.remove(G[:-1])
            fijos=[G[:-1]]
        if A or a[i]<=2*g:
            H.sort(key=w,reverse=True)
            assert all(len(J)==2 and menor(g,a[J[0]],modo) for J in H)
            izq=[(x,) for J in H for x in J]
            for x in izq:libres.remove(x)
            A1=izq+libres+fijos
            B1=H+[q for q in P[i] if q not in H and q!=G]+[G]
            hist['despliegue']+=1
        else:
            if not modo and i+1<m and viejos(i+1):return False
            hist['dos particiones']+=1
            pares=[]
            solos=[]
            lista=[]
            x={}
            for J in P[i]:
                if J==G:continue
                if len(J)==2 and menor(g,a[J[0]],modo):
                    pares.append(J)
                    for j in J:libres.remove((j,))
                    continue
                x[J]=(J[-1],) if menor(g,a[J[-1]],modo) else ()
                if x[J]:libres.remove(x[J])
                if J==x[J]:solos.append(J)
                else:lista.append(J)
            pos=[J[:-1] if x[J] else J for J in lista]
            pesos={t:a[t] for J in pos for t in J}
            T=intercalar(pesos,pos,libres)
            U=[lista[z-1] for z in T if z>0]
            V=[libres[-z-1] for z in T if z<0]
            def y(J):return w(J)-w(x[J])
            def critico(J):
                return J in H and not menor(2*g,g-y(J),modo)
            def revisar_orden():
                s=0
                it=iter(U)
                for z in T:
                    if z<0:s-=w(libres[-z-1])
                    else:s+=y(next(it))
                    assert 0<=s<=g
                assert s==0
            revisar_orden()
            frente=[]
            mayor=maximo(P[i])
            if modo and w(G)<mayor:
                if maximo(pares)==mayor:
                    q=max(pares,key=w)
                    pares.remove(q)
                    frente=[q]
                else:
                    E=max(U,key=w)
                    assert w(E)==mayor
                    j=U.index(E)
                    k=next((c for c in range(j) if critico(U[c])),j)
                    if k<j:
                        R=U[k]
                        if y(E)<y(R):
                            x[R],x[E]=x[E],x[R]
                            hist['conservar anclas']+=1
                        else:
                            hist['mover anclas']+=1
                        U[j],U[k]=U[k],U[j]
                        revisar_orden()
                    if k:hist['adelantar']+=1
                    U.insert(0,U.pop(k))
            def abrir(t):return [(q,) for J in t for q in J]
            A1=abrir(frente)
            e=0
            for J in U:
                while V and w(V[0])<=e:
                    e-=w(V[0])
                    A1.append(V.pop(0))
                if x[J]:A1.append(x[J])
                assert y(J)>0
                e+=y(J)
                if J in H:assert e<=g
            assert e==masa(V)
            A1+=V+solos+abrir(pares)+fijos
            B1=frente+U+solos+pares+[G]
        if modo:assert max(w(B1[0]),w(B1[-1]))==maximo(B1)
        pila[-1]=A1[::-1] if inv else A1
        pila.append(B1[::-1] if inv else B1)
    n=sum(a)
    h=Counter()
    for i in range(1,m):
        V=pila[i]
        assert sorted(V)==sorted(P[i])
        d=masa(V)
        assert d==sum(a[:i])
        if i>1:
            assert all(any(x<=y<=x+a[i-1] for y in cortes(V)[1:-1])
                       for x in cortes(pila[i-1])[1:-1])
        b=Counter({0:1,d:len(V)-1})
        for G in V:b[d-w(G)]-=1
        for j,q in b.items():
            h[n-d-a[i]+j]+=q
            h[n-d+j]-=q
    if modo:assert max(w(pila[-1][0]),w(pila[-1][-1]))==maximo(pila[-1])
    f=Counter({0:1})
    for G in rectas:f[n-w(G)]-=1
    for j,t in enumerate(a):f[n-t]+=sum(j in G for G in rectas)-1
    f[n]=-sum(f.values())
    assert f==h


    return True


def ejemplos():
    rng=Random(5743)
    for modo in (0,1):
        h=Counter()
        for _ in range(2600):
            m=rng.randrange(5,14)
            a=sorted(rng.randint(10,28)*4**rng.randint(0,4) for _ in range(m))
            candidatos=[]
            for k in range(3,min(7,m)):
                for r in combinations(range(m),k):
                    if valido(a,r,modo):candidatos.append(r)
            rng.shuffle(candidatos)
            candidatos.sort(key=len,reverse=True)
            L=[]
            for r in candidatos:
                if all(len(set(r)&set(t))<2 for t in L):L.append(r)
            cuenta=Counter()
            if orden(a,L,cuenta,modo):
                h.update(cuenta)
                h['pilas']+=1
            else:
                assert not modo
                h['excluidas']+=1
        print('modo',modo,sorted(h.items()))

    # Dos particiones en parejas sobre letras con pesos próximos.
    # Las anclas de cada rayo grande pesan entre 360 y 400.
    h=Counter()
    for _ in range(900):
        k=rng.randrange(3,10)
        t=list(range(2*k))
        rng.shuffle(t)
        v=[rng.randint(92,104) for j in t]
        g=3*k
        b=g+1
        a=v+[rng.randint(max(360,(368*max(v[2*j:2*j+2])+99)//100),400)
             for j in range(k)]+[400,1600,6400]
        for j in range(k):
            assert not menor(a[2*k+j],max(v[2*j:2*j+2]),1)
        L=[[t[2*j],t[2*j+1],g] for j in range(k)
           if t[2*j]//2!=t[2*j+1]//2]
        grupos=[[2*j,2*j+1,2*k+j,b] for j in range(k)]
        max(grupos,key=lambda q:sum(a[j] for j in q)).append(b+1)
        L+=grupos
        rng.shuffle(L)
        ind=sorted(range(len(a)),key=lambda j:a[j])
        R=[tuple(sorted(ind.index(j) for j in r)) for r in L]
        assert orden(sorted(a),R,h,1)
        h['pilas']+=1
    print('ciclos y caminos', sorted(h.items()))
    assert h['conservar anclas'] and h['mover anclas']


if __name__=='__main__':
    assert __debug__
    ejemplos()
