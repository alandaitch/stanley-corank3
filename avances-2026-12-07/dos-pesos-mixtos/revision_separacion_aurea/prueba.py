"""Pilas por separación superior y orden de saldos mediante búsqueda exacta."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations
from random import Random


def razon(z,y,aurea):
    # z >= lambda*y, con comparación exacta sin aproximación decimal.
    if aurea:
        return z>=y and (z-y)**2>=5*y*y
    return z**3>=2*y*z*z+4*y*y*z+8*y**3


def capacidad(g,aurea):
    if aurea:
        return g
    # 2/lambda + 4/lambda^2 = lambda/2 - 1
    a,b=0,g
    while b>a+1:
        u=(a+b)//2
        if razon(2*(u+g),g,False):
            b=u
        else:
            a=u
    return a


def orden(P,g):
    # Enumeración de prefijos de la permutación por subconjuntos.
    # No usa el lema de los caminos.
    @lru_cache(None)
    def dfs(S):
        if not S:
            return ()
        t=-sum(P[i] for i in S)
        for i in S:
            if 0<=t+P[i]<=g:
                r=dfs(tuple(j for j in S if j!=i))
                if r is not None:
                    return (i,)+r
    assert not sum(P)
    respuesta=dfs(tuple(range(len(P))))
    assert respuesta is not None
    return respuesta


def ubicaciones(pesos,largas,grande):
    n=len(pesos)
    assert n>=3 and sorted(pesos)==pesos and min(pesos)>0
    ordinarias=set(combinations(range(n),2))
    for L in largas:
        assert 3<=len(L)<n and tuple(sorted(set(L)))==L
        for x,y,z in combinations(L,3):
            assert grande(pesos[z],pesos[y])
        for p in combinations(L,2):
            ordinarias.remove(p)
    lineas=sorted(ordinarias)+largas
    filas=[[] for _ in pesos]
    for L in lineas:
        for j,i in enumerate(L[1:],1):
            filas[i].append(L[:j])
    return lineas,filas


def series(pesos,lineas,F):
    n=sum(pesos)
    # Soportes no generadores por punto o por su única recta.
    D=Counter({0:1,n:len(pesos)-1})
    D.subtract(n-x for x in pesos)
    for L in lineas:
        D[n-sum(pesos[i] for i in L)]-=1
        D.update(n-pesos[i] for i in L)
        D[n]-=len(L)-1
    # Cajas de cada fila divididas en franjas entre cortes.
    H=Counter()
    for f,w in zip(F[1:],pesos[1:]):
        M=sum(pesos[j] for R in f for j in R)
        K=n-M-w
        x=0
        for R in f[:-1]:
            X=x+sum(pesos[j] for j in R)
            for t,s in ((K+x,1),(K+X,-1)):
                H[t]+=s
                H[t+w]-=s
                H[t+M-X]-=s
                H[t+w+M-X]+=s
            x=X
    assert H==D


def ensayo(pesos,largas,aurea):
    def grande(x,y):
        return razon(x,y,aurea)
    lineas,F=ubicaciones(pesos,largas,grande)
    n=len(F)
    tot=Counter()
    def m(R):
        return sum(pesos[j] for j in R)
    def extra(i):
        return i<n and any(i-1 not in R and m(R)>pesos[i-1]+1 for R in F[i])
    def heredado(i):
        return next(R for R in F[i] if i-1 in R)
    def pesado(i):
        return any(m(R)>pesos[i-1]+1 for R in F[i])
    def verifica():
        for i in range(1,n):
            assert sorted(v for r in F[i] for v in r)==list(range(i))
            if i>1:
                L=tuple(accumulate(map(m,F[i])))
                for c in tuple(accumulate(map(m,F[i-1])))[:-1]:
                    assert any(c<=d<=c+pesos[i-1] for d in L[:-1])
    for i in range(2,n):
        if extra(i) and not pesado(i-1) and pesos[i]>2*pesos[i-1]:
            if aurea and i+1<n and m(heredado(i+1))>pesos[i]+1:
                return Counter(omitidas=1)
    for i in range(2,n):
        g=pesos[i-1]
        h=pesos[i-2]
        A,B=F[i-1],F[i]
        U=heredado(i)
        D=U[:-1]
        if D:
            assert D in A
        H=sorted([R for R in B if R!=U and m(R)>g+1],key=m,reverse=True)
        for R in B:
            x=pesos[max(R)]
            assert m(R)<=2*x
            if len(R)>2:
                assert grande(2*x,m(R)-x)
        if not H:
            if m(U)>g+1:
                # Se exige un máximo en el extremo para el paso de llegada.
                assert not extra(i+1)
                assert max(map(m,A))==m(A[0])
                F[i]=[U]+sorted(R for R in B if R!=U)
                tot['herencia']+=1
            else:
                F[i]=sorted(B,key=m,reverse=True)
                tot['libre']+=1
            continue
        for R in H:
            assert 2*pesos[max(R)]>g and (max(R),) in A
        if pesado(i-1) or pesos[i]<=2*g:
            if pesado(i-1):
                assert grande(2*g,h)
                tot['vieja pesada']+=1
            if extra(i+1):
                assert pesos[i]<2*g and not D
                tot['siguiente con otros']+=1
            assert all(len(R)==2 and not grande(g,min(pesos[v] for v in R)) for R in H)
            # La parte libre de A se lee desde la izquierda.
            if pesado(i-1):
                assert m(A[0])==max(map(m,A))
                for W in F[:i]:
                    W.reverse()
            V=[(j,) for R in H for j in reversed(R)]
            assert all(v in A and m(v)<=h+1 for v in V)
            T=[v for v in A if v not in V]
            if D and not pesado(i-1):
                T.remove(D)
                T.append(D)
            if D:
                assert m(T[-1])>=m(D)
            F[i-1]=V+T
            F[i]=H+[R for R in B if R not in H and R!=U]+[U]
            if m(U)>m(H[0]):
                for W in F[:i+1]:
                    W.reverse()
            continue
        tot['con saldos']+=1
        X=[]
        Y=[]
        J=[]
        T=[v for v in A if v!=D]
        for R in sorted(B):
            if R==U:
                continue
            L=[v for v in R if not grande(g,pesos[v])]
            if len(L)==2:
                assert len(R)==2
                Y.append(R)
                for j in reversed(R):
                    X.append((j,))
                    T.remove((j,))
                tot['pareja alta']+=1
            else:
                assert len(L)<=1
                if L:
                    T.remove(tuple(L))
                Q=tuple(v for v in R if v not in L)
                J.append((R,L,Q))
                if m(R)>g+1 and len(R)>=3:
                    tot['pesado largo']+=1
        assert sorted(v for r in T for v in r)==sorted(v for _,_,q in J for v in q)
        for V in T+[q for _,_,q in J]:
            if len(V)>=3:
                x=m(V)-pesos[max(V)]
                # lambda^2*x <= 2g. Se usa la igualdad cúbica
                # lambda^2=2lambda+4+8/lambda para el segundo caso.
                if aurea:
                    assert 2*g>=6*x and (2*g-6*x)**2>=20*x*x
                else:
                    # La raíz positiva de r^3-12r^2-16r-64 es lambda^2.
                    q=2*g
                    assert q**3>=12*q*q*x+16*q*x*x+64*x**3
                tot['residuo largo']+=1
            assert all(grande(g,pesos[j]) for j in V)
        puros=[(R,tuple(L)) for R,L,Q in J if not Q]
        J=[(R,L,Q) for R,L,Q in J if Q]
        pagos=[m(q) for _,_,q in J]+[-m(r) for r in T]
        guia=orden(pagos,capacidad(g,aurea))
        pos=[(J[j][0],tuple(J[j][1])) for j in guia if j<len(J)]
        neg=[T[j-len(J)] for j in guia if j>=len(J)]
        # Ordenamos los positivos y comprobamos las correcciones por
        # ventana real, sin reconstruir el orden del lema de los caminos.
        E=max(B,key=m)
        antesX,antesY=X,Y
        X,Y=[],[]
        despuesX,despuesY=[],[]
        if not aurea and E!=U:
            if E in antesY:
                z=antesY.index(E)
                antesY[0],antesY[z]=antesY[z],antesY[0]
                antesX=[(v,) for R in antesY for v in reversed(R)]
                tot['máximo desplegado']+=1
            else:
                despuesX,despuesY=antesX,antesY
                antesX,antesY=[],[]
                e=next(z for z,(R,L) in enumerate(pos) if R==E)
                p=next((z for z,(R,L) in enumerate(pos) if m(R)>g+1
                        and grande(2*g,g-m(R)+m(L))),len(pos))
                if e>p:
                    P,L=pos[p]
                    R,V=pos[e]
                    assert len(P)>=3 and len(L)==len(V)==1
                    if m(E)-m(V)>=m(P)-m(L):
                        pos[p],pos[e]=pos[e],pos[p]
                        tot['cambio con ancla']+=1
                    else:
                        pos[p],pos[e]=(E,L),(P,V)
                        tot['cambio sin ancla']+=1
                    e=p
                else:
                    tot['máximo temprano']+=1
                pos.insert(0,pos.pop(e))
        X.extend(antesX)
        Y.extend(antesY)
        sal=0
        for R,L in pos:
            while neg and m(neg[0])<=sal:
                r=neg.pop(0)
                X.append(r)
                sal-=m(r)
            if m(R)>g+1:
                assert len(L)==1 and sal+m(R)-m(L)<=g
            if L:
                X.append(L)
            Y.append(R)
            sal+=m(R)-m(L)
            assert sal>=0
        assert sal==sum(map(m,neg))
        X+=neg+[L for R,L in puros]+despuesX
        Y+=[R for R,L in puros]+despuesY
        if D:
            X.append(D)
            tot['con reserva']+=1
        F[i-1]=X
        F[i]=Y+[U]
        if not aurea:
            if E==U:
                for W in F[:i+1]:
                    W.reverse()
            assert m(F[i][0])==m(E)
    verifica()
    series(pesos,lineas,F)
    tot['series']+=1
    if any(len(L)>=4 for L in largas):
        tot['recta larga']+=1
    return tot


def aleatoria(rng,aurea):
    n=rng.randrange(5,14)
    pesos=sorted(rng.choices((1,2,3,4,6,7,9,10,13,16,22,24,30,36,45,52,76,99,134),k=n))
    libres=set(combinations(range(n),2))
    L=[]
    for _ in range(40):
        k=rng.randrange(3,min(7,n))
        p=tuple(sorted(rng.sample(range(n),k)))
        if not all(razon(pesos[p[i]],pesos[p[i-1]],aurea) for i in range(2,k)):
            continue
        pares=set(combinations(p,2))
        if pares<=libres:
            L.append(p)
            libres-=pares
    return ensayo(pesos,L,aurea)


def main():
    rng=Random(625)
    for aurea in (True,False):
        total=Counter()
        for _ in range(2400):
            total.update(aleatoria(rng,aurea))
        print('2400 muestras',aurea,sorted(total.items()))
    for v,L in (
      ([510,520,950,1000,1700,3300],[(0,1,4),(2,3,5)]),
      ([291,291,308,308,550,560,1000,3400],[(0,1,6,7),(2,3,6),(4,5,7)]),
      ([250,250,270,270,290,290,939,939,1000,1000,3300],
       [(0,4,9),(1,5,9),(2,3,9),(0,1,8,10),(2,4,6,10),(3,5,7,10)])):
        print('separación áurea',v,sorted(ensayo(v,L,True).items()))
    for v in ([1000,2060,2200,2400,2650,9760,10000,10000,37000],
              [1000,2140,2270,2500,2500,9300,9600,10000,37000]):
        L=[(1,2,7),(3,4,7),(1,4,5,8),(2,3,6,8)]
        # La recta que contiene al máximo sobrevive en el paso final.
        v.append(140000)
        L[-1]+= (9,)
        tot=ensayo(v,L,False)
        assert tot['cambio con ancla']+tot['cambio sin ancla']==1
        assert tot['herencia']>0
        print('cambio',v,sorted(tot.items()))


if __name__=='__main__':
    main()
