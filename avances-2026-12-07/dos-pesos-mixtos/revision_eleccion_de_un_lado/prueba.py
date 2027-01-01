"""Revisión independiente de Elección de un lado de cada caja."""
from itertools import product, combinations
from collections import Counter

def partes(X):
    return [k for k in range(X+1) if k & X == k]

def subconj(A,B):
    return A & B == A

def puntos(X):
    return [i for i in range(X.bit_length()) if X>>i&1]

def geometria(m,largas):
    E=(1<<m)-1
    L=[sum(1<<i for i in t) for t in largas]
    assert all((x&y).bit_count()<=1 for x,y in combinations(L,2))
    L += [x for x in partes(E) if x.bit_count()==2 and not any(subconj(x,y) for y in L)]
    return E,L

def reparto(E,L):
    # Resolución como cubrimiento exacto, sin pedir árbol.
    conjuntos=partes(E)
    generar={X for X in conjuntos if not any(subconj(X,l) for l in L)}
    def opciones(X):
        for A in partes(X):
            if not A or not(A&(X&-X)):continue
            Y=X^A
            for B in partes(Y):
                if B==Y or not(B&(Y&-Y)):continue
                C=Y^B
                cubierto={Z for Z in partes(X) if Z&A and Z&B and Z&C}
                if cubierto<=generar:
                    yield (A,B,C),cubierto
    orden=sorted(generar,key=lambda X:(X.bit_count(),X),reverse=True)
    opciones_por_union={X:sorted(opciones(X),key=lambda p:(-len(p[1]),p[0])) for X in orden}
    def exacto(faltan):
        if not faltan:return ()
        X=next(Y for Y in orden if Y in faltan)
        # Toda unión mayor ya está cubierta. La terna que reciba X tiene unión X.
        for lados,cubierto in opciones_por_union[X]:
            if not cubierto<=faltan:continue
            cola=exacto(faltan-cubierto)
            if cola is not None:return (lados,)+cola
    cajas=exacto(generar)
    assert len(cajas)==1-E.bit_count()+sum(l.bit_count()-1 for l in L)
    for X in conjuntos:
        assert sum(subconj(X,a|b|c) and bool(X&a) and bool(X&b) and bool(X&c)
                   for a,b,c in cajas)==int(X in generar)
    return cajas

def deteccion(E,L,cajas,n):
    # n = 4 identifica el grupo de Klein con la suma xor.
    def sumar(a,b):
        return a^b if n==4 else (a+b)%n
    N=E.bit_length()
    numero=activas=0
    for g in product(range(n),repeat=N):
        numero+=1
        S=sum((a!=0)<<i for i,a in enumerate(g))
        sub=[l&S for l in L if (l&S).bit_count()>=2]
        valores=[0]*(E+1)
        for x in range(1,E+1):
            i=(x&-x).bit_length()-1
            valores[x]=sumar(valores[x^(1<<i)],g[i])
        a=0;izq=[0]*n
        for lados in cajas:
            if all(valores[k] for k in lados): a+=1
            pol=[1]+[0]*(n-1)
            for k in lados:
                sig=[-v for v in pol]
                for i,x in enumerate(pol):
                    sig[sumar(i,valores[k])]+=x
                pol=sig
            for i,x in enumerate(pol):izq[i]+=x
        assert (a>0)==(not any(subconj(S,l) for l in L))
        activas+=a
        if a:
            T=1-S.bit_count()+sum(l.bit_count()-1 for l in sub)
            der=[0]*n
            der[valores[S]]+=1
            for l in sub:der[valores[l]]-=1
            for p in puntos(S):der[g[p]]+=sum((l>>p)&1 for l in sub)-1
            der[0]-=T
            assert izq==der
            assert -der[0]==T+sum(valores[l]==0 for l in sub)-(valores[S]==0)
            assert 0<=-der[0]<=4*a
            if n==2:assert -der[0]==4*a
    return numero,activas

