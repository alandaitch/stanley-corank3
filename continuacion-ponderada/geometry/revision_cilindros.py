"""Verifica el nuevo umbral con cilindros y una familia matroidal de tres orientaciones."""
from collections import Counter
from itertools import product,combinations,accumulate
from random import Random
from nbc import href
from revision_estabiliza import resta_uno

def prepare(orient,W=None):
    L=max(max(v,w) for r,v,w in orient)
    proys=[set() for _ in range(3)]
    for r,v,w in orient:proys[r].update(product(range(v),range(w)))
    K=Counter()
    for xyz in product(range(L),repeat=3):
        seen=sum(tuple(x for j,x in enumerate(xyz) if j!=r) in E for r,E in enumerate(proys))
        if seen>=2:K[sum(xyz)]+=seen-1
    D=Counter()
    for E in proys:D.update(map(sum,E))
    for g,c in K.items():D[g]-=c;D[g+1]+=c
    D=Counter({g:c for g,c in D.items() if c})
    dm=max(D)
    assert not K or max(K)<dm
    if W is None: W=dm+2
    assert dm==W-2
    F=Counter()
    for r,E in enumerate(proys):
        for s,t in E:
            mu=min(u+v for h,u,v in orient if h==r and s<u and t<v)
            assert mu<=W
            F[W+s+t-mu]+=1
    return W,D,F

def unir(orient,W,a):
    G=set()
    for r,v,w in orient:
        vs=[v,w];vs.insert(r,W+a-v-w)
        G.update(product(*(range(t) for t in vs)))
    return resta_uno(Counter(map(sum,G)))

def comprobar(orient,W=None):
    W,D,F=prepare(orient,W)
    umbral=max(1,W-2-min(F))
    anteriormalo=False
    for a in {umbral,umbral+1,1,max(1,umbral-1)}:
        val=Counter(D)
        for d,c in F.items():val[d+a]-=c
        correcto=unir(orient,W,a)==val
        if a>=umbral:assert correcto
        else:anteriormalo|=not correcto
    return umbral,anteriormalo

def main():
    out=Counter();rng=Random(1098)
    for _ in range(150):
        Z=[(rng.randrange(3),rng.randrange(1,8),rng.randrange(1,8)) for j in range(5)]
        t,m=comprobar(Z);out['umbral_demostrado']+=1;out['falla_debajo']+=m
    print(dict(out))
    w0=[2,3,1,2]; W=sum(w0);A=300
    # Todas las particiones consecutivas sobre un uniforme, con p en el centro.
    full=w0[:2]+[A]+w0[2:];cuts=[0]+list(accumulate(full));O=[]
    for i,j in combinations(range(1,5),2):
        v=[cuts[i],cuts[j]-cuts[i],cuts[-1]-cuts[j]]
        r=v.index(max(v));v.pop(r);O.append((r,*v))
    W,D,F=prepare(O,W)
    wmax=sum(sorted(w0,reverse=True)[:2])
    assert min(F)==W-wmax
    for a in range(max(1,wmax-2),36):
        assert unir(O,W,a)==resta_uno(dict(enumerate(href([],w0[:2]+[a]+w0[2:]))))
    print('matroide: W',W,'w_max',wmax,'umbral',wmax-2,'orientaciones',len(set(r for r,_,_ in O)))
if __name__=='__main__':main()
