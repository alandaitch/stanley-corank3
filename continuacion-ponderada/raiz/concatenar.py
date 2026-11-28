"""Construye y comprueba pilas sobre dos bloques, con posible punto común."""
from collections import Counter
from itertools import accumulate, combinations, permutations, product
from random import Random

def completo(P, largas):
    pares=set(map(frozenset,combinations(sorted(P),2)))
    lineas=[]
    for L in map(frozenset,largas):
        propios=set(map(frozenset,combinations(sorted(L),2)))
        assert propios<=pares
        pares-=propios;lineas.append(L)
    return lineas+sorted(pares,key=sorted)

def colineal(Q,L):
    return len(Q)<=2 or any(Q<=r for r in L)

def grupos(Q,p,L):
    return tuple((r&Q)-{p} for r in L if p in r and (r&Q)-{p})

def cortes(fila,w):
    return tuple(accumulate(sum(w[x] for x in g) for g in fila))[:-1]

def cabe(anterior,nuevo,a):
    return all(any(v<=u<=v+a for u in anterior) for v in nuevo)

def local(Q,L,w,primer=None,preservar=None):
    def f(R,prev):
        for p in sorted(R):
            if p==preservar or (primer is not None and prev is None and p!=primer):
                continue
            for c in permutations(grupos(R,p,L)):
                z=cortes(c,w)
                if prev is not None and not cabe(prev,z,w[p]):continue
                if colineal(R-{p},L):return [(p,c)]
                suf=f(R-{p},z)
                if suf:return [(p,c),*suf]
        return []
    return f(Q,None)

def concatenar(A,B,sa,sb):
    comunes=A&B
    assert len(comunes)<=1 and sb
    p0,prim=sb[0]
    assert all(p not in comunes for p,_ in sa)
    orden=[p0]+[v for g in prim for v in sorted(g)]
    pos=orden.index(next(iter(comunes))) if comunes else 0
    pref=tuple(frozenset({p}) for p in orden[:pos])
    suf=tuple(frozenset({p}) for p in orden[pos+len(comunes):])
    res=[(p,(*pref,*c,*suf)) for p,c in sa]
    R=A-{p for p,_ in sa}
    for p in sorted(R-comunes):
        R=R-{p}
        grupos_restantes=(frozenset(R),) if R else ()
        res.append((p,pref+grupos_restantes+suf))
    return res+sb

def verificar(P,L,w,pila):
    Q=set(P);prev=None;wtotal=sum(w[i] for i in P);maximos=[];z=0
    for p,c in pila:
        assert p in Q and not colineal(Q,L)
        assert set(c)==set(grupos(Q,p,L)) and len(c)==len(set(c))
        Q.remove(p);cs=cortes(c,w);W=sum(w[i] for i in Q)
        assert prev is None or cabe(prev,cs,w[p])
        z+=w[p];maximos.extend((W-l-1,l-1,z-1) for l in cs)
        prev=cs
    assert colineal(Q,L)
    h=Counter()
    from math import comb
    num=Counter({0:1})
    for r in L:num[wtotal-sum(w[i] for i in r)]-=1
    for i in P:num[wtotal-w[i]]+=sum(i in r for r in L)-1
    alturas={}
    for x,y,z in maximos:
        assert x+y+z==wtotal-3
        for i,j in product(range(x+1),range(y+1)):
            alturas[i,j]=max(alturas.get((i,j),0),z+1)
    for (i,j),alto in alturas.items():h[i+j]+=1;h[i+j+alto]-=1
    assert list(accumulate(h[j] for j in range(wtotal-2)))==[
        sum(c*comb(j-d+2,2) for d,c in num.items() if d<=j) for j in range(wtotal-2)]
    return sum(alturas.values())

def main():
    rng=Random(6397);tot=Counter()
    for junta in (False,True):
        for _ in range(45):
            A=set(range(7));B={x+7-junta for x in range(7)};P=A|B
            largas_A=[{i,(i+1)%7,(i+3)%7} for i in range(7) if rng.randrange(5)]
            largas_B=[{x+7-junta for x in (i,(i+1)%7,(i+3)%7)} for i in range(7) if rng.randrange(5)]
            LA=completo(A,largas_A);LB=completo(B,largas_B);L=completo(P,largas_A+largas_B)
            w={i:rng.randint(1,11) for i in sorted(P)}
            art=6 if junta else None
            sa=local(A,LA,w,preservar=art);sb=local(B,LB,w,primer=rng.choice(sorted(B)) if junta else None)
            if not sa or not sb:
                tot['sin pilas locales prescritas']+=1
                continue
            out=concatenar(A,B,sa,sb);tot['monomios']+=verificar(P,L,w,out)
            tot['articulación' if junta else 'disjuntos']+=1
    print(dict(tot))
if __name__=='__main__':main()
