"""Busca simultáneamente órdenes de las tres contracciones y un núcleo compatible."""
from collections import Counter
from itertools import accumulate, combinations, permutations, product
from math import comb
from random import Random
import z3

def lineas(m,especiales):
    libres=set(combinations(range(m),2));out=[]
    for a in especiales:
        L=frozenset(a);pares=set(combinations(sorted(L),2))
        assert len(L)<m and pares<=libres
        libres-=pares;out.append(L)
    return out+[frozenset(a) for a in sorted(libres)]

def hf(w,ls):
    n=sum(w);d=n-3
    counts=Counter({0:1})
    for L in ls:counts[n-sum(w[i] for i in L)]-=1
    for i,a in enumerate(w):counts[n-a]+=sum(i in L for L in ls)-1
    return [sum(z*comb(j-i+2,2) for i,z in counts.items() if i<=j) for j in range(d+1)]

def candidatos(rectas,B,orden_puntos,w):
    # Las dos caras adyacentes fijan los extremos cuando contienen puntos exteriores.
    Q=frozenset(orden_puntos);W=sum(w[q] for q in Q)
    res=[]
    for i,p in enumerate(B):
        primero,ultimo=None,None
        pares=[j for j in range(3) if j!=i]
        grupos=[L&Q for L in rectas if p in L and L&Q]
        for j,k in enumerate(reversed(pares)):
            G=next(L&Q for L in rectas if p in L and B[k] in L)
            if j==0:primero=G
            else:ultimo=G
        inicial=(sum(w[q] for q in primero),) if primero else ()
        final=(sum(w[q] for q in ultimo),) if ultimo else ()
        partes=sorted(sum(w[q] for q in g) for g in grupos if g not in (primero,ultimo))
        perm=distinct_orders(partes)
        total=[]
        for mid in perm:
            comp=inicial+mid+final
            total.append((comp,list(accumulate(comp))[:-1]))
        res.append(total)
    return res

def distinct_orders(values):
    if not values:
        yield ()
        return
    for i,v in enumerate(values):
        if i and v==values[i-1]:continue
        for rest in distinct_orders(values[:i]+values[i+1:]):yield (v,)+rest

def buscar(rectas,B,w,ms):
    Q=sorted(set(range(len(w)))-set(B))
    assert len(B)==3 and not any(set(B)<=L for L in rectas)
    assert not any(set(Q)<=L for L in rectas)
    rel=[frozenset(Q.index(i) for i in L if i in Q) for L in rectas if len(L&set(Q))>=2]
    W=sum(w[q] for q in Q);d=W-3
    H=hf([w[q] for q in Q],rel)
    posibles=candidatos(rectas,B,Q,w)
    solver=z3.Solver();solver.set(timeout=ms)
    chosen=[]
    for r,opts in enumerate(posibles):
        bits=[z3.Bool(f'c{r}_{j}') for j in range(len(opts))]
        solver.add(z3.PbEq([(b,1) for b in bits],1));chosen.append(bits)
    capa=[(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
    top={p:z3.Bool('u_%d_%d_%d'%p) for p in capa}
    for pt,b in top.items():
        for r in range(3):
            x,y=[pt[j] for j in range(3) if j!=r]
            permitidas=[chosen[r][i] for i,(_,cuts) in enumerate(posibles[r])
                        if any(y+1<=c<=W-x-1 for c in cuts)]
            solver.add(z3.Implies(b,z3.Or(*permitidas)))
    monoms={}
    for k in reversed(range(d+1)):
        vs=[]
        for x in range(k+1):
            for y in range(k-x+1):
                z=k-x-y;p=x,y,z
                if k==d:v=top[p]
                else:
                    v=z3.Bool('e_%d_%d_%d'%p)
                    solver.add(v==z3.Or(monoms[x+1,y,z],monoms[x,y+1,z],monoms[x,y,z+1]))
                monoms[p]=v;vs.append((v,1))
        solver.add(z3.PbEq(vs,H[k]))
    ans=str(solver.check())
    if ans!='sat':return ans,None
    model=solver.model()
    orders=[posibles[r][next(i for i,b in enumerate(bs) if z3.is_true(model.eval(b)))][0] for r,bs in enumerate(chosen)]
    vertices=[pt for pt,b in top.items() if z3.is_true(model.eval(b))]
    I=set().union(*(set(product(*(range(k+1) for k in p))) for p in vertices))
    cnt=Counter(map(sum,I))
    assert [cnt[k] for k in range(d+1)]==H
    for r,order in enumerate(orders):
        W=sum(order);cuts=list(accumulate(order))[:-1]
        for pt in vertices:
            x,y=[pt[k] for k in range(3) if k!=r]
            assert any(y+1<=l<=W-x-1 for l in cuts)
    return ans,{'ordenes':orders,'maximales':vertices}

def proyectivo3():
    q=3
    puntos=sorted({tuple(x*pow(next(a for a in v if a),-1,q)%q for x in v)
                   for v in product(range(q),repeat=3) if any(v)})
    return [frozenset(i for i,x in enumerate(puntos) if not sum(a*b for a,b in zip(x,v))%q)
            for v in puntos]

def run():
    import json
    ls=proyectivo3();m=13
    B=next(x for x in combinations(range(m),3) if not any(set(x)<=L for L in ls))
    for w in ([1]*m,[1,1,2,1,1,1,1,1,1,1,2,1,1],
              [1,2,1,3,1,2,1,1,1,2,1,1,1]):
        ans,sol=buscar(ls,B,w,ms=15000)
        print(json.dumps(dict(B=B,w=w,estado=ans,certificado=sol),ensure_ascii=False),flush=True)
if __name__=='__main__':run()
