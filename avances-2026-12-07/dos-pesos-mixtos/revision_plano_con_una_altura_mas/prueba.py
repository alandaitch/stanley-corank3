"""Plano con una altura adicional. Revisión independiente."""
from itertools import product
from collections import defaultdict, Counter
from functools import lru_cache
from math import gcd

def plano(q):
    if q==5:
        add=lambda x,y:(x+y)%q
        mul=lambda x,y:(x*y)%q
    else:
        f={4:7,8:11}[q]
        add=lambda x,y:x^y
        def mul(x,y):
            a=0
            while y:
                if y&1:a^=x
                x<<=1
                if x>=q:x^=f
                y>>=1
            return a
    L=[[frozenset(x*q+add(b,mul(x,m)) for x in range(q)) for b in range(q)] for m in range(q)]
    L.append([frozenset(x*q+j for j in range(q)) for x in range(q)])
    for j,r in enumerate(L):
        assert len(set.union(*(set(A) for A in r)))==q*q
        for C in L[:j]:
            assert all(len(A&B)==1 for A in r for B in C)
    return L

def filas(q):
    L=plano(q)
    firmas=defaultdict(list);cl=Counter()
    for R in product(*L):
        d=Counter(x for l in R for x in l)
        t=tuple(d[x]-1 for x in range(q*q))
        assert sum(t)==q and sum(j*j for j in t)==q*q
        for C,l in zip(L,R):
            assert [sum(t[x] for x in p) for p in C]==[q*(l==p) for p in C]
        if max(t)==q:
            cl['haz']+=1
            continue
        assert t.count(-1)>=q-1
        cl['sustitución' if max(t)==q-1 else 'otras']+=1
        firmas[tuple(x%q for x in t)].append((R,t))
    comparaciones=0
    for f,U in firmas.items():
        for a in range(1,q):
            if gcd(q,a)>1:continue
            g=tuple((x*a)%q for x in f)
            if g not in firmas:continue
            assert a in (1,q-1)
            for (R,t),(C,u) in product(U,firmas[g]):
                comparaciones+=1
                h=sum(x==y for x,y in zip(R,C))
                assert sum(i*j for i,j in zip(t,u))==q*(h-1)
                if a==1 and t!=u:assert max(t)==max(u)==q-1
                if a==q-1:
                    v=[x for x in range(q*q) if t[x]+u[x]]
                    assert len(v)==2 and all(t[x]+u[x]==q for x in v)
                    assert all(sum(x in l for x in v)==(l==p)+(l==s)
                               for H,p,s in zip(L,R,C) for l in H)
    print('q',q,'filas',sorted(cl.items()),'comparaciones',comparaciones)

def rango(D):
    base={}
    for v in D:
        x=v[:]
        for i in range(len(v)):
            if x[i]==0:continue
            if i not in base:
                base[i]=x
                break
            u=base[i]
            x=[u[i]*a-x[i]*b for a,b in zip(x,u)]
    return len(base)