def base_Z(E,D):
    # Base triangular por combinaciones de Bézout en cada pivote.
    def bezout(a,b):
        if b==0:return abs(a),1 if a>0 else -1,0
        g,u,v=bezout(b,a%b)
        return g,v,u-(a//b)*v
    n=E.bit_length()
    filas=[[x>>i&1 for i in range(n)] for x in set(D)]
    r=0;B=[]
    for p in range(n):
        j=next((j for j in range(r,len(filas)) if filas[j][p]),None)
        if j is None:continue
        filas[r],filas[j]=filas[j],filas[r]
        for j in range(r+1,len(filas)):
            a,b=filas[r][p],filas[j][p]
            if b==0:continue
            g,u,v=bezout(a,b)
            assert u*a+v*b==g
            x,y=filas[r],filas[j]
            filas[r]=[u*s+v*t for s,t in zip(x,y)]
            filas[j]=[(a*t-b*s)//g for s,t in zip(x,y)]
        B.append((p,filas[r]))
        r+=1
    assert not any(any(f) for f in filas[r:])
    def pertenece(i):
        x=[int(i==j) for j in range(n)]
        for p,f in B:
            if x[p]%f[p]:return False
            y=x[p]//f[p]
            x=[a-y*b for a,b in zip(x,f)]
        return not any(x)
    return len(B),sum((not pertenece(i))<<i for i in range(n))

def rango_p(E,D,p):
    b={}
    for x in set(D):
        v=[x>>i&1 for i in range(E.bit_length())]
        for i,a in enumerate(v):
            if not a:continue
            if i in b:
                v[:]=[(u-a*w)%p for u,w in zip(v,b[i])]
            else:
                b[i]=[(u*pow(a,-1,p))%p for u in v]
                break
    return len(b)

def elecciones(E,L,cajas):
    minimo=E.bit_count()-max(l.bit_count() for l in L)
    alcanzadas=set()
    h=Counter()
    for D in product(*cajas):
        union=0
        for d in D:union|=d
        r,S=base_Z(E,D)
        assert any(subconj(S,l) for l in L)
        for l in L:
            if not(union&l):assert S==l and r==E.bit_count()-l.bit_count()
            if not(union&l):alcanzadas.add(l)
        for p in (2,3,5):
            s=rango_p(E,D,p)
            assert minimo<=s<=r
            if s==minimo:assert (E^union) in L and r==minimo and S==E^union
        h[r]+=1
    assert min(h)==minimo and alcanzadas==set(L)
    return h

def ejemplo(m,lineas):
    E,L=geometria(m,lineas)
    C=reparto(E,L)
    h=elecciones(E,L,C)
    N=A=0
    for g in (2,3,4):
        n,a=deteccion(E,L,C,g)
        N+=n;A+=a
    print('m',m,'K',max(l.bit_count() for l in L),'cajas',len(C),
          'asignaciones',N,'activas acumuladas',A,'rangos',sorted(h.items()))
    return N,sum(h.values())

fano=sorted(set(tuple(sorted((i-1,j-1,(i^j)-1))) for i,j in combinations(range(1,8),2)))
datos=[(5,[]),(6,[(0,1,2),(0,3,4),(1,3,5)]),(6,[range(5)]),(7,fano)]
resultados=[ejemplo(m,L) for m,L in datos]
print('Asignaciones y elecciones',tuple(map(sum,zip(*resultados))))


# Observación de rango arbitrario. Se contrasta la suma directa con
# la eliminación de un punto y la reducción de clases por paridad.
def rg(V):
    piv={}
    for x in V:
        while x:
            k=x.bit_length()
            if k not in piv:
                piv[k]=x
                break
            x^=piv[k]
    return len(piv)

def valor(V):
    q=rg(V)
    return sum((-2)**(j-q) for j in range(q,len(V)+1) for X in combinations(V,j)
               if rg(X)==q)

def paridad():
    casos=tipos=0
    for q in range(2,8):
        base=[1<<i for i in range(q)]
        for t in range(1,6):
            V=base+[x for x in range(1,1<<q) if x not in base][:t]
            if len(V)!=q+t:continue
            f=valor(V)
            assert f>0
            for x in V:
                D=[y for y in V if x!=y]
                if rg(D)<q:continue
                y=valor(D)
                C=Counter(min(v,v^x) for v in D)
                R=[v for v,n in C.items() if n%2]
                z=valor(R) if rg(R)==q-1 else 0
                assert f==y+z and y>0 and z>=0
                tipos+=1
            casos+=1
    print('Observación de paridad, geometrías',casos,'eliminaciones',tipos)
paridad()
