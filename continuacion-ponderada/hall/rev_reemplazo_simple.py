"""Construye un espacio simple auténtico con iguales subconjuntos generadores por cardinalidad."""
from collections import Counter
from itertools import combinations
from math import comb,gcd
from random import Random


def inventario(masas,largas):
    n=len(masas)
    cont=Counter(masas[i]+masas[j] for i,j in combinations(range(n),2))
    incidencias=[n-1]*n;vistos=set()
    for L in largas:
        assert len(L)>=3
        for x,y in combinations(sorted(L),2):
            assert (x,y) not in vistos;vistos.add((x,y));cont[masas[x]+masas[y]]-=1
        for x in L:incidencias[x]-=len(L)-2
        cont[sum(masas[j] for j in L)]+=1
    coef=cont.copy()
    for x,peso in enumerate(masas):coef[peso]-=incidencias[x]-1
    return {m:v for m,v in coef.items() if m>=3 and v},cont,incidencias


def codigos(W):
    return [(i,j,(-i-j)%W) for i in range(W) for j in range(i+1,W) if j<(-i-j)%W]


def construir(W,nu):
    if any(v<0 for v in nu.values()):return
    grafo=[set() for _ in range(W)]
    largas=[];F=0
    for s in sorted((m for m in nu if m>=4),reverse=True):
        for i in range(nu[s]):
            if W*W<=(s-1)*(2*F+W):return
            resto=set(range(W));elegidos=[]
            while len(elegidos)<s:
                v=min(resto,key=lambda x:(len(grafo[x]&resto),x))
                elegidos.append(v);resto-={v}|grafo[v]
            for u,v in combinations(elegidos,2):
                assert v not in grafo[u];grafo[u].add(v);grafo[v].add(u)
            F+=comb(s,2);largas.append(elegidos)
    requeridas=nu.get(3,0)
    latinas=codigos(W)
    assert len(latinas)==(W*W-3*W+2*gcd(W,3))//6
    if len(latinas)-F<requeridas:return
    for T in latinas:
        if not requeridas:break
        if any(v in grafo[u] for u,v in combinations(T,2)):continue
        largas.append(T);requeridas-=1
    assert not requeridas
    return largas


def control(w,largas):
    W=sum(w);nu,vol,inc=inventario(w,largas);nuevo=construir(W,nu)
    if nuevo is None:return
    alt,V2,i2=inventario([1]*W,nuevo)
    assert nu==alt
    for d in range(3,W+1):
        original=comb(W,d)-sum(n*comb(i,d) for i,n in vol.items())+sum((deg-1)*comb(m,d) for deg,m in zip(inc,w))
        simple=comb(W,d)-sum(n*comb(i,d) for i,n in V2.items())
        assert original==simple>=0
    return len(nuevo),nu


def cubica(n,h):
    # Unitarios racionales sobre y=x³. Los pesados están en una horizontal remota.
    t=[*range(-(n//4),n//4+1)]
    t.extend(range(n,2*n-len(t)))
    assert len(t)==n
    por_valor={x:i for i,x in enumerate(t)}
    triplas=[(i,j,por_valor[-x-y]) for (i,x),(j,y) in combinations(enumerate(t),2) if por_valor.get(-x-y,-1)>j]
    assert all(abs(x)<=2*n for x in t)
    # En x=0,...,h-1 toda secante de la cúbica tiene |y|<100(n+h)^3.
    # La horizontal de los h pesados está por encima de ese límite.
    assert 2<=h<=4
    if h>=3:triplas.append(tuple(range(n,n+h)))
    return [1]*n+[3]*h,triplas


if __name__=='__main__':
    random=Random(888274);datos=Counter()
    for i in range(94):
        n=random.randint(34,77)
        w=[1]*n+[2]*random.randint(1,3)+[3]*(i%3==0)
        B=list(range(n));L=[];usados=set()
        for _ in range(n*2):
            sel=tuple(sorted(random.sample(B if random.random()<.95 else range(len(w)),3)))
            pares=set(combinations(sel,2))
            if not pares&usados:L.append(sel);usados|=pares
        if i%5==0:
            sub=tuple(range(max(0,len(w)-4),len(w)));pares=set(combinations(sub,2))
            if not pares&usados:L.append(sub)
        ans=control(w,L)
        datos['admisibles' if ans else 'no_admitidos']+=1
        if ans:datos['lineas_construidas']+=ans[0]
    print(dict(datos))
    for n,h in ((120,2),(161,3),(211,4),(240,4)):
        w,L=cubica(n,h);ans=control(w,L)
        assert ans
        print('Cúbica racional, unidades',n,'clases triples',h,'inventario simple',ans[1])
