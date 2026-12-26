"""Control independiente por divisibilidad y cortes, Python 3.12."""
from itertools import combinations, permutations, product
from math import gcd
from collections import Counter

def objetivo(n, f):
    # f enumera divisores por grado. Diferencia de orden tres.
    return tuple(sum(c*f[k-j] for j,c in enumerate((1,-3,3,-1))
                     if 0<=k-j<len(f)) for k in range(n+1))

def cajas(n, S):
    todo=set()
    for s in S:
        todo.update(product(*(range(x) for x in s)))
    h=Counter(map(sum,todo))
    return objetivo(n,[h[k] for k in range(n-2)])

def medir(n,S,p,cuenta):
    cuenta['familias']+=1
    assert p[-1]==-len(S)
    positivos=[i for i,t in enumerate(p) if t>0 and i<n]
    negativos=[i for i,t in enumerate(p) if t<0 and i<n]
    D=gcd(*(x for s in S for x in s))
    for i in range(3):
        g=gcd(n,*(s[i] for s in S))
        assert gcd(g,*positivos)==gcd(g,*negativos)==D
        cuenta['ejes']+=1
        if g==1:
            continue
        j,k=(i+1)%3,(i+2)%3
        # Los extremos de la palabra se representan por ceros auxiliares.
        capas=[]
        anterior=0
        huecos=[]
        for z in sorted({s[i] for s in S}):
            activos=[(s[j],s[k]) for s in S if s[i]>=z]
            esquinas=sorted((x,y) for x,y in activos
                            if not any((x,y)!=(a,b) and a>=x and b>=y
                                       for a,b in activos))
            for a,b in zip([(0,0)]+esquinas,esquinas+[(0,0)]):
                fin=a[0]+b[1]+z
                inicio=fin-z+anterior
                huecos.append((inicio,fin))
            capas.append((anterior,z,[x for x,y in esquinas]))
            anterior=z
        for q in range(2,g+1):
            if g%q:
                continue
            cuenta['modulos']+=1
            e=min(y-x for x,y,_ in capas)
            balance=sum(t*u for t,u in enumerate(p) if t%q)
            vistos=0
            for a,b,X in capas:
                residuos={x%q for x in X}-{0}
                if residuos:
                    vistos+=(len(residuos)+1)*(b-a)
            assert balance>=vistos
            if vistos:
                assert balance>=2*e
                cuenta['modulos activos']+=1
            for r in range(1,q):
                I=[a for a,b in huecos if a%q==r]
                F=[b for a,b in huecos if b%q==r]
                J=[a for a,t in enumerate(p) if t and a%q==r]
                assert bool(I)==bool(F)==bool(J)
                if J:
                    cuenta['clases fuera']+=1
                    assert min(I)==J[0] and max(F)==J[-1]
                    assert p[J[0]]==-I.count(J[0]) and p[J[-1]]==F.count(J[-1])
                    assert sum(p[a] for a in J)==0
                    assert sum(a*p[a] for a in J)==sum(F)-sum(I)>0
                    A=[a for a in J for _ in range(-p[a])]
                    B=[a for a in J for _ in range(p[a])]
                    assert len(A)==len(B) and all(b-a>=e for a,b in zip(A,B))
                    for a in J:
                        assert sum(p[b] for b in J if b<=a)==-sum(x<=a<y for x,y in zip(I,F))
                else:
                    cuenta['clases vacías']+=1

if __name__=='__main__':
    assert __debug__
    T=Counter()
    for n in range(3,8):
        puntos=[(a,b,n-a-b) for a in range(1,n-1) for b in range(1,n-a)]
        for h in range(1,len(puntos)+1):
            for S in combinations(puntos,h):
                medir(n,S,cajas(n,S),T)
    print('suma de tres a siete',dict(sorted(T.items())))
    U=Counter()
    for n in range(8,14):
        puntos=[(a,b,n-a-b) for a in range(1,n-1) for b in range(1,n-a)]
        for S in combinations(puntos,2):
            medir(n,S,cajas(n,S),U)
    print('parejas, suma de ocho a trece',dict(sorted(U.items())))
    S=sorted(set(permutations((2,5,5)))|set(permutations((3,3,6)))|{(4,4,4)})
    p=cajas(12,S)
    assert all(not p[k] for k in range(1,12,2))
    assert all(gcd(12,*(s[i] for s in S))==1 for i in range(3))
    medir(12,S,p,Counter())
    print('siete sitios, suma doce, numerador',p)


def geometrías(m):
    # Particiones de las parejas en conjuntos de parejas de bloques completos.
    posibles=[]
    for t in range(2,m):
        for L in combinations(range(m),t):
            posibles.append((L,set(combinations(L,2))))
    def paso(resto):
        if not resto:
            yield ()
            return
        p=min(resto)
        for L,P in posibles:
            if p in P and P<=resto:
                for otros in paso(resto-P):
                    yield (L,)+otros
    yield from paso(set(combinations(range(m),2)))


if __name__=='__main__':
    datos=Counter()
    for m in range(3,6):
        for lineas in geometrías(m):
            datos['geometrías']+=1
            f=[sum(i in L for L in lineas) for i in range(m)]
            for q in range(2,6):
                for t in product(range(1,q+1),repeat=m-1):
                    a=t+(q-sum(t)%q,)
                    S={i for i,b in enumerate(a) if b%q}
                    w=[sum(a[i] for i in L) for L in lineas]
                    datos['asignaciones']+=1
                    if not S:
                        continue
                    A=[sum(b%q==r for b in w) for r in range(1,q)]
                    B=[sum(f[i]-1 for i in S if a[i]%q==r) for r in range(1,q)]
                    if sum(A)==sum(B):
                        datos['balance total']+=1
                    L0=next((L for L in lineas if S.issubset(L)),None)
                    assert (A==B)==bool(L0)
                    if L0:
                        datos['balance por clases']+=1
                        W=sum(a[i] for i in range(m) if i not in L0)
                        for r in range(1,q):
                            Sr={i for i in S if a[i]%q==r}
                            V=sum(b for b in w if b%q==r)-sum((f[i]-1)*a[i] for i in Sr)
                            assert V==W*len(Sr)
    print('control de incidencias',dict(sorted(datos.items())))

if __name__=='__main__':
    columnas=Counter()
    for m in range(3,7):
        for familia in geometrías(m):
            K=max(map(len,familia))
            for L in familia:
                if len(L)!=K:
                    continue
                columnas['rectas elegidas']+=1
                externos=sorted(set(range(m))-set(L))
                rayos=[tuple(set(R)-set(L)) for R in familia if R!=L and set(R)&set(L)]
                puras=[R for R in familia if not set(R)&set(L)]
                for beta in product(range(-2,3),repeat=len(externos)):
                    columnas['candidatas']+=1
                    c=dict(zip(externos,beta))
                    if sum(beta)>1:
                        continue
                    if any(sum(c[x] for x in R)<0 for R in rayos):
                        continue
                    if any(sum(c[x] for x in R)<min(beta) for R in puras):
                        continue
                    assert min(beta)>=0
                    columnas['admitidas']+=1
                    if any(beta):
                        assert sum(beta)==1
                        columnas['unitarias']+=1
    print('control de columnas',dict(sorted(columnas.items())))
