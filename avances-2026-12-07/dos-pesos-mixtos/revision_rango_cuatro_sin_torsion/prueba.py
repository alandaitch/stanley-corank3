"""Sustituciones en el anillo de grupo y elecciones en repartos."""
from itertools import combinations,product
from collections import Counter

def indices(X):
    return [i for i in range(X.bit_length()) if X>>i&1]

def partes(X):
    return [j for j in range(X+1) if not j&~X]

def rango(V):
    # Eliminación sobre Q sin dividir.
    piv={}
    for w in V:
        for i in range(len(w)):
            d=w[i]
            if not d:continue
            if i not in piv:
                piv[i]=w
                break
            u=piv[i]
            w=[x*u[i]-y*d for x,y in zip(w,u)]
    return len(piv)

def coef(E,genera):
    # Transformación de las funciones indicadoras al cambiar Y-1 por Y.
    tab={D:int(genera(D)) for D in partes(E)}
    for i in indices(E):
        for D in partes(E^(1<<i)):
            tab[D]-=tab[D+(1<<i)]
    return [(D,k) for D,k in tab.items() if k]

def identidad(E,r):
    # (1), como igualdad de polinomios antes de las sustituciones.
    casos=0
    for f in indices(E):
        p=1<<f
        for S in partes(E^p):
            if r[S]!=4:continue
            izq=Counter(dict(coef(S,lambda D:r[D|p]==4)))
            izq.subtract(dict(coef(S,lambda D:r[D]==4)))
            for H in partes(S):
                if r[H]!=3 or r[H|p]!=4:continue
                if all(r[H|(1<<j)]==4 for j in indices(S^H)):
                    izq.subtract(dict(coef(H,lambda D:r[D]==3)))
            assert not any(izq.values())
            casos+=1
    return casos

def sustituciones(E,r,ejemplo):
    pol=coef(E,lambda D:r[D]==r[E])
    validas=excepciones=aciertos=0
    for F in partes(E):
        for t in (2,3,4,-4): # -4 para el grupo de Klein
            for a in product(range(abs(t)),repeat=(E^F).bit_count()):
                g=dict(zip(indices(E^F),a))
                S=sum(1<<i for i,k in g.items() if k)
                suma=[0]*(E+1)
                for D in partes(E^F)[1:]:
                    b=D&-D
                    x=suma[D-b]; y=g[b.bit_length()-1]
                    suma[D]=x^y if t<0 else (x+y)%t
                R={}
                for D,k in pol:
                    z=(D&F,suma[D&~F])
                    R[z]=R.get(z,0)+k
                cero=not any(R.values())
                if r[F|S]<r[E]:
                    assert cero
                elif cero:
                    assert (t==-4 and r[E]-F.bit_count()>=3) or (r[E]==4 and not F)
                    excepciones+=1
                if ejemplo and F==1 and t==-4 and a==(1,1,2,2,3,3):
                    assert cero and r[S]==4
                    aciertos+=1
                validas+=1
    assert aciertos==int(ejemplo)
    return validas,excepciones

def reparto(E,r):
    # Particionar por presencia del primer punto. Al contraerlo se
    # reúnen clases paralelas y se las trata como bloques indivisibles.
    def filas(grupos,C):
        if not grupos:return [()]
        p,*resto=grupos
        A=sum(grupos)
        assert r[C|p]==r[C]+1
        R=filas(resto,C) if r[C|(A^p)]==r[C|A] else []
        H=[]
        for g in resto:
            for i,h in enumerate(H):
                if r[C|p|h|g]==r[C]+2:
                    H[i]|=g
                    break
            else:H.append(g)
        return R+[(p,)+u for u in filas(H,C|p)]
    U=filas([1<<i for i in indices(E)],0)
    for D in partes(E):
        assert sum(not D&~sum(row) and all(D&x for x in row)
                   for row in U)==int(r[D]==r[E])
    return U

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

def integrales(E,r):
    U=reparto(E,r)
    nh=nt=0
    for F in partes(E):
        if r[F]!=3 or not all(r[F|(1<<i)]==4 for i in indices(E^F)):continue
        nh+=1
        # Conjuntos distintos de indicadores resultantes.
        estados={frozenset()}
        for row in U:
            estados={S|{d} for S in estados for d in row if not F&d}
        assert estados
        for S in estados:
            q,Y=base_Z(E,S)
            assert q==(E^F).bit_count() and Y==F
        nt+=len(estados)
    return len(U),nh,nt

def prueba(V,ejemplo=False):
    E=(1<<len(V))-1
    r=[rango([V[j] for j in indices(D)]) for D in partes(E)]
    assert all(r[D]==D.bit_count() for D in partes(E) if D.bit_count()<3)
    h,k=sustituciones(E,r,ejemplo)
    print('rango',r[E],'puntos',len(V),'sustituciones',h,
          'anulaciones con generación',k)
    if r[E]==4:
        print('  diferencias',identidad(E,r),'filas, hiperplanos, selecciones',integrales(E,r))
    return h,k

def curva(m,q):
    return [tuple(i**j for j in range(q)) for i in range(m)]

e=[tuple(int(i==j) for i in range(4)) for j in range(4)]
def suma(*X):
    return tuple(map(sum,zip(*X)))
siete=[e[0]]+[v for x in e[1:] for v in [x,suma(e[0],x)]]
G=[curva(1,1),curva(4,2),curva(3,3),curva(5,3),
   e,e+[suma(*e[:2]),suma(*e[1:3])],curva(6,4),siete]
print('Total',tuple(map(sum,zip(*(prueba(V,V==siete) for V in G)))))