def ejemplo(q):
    h=q//2;E=set(range(q*q));L=plano(q)
    A,B=L[-1][:2];z=2*q
    A0=list(range(h));A1=list(range(h,q-1));c=q-1
    B0=list(range(q,q+h));B1=list(range(q+h,2*q))
    orden=[w for p in zip(A0,B1) for w in p]+[c,c]
    orden+=[w for p in zip(B0,A1) for w in p]+[B0[-1]]
    orden+=sorted(E-A-B)
    r=q*q
    def ind(T):return [int(i in T) for i in range(r)]
    S=[set()];D=[];Q=[];rel=[]
    w=[1 if i==z else 2*h+(i in B) for i in range(r+q+1)]
    w[z]=h
    b=sum(w)+len(w)+5
    W=[x*b**len(w)+b**j for j,x in enumerate(w)]
    assert sum(W)<b*min(W)
    for i,x in enumerate(orden):
        d=ind({x})
        d[z]+=int(x in A)-int(x in B)
        if x==c:
            u=[int(i in B0)-int(i in A0) for i in range(r)]
            d=u if i==q else [j-k for j,k in zip(d,u)]
        assert sum(j*k for j,k in zip(d,W))>0
        y=[j+k for j,k in zip(ind(S[-1]),d)]
        assert set(y)<={0,1}
        S.append({i for i,t in enumerate(y) if t})
        D.append(d)
        R=[next(l for l in H if x in l) for H in L]
        if x in A0 or i==q:R[-1]=B
        if x in B0:R[-1]=A
        Q.append(R)
        rel.append(int(x in A0 or i==q)-int(x in B0)-q*(x==z))
    assert S[-1]==E and len(D)==r+1 and rango(D)==r
    def combinar(v):return [sum(a*y for a,y in zip(x,v)) for x in zip(*D)]
    assert combinar(rel)==[0]*r and 1 in rel and -q in rel
    todas={l for H in L for l in H}
    for R in todas:assert combinar([int(R in C) for C in Q])==ind(R)
    if q==4:
        # Todas las combinaciones 0,1 por código Gray.
        d=[0]*r;ant=0;suma=0
        for i in range(2**len(D)):
            v=i^(i>>1)
            if i:
                j=(v^ant).bit_length()-1
                signo=1 if v>ant else -1
                d=[a+signo*y for a,y in zip(d,D[j])]
            if set(d)<={0,1} and frozenset(j for j,x in enumerate(d) if x) in todas:suma+=1
            ant=v
        assert suma==len(todas)
    def caminos(R):
        # La intersección con la recta del infinito queda constante.
        I={i for i,capa in enumerate(Q) if R in capa}
        @lru_cache(None)
        def hay(V,faltan):
            if not faltan:return V==E
            for i in faltan:
                if S[i]-V:continue
                C=V-S[i]
                j=i
                while j in faltan:
                    j+=1
                    if C&S[j]:continue
                    if hay(C|S[j],faltan-set(range(i,j))):return True
            return False
        return hay(frozenset(E-R),frozenset(I))
    malas={l for l in todas if not caminos(l)}
    forzadas={l for l in todas if z not in l and l&set(A0) and l&set(B0)}
    assert forzadas and forzadas<=malas
    print('q',q,'capas',len(D),'rectas',len(todas),'sin caminos',len(malas),
          'por el par indicado',len(forzadas))

for q in (4,5):filas(q)
for q in (4,8):ejemplo(q)

# Se controlan el umbral del §5 y el margen con la distinción
# entre centro faltante y todos los centros presentes.
def alternancia(longitud,interior,tachados):
    ensayos=0
    for inicial in (0,1):
        A=[(inicial+j)%2==0 for j in range(longitud)]
        i=next(k for k,v in enumerate(A) if v and k>=interior)
        if interior:
            assert i+1<longitud and not A[i-1] and not A[i+1]
            for x in (-1,0):
                for w in (0,1):
                    y=w-x
                    z=y+1+x
                    f=z-x
                    if {y,z,f}<={0,1}:assert x==0
        opciones=[j for j in range(i+2,longitud) if not A[j]]
        for k in range(tachados+1):
            for quitar in combinations(opciones,k):
                ensayos+=1
                assert any(j not in quitar for j in opciones)
    return ensayos

from itertools import combinations
def comprobar():
    for q in range(17,301):
        for faltan in range(2):
            for repetidos in range(1,2+faltan):
                exceso=1+faltan
                capas=exceso+repetidos
                tramos=1+capas+(1-faltan)
                reg=2*q-repetidos-1
                if q>=40:assert reg>11*tramos
                assert reg>(6 if faltan else 7)*tramos
    print('Alternancias y exclusiones',alternancia(12,1,3),
          alternancia(7,0,1),alternancia(8,1,1))
comprobar()
