"""Búsqueda directa por brazos, comparada con el criterio por bloques."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,product
from control_arbol_de_solapes import I,nivel,sube,domina,condiciones,test


@lru_cache(None)
def brazos(n,b,i):
    if not b[i]:
        return ((),)
    j,k=[r for r in I if r!=i]
    opciones=[]
    for d in range(n-sum(b)):
        for x in range(n-sum(b)-d+1):
            t=sube(sube(b,j,x),k,n-sum(b)-d-x)
            for g in range(1,b[i]+1):
                u=sube(t,i,-g)
                for P in brazos(n,u,i):
                    opciones.append(((i,b,u,t,d,g),)+P)
    return tuple(opciones)


def verificar(n,z,S,A):
    utilizados=set()
    def disp(p):
        return min(p)==0 or p in S
    especiales=defaultdict(list)
    todos=True
    for i,b,u,v,d,g in A:
        if not d:
            todos &=disp(v)
            continue
        especiales[v].append(b)
        crecen=[j for j in I if u[j]>b[j]]
        if len(crecen)==2:
            j,k=crecen
            todos &=disp(sube(v,j,d))
        else:
            k=next(j for j in I if j!=i and j not in crecen)
            todos &=not v[k] or any(w[k]==v[k] and domina(w,v) for w in S)
        w=sube(v,k,d)
        todos &=w in S
        assert w[i]==b[i] and all(w[j]>b[j] for j in I if j!=i)
        assert w not in utilizados
        utilizados.add(w)
    for v,L in especiales.items():
        if len(L)>1:
            assert L==[z,z]
            todos &=all(disp(sube(v,i,n-sum(v))) for i in I)
    if todos:
        assert len(utilizados)<=len(S)
    return todos


def parcial(n,z,A):
    B=[z]+[u for i,b,u,v,d,g in A]
    solapes=[v for i,b,u,v,d,g in A]
    neto=Counter(n-sum(b) for b in B)
    neto.subtract(n-sum(v) for v in solapes)
    if neto[0]>=0 or any(m and k<0 for m,k in neto.items()):
        return
    disponibles=defaultdict(list)
    for b in B:
        disponibles[n-sum(b)].append(b)
    delta={z:n-sum(z)}
    siguiente={}
    for i,b,u,v,d,g in A:
        delta[u]=g
        if d:
            siguiente[u]=disponibles[d].pop()
    vistos=set()
    for x in set(B)-set(siguiente.values()):
        suma=n-sum(x)
        while True:
            assert x not in vistos
            vistos.add(x)
            suma-=delta[x]
            if x not in siguiente:
                break
            x=siguiente[x]
        assert not suma
    assert vistos==set(B)
    return B,solapes


def principal(n):
    V=[v for v in nivel(n) if min(v)]
    salidas=set()
    estructuras=positivos=0
    for k in range(1,n):
        for z in nivel(k):
            for W in product(*(brazos(n,z,i) for i in I)):
                A=sum(W,())
                R=parcial(n,z,A)
                if not R:
                    continue
                B,D=R
                P=condiciones(n,B,D)
                U=[v for v in V if not any(all(x>y for x,y in zip(v,b)) for b in B)]
                estructuras+=1
                for t in range(1,len(U)+1):
                    for S in combinations(U,t):
                        ok=verificar(n,z,S,A)
                        assert ok==test(n,S,P)
                        if ok:
                            positivos+=1
                            salidas.add((frozenset(B),S))
    print('masa',n,'estructuras',estructuras,'positivos',positivos,'sin repetir',len(salidas))
    assert len(salidas)==[0,0,0,19,431,11703][n]


if __name__=='__main__':
    for n in range(3,6):
        principal(n)
