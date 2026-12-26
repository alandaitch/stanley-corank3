"""Comprobación de intervalos, cláusulas, movimientos, ventanas y serie."""
from collections import Counter
from itertools import accumulate,combinations,permutations,product
from random import Random

rng=Random(3412)


def cortes(P):
    return list(accumulate(map(sum,P),initial=0))


def ventana(P,Q,b):
    D=cortes(Q)
    return all(any(x<=z<=x+b for z in D) for x in cortes(P))


def directo(U,V,b):
    return ventana(U,V,b)


def inverso(U,V,b):
    return ventana(U[::-1],V[::-1],b)


def dos_colores(W,pares):
    B,C=max(W),min(W)
    b,c=W.count(B),W.count(C)
    s=sum(u!=v for u,v in pares)
    h=(min(b,c)-1)//2
    t=min(h,s//2)
    especial={
        (1,1):('BC','X'),
        (1,2):('BS','XC'),
        (2,1):('LC','BX'),
        (2,2):('LS','BXC','XX'),
        (3,2):('LBS','LXC','BXX'),
        (2,3):('LSC','BXS','XXC')}
    p,q=b-2*h,c-2*h
    f=abs(b-c)//2
    fijos=('L' if b>c else 'S')*f
    p-=2*fijos.count('L')
    q-=2*fijos.count('S')
    P='XX'*t+'LS'*(h-t)+fijos+especial[p,q][s-2*t]
    bloques={'L':(B,B),'S':(C,C),'X':(B,C),'B':(B,),'C':(C,)}
    salida=[]
    inventario=Counter(tuple(sorted(a)) for a in pares)
    for letra in P:
        bloque=bloques[letra]
        par=tuple(sorted(bloque))
        if inventario[par]:
            inventario[par]-=1
            salida.append(bloque)
        else:
            salida.extend((z,) for z in bloque)
    assert not +inventario
    assert sorted(z for a in salida for z in a)==sorted(W)
    return salida


def palabras(Q,B,T,R):
    P={}
    D={}
    for j,(l,r,a,b) in enumerate(R):
        W=Q[l:r]
        sol=[]
        mixtas=[]
        for k in range(a,b):
            e=[(Q[x],Q[y]) for x,y in T[k] if l<=x<r]
            mixtas.append(sum(u!=v for u,v in e))
            if len(set(W))==2:
                sol.append(dos_colores(W,e))
            else:
                libres=list(W)
                for u,v in e:
                    libres.remove(u)
                    libres.remove(v)
                sol.append(e+[(z,) for z in libres])
        if len(set(W))>2:
            assert b<=a+2
            if b==a+2:
                U,V=sol
                sol=next((u,v) for u in permutations(U) for v in permutations(V)
                         if directo(u,v,B[a]))
        for k,S in enumerate(sol,a):
            P[j,k]=list(S)
            if k>a:
                t=k-a
                signo=(1 if len(set(W))>2 else
                       (mixtas[t-1]>mixtas[t])-(mixtas[t-1]<mixtas[t]))
                A=P[j,k-1]
                ok=(directo(A,S,B[k-1]),inverso(A,S,B[k-1]))
                assert (signo==-1 or ok[0]) and (signo==1 or ok[1])
                D[j,k-1]=(signo,0 if all(ok) else signo)
    return P,D


def restringir(Q,B,R,D,modo,relajar):
    n,m=len(Q),len(B)
    posicion=[]
    clausulas=set()
    for k,w in enumerate(B[:-1]):
        # k es el índice de la transición entre las filas k y k+1.
        if modo==0:
            hasta=m-1
        elif modo==1:
            hasta=k+1 if min(B[k:-1])==w else m-1
        else:
            hasta=min(m-1,2+max((i for i in range(k+1,m-1) if B[i]<w),default=k-1))
        libres=set(range(n+1))
        for l,r,a,b in R:
            if a<=hasta and b>k+1:
                libres.difference_update(range(l+1,r))
        assert 0 in libres and n in libres
        extremos=[]
        for j,(l,r,a,b) in enumerate(R):
            if a<=k<b-1 and (sg:=D[j,k][relajar]):
                extremos.append((l,r,j,int(sg<0)))
        posicion.append((sorted(libres),extremos))
        for (l,r,j,f),(u,v,i,g) in permutations(extremos,2):
            if not any(r<=x<=u for x in libres):
                clausulas.add((j,f,i,1-g))
    # Cierre por transitividad de las implicaciones.
    N=2*len(R)
    M=[1<<j for j in range(N)]
    for j,f,i,g in clausulas:
        x,y=2*j+f,2*i+g
        M[x]|=1<<(y^1)
        M[y]|=1<<(x^1)
    for i in range(N):
        for j in range(N):
            if M[j]>>i&1:
                M[j]|=M[i]
    sat=all(not(M[i]>>(i+1)&1 and M[i+1]>>i&1) for i in range(0,N,2))
    soluciones=[]
    for z in product((0,1),repeat=len(R)):
        X=[[x for x in libres if all((x>=r if z[j]==f else x<=l)
             for l,r,j,f in extremos)] for libres,extremos in posicion]
        assert all(X)==all((z[j],z[i])!=(f,g) for j,f,i,g in clausulas)
        if all(X):
            soluciones.append((z,X))
    assert sat==bool(soluciones)
    return soluciones


def genera(Q,B,R,P,z,H):
    # H lleva el hueco elegido para cada letra nueva.
    n,m=len(Q),len(B)
    huecos=[[] for _ in range(n+1)]
    filas=[]
    mueve=0
    for k in range(m):
        if k:
            huecos[H[k-1]].append(k-1)
        piezas={}
        for j,(l,r,a,b) in enumerate(R):
            if a-1<=k<b:
                if k==a-1:
                    for d in range(l+1,r):
                        for i in huecos[d]:
                            assert k>0 and B[i]<=min(B[k-1:-1])
                            mueve+=1
                        huecos[l].extend(huecos[d])
                        huecos[d]=[]
                assert not any(huecos[l+1:r])
                F=P[j,max(k,a)][::1-2*z[j]]
                piezas[l]=(r,F if k>=a else [(w,) for par in F for w in par])
        X=[]
        d=0
        while True:
            X.extend((B[j],) for j in huecos[d])
            if d==n:
                break
            d,A=piezas.get(d,(d+1,[(Q[d],)]))
            X.extend(A)
        assert sorted(y for f in X for y in f)==sorted(Q+B[:k])
        if k:
            assert ventana(filas[-1],X,B[k-1])
        filas.append(X)
    # Ingreso inicial por expansión menos una letra máxima.
    E=[y for f in filas[0] for y in f]
    E.remove(max(Q))
    assert ventana([(v,) for v in E],filas[0],max(Q))
    A=sorted(Q)
    entrada=[[(v,) for v in A[:i]] for i in range(n-1)]+[[(v,) for v in E]]
    for i in range(n-1):
        assert ventana(entrada[i],entrada[i+1],A[i])
    return entrada+filas,A+B,mueve


def ideal(Q,B,T,filas,W):
    N=sum(W)
    # Sitios y alturas de la unión de cajas en cada (x,y).
    H=[[0]*N for _ in range(N)]
    h=N
    for U,w in zip(filas,W):
        M=sum(map(sum,U))
        for c in cortes(U)[1:-1]:
            H[c-1][M-c-1]=h
        h-=w
    F=Counter()
    for x in reversed(range(N-1)):
        for y in reversed(range(N-1)):
            H[x][y]=max(H[x][y],H[x+1][y],H[x][y+1])
            F[x+y]+=1
            F[x+y+H[x][y]]-=1
    # Numerador de la serie. El complemento de los soportes generadores
    # se calcula directamente con las ternas reales y todos los pares.
    G=Counter({0:1})
    for A in ((),*((w,) for w in W),*combinations(W,2),
              *((Q[x],Q[y],B[k]) for k,Tk in enumerate(T) for x,y in Tk)):
        for t in range(len(A)+1):
            for U in combinations(A,t):
                G[N-sum(A)+sum(U)]-=(-1)**t
    for _ in range(2):
        F.subtract({k+1:u for k,u in F.items()})
    assert F==G


def caso(Q,B,T,R,fuerte=False):
    usados=set()
    for k,A in enumerate(T):
        assert len({x for p in A for x in p})==2*len(A)
        for x,y in A:
            assert x<y and (x,y) not in usados
            usados.add((x,y))
            assert sum(l<=x<y<r and a<=k<b for l,r,a,b in R)==1
    P,D=palabras(Q,B,T,R)
    cuenta=Counter()
    for relajar in range(2):
        for modo in range(3):
            S=restringir(Q,B,R,D,modo,relajar)
            cuenta['sí'+str(relajar)+str(modo)]=bool(S)
            if modo:
                assert len(S)>=anterior
            anterior=len(S)
            if not S:
                continue
            candidatos=S if fuerte else [rng.choice(S)]
            for t,(z,X) in enumerate(candidatos):
                if fuerte and len(Q)<=7:
                    listas=product(*X)
                else:
                    listas=[[rng.choice(v) for v in X]]
                for u,H in enumerate(listas):
                    filas,W,mu=genera(Q,B,R,P,z,H)
                    cuenta['listas']+=1
                    cuenta['movimientos']+=mu
                    if t==u==0 and modo==2 and relajar:
                        ideal(Q,B,T,filas,W)
                        cuenta['series']+=1
    return cuenta


def azar():
    n=rng.randrange(4,13)
    m=rng.randrange(3,9)
    Q=[rng.choice([4,3] if rng.randrange(2) else [4,3,2,1]) for _ in range(n)]
    B=[rng.choice([4,4,5,6,9]) for _ in range(m-1)]+[rng.randrange(1,8)]
    T=[[] for _ in B]
    R=[]
    for _ in range(24):
        l=rng.randrange(n-1)
        r=rng.randrange(l+2,min(n,l+6)+1)
        a=rng.randrange(m)
        b=rng.randrange(a+1,min(m,a+(2 if len(set(Q[l:r]))>2 else 4))+1)
        if all(r<=i or j<=l or b<k or u<a for i,j,k,u in R):
            R.append((l,r,a,b))
            if len(R)==5:
                break
    usados=set()
    for l,r,a,b in R:
        for k in range(a,b):
            L=list(range(l,r))
            rng.shuffle(L)
            for x,y in zip(L[::2],L[1::2]):
                p=tuple(sorted((x,y)))
                if p not in usados and rng.randrange(4):
                    T[k].append(p)
                    usados.add(p)
    return caso(Q,B,T,R)


def ejemplo(B):
    Q=[8,8,5,5,9,9,6]
    T=[[(0,2),(1,3),(4,6)],[(0,3),(4,5)],[(0,1),(2,3),(5,6)],[],[(1,4)]]
    R=[(0,4,0,3),(4,7,0,3),(0,7,4,5)]
    if len(B)==6:
        T.insert(4,[])
        R[-1]=(0,7,5,6)
    S=caso(Q,B,T,R,True)
    assert not S['sí00']
    if len(B)==6:
        assert not S['sí01'] and S['sí02']
    print('ejemplo',B,sorted(S.items()))


if __name__=='__main__':
    ejemplo([9,9,9,9,9])
    ejemplo([12,11,10,15,17,19])
    ejemplo([10,9,12,11,1])
    ejemplo([15,12,10,9,1])
    S=Counter()
    for _ in range(600):
        S.update(azar())
    print('600 ensayos',sorted(S.items()))
