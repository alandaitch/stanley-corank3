"""Comprueba certificados de paredes heterogéneas y sus ocho ortantes."""
import json
from pathlib import Path
from itertools import product,accumulate,permutations,combinations
from collections import Counter
from rev_pg_bandas import proj
from nbc import href
from random import Random

def check(reg,stats,rng):
    L=proj();B=reg['B'];Q=sorted(set(range(13))-set(B));w=reg['w']
    W=sum(w[x] for x in Q)
    ordenes=reg['certificado']['ordenes'];tops=reg['certificado']['maximales']
    Go=set().union(*(set(product(*(range(i+1) for i in v))) for v in tops))
    repro=[{Q.index(i) for i in ell if i in Q} for ell in L if len(ell&set(Q))>=2]
    hg=Counter(map(sum,Go));assert [hg[i] for i in range(W-2)]==href(repro,[w[j] for j in Q])
    assert all(sum(v)==W-3 for v in tops)
    paredes=[]
    for k,(p,comp) in enumerate(zip(B,ordenes)):
        eje=[j for j in range(3) if j!=k];grupos=[(ell&set(Q),ell) for ell in L if p in ell]
        assert any([sum(w[i] for i in x) for x,l in perm]==comp and B[eje[1]] in perm[0][1] and B[eje[0]] in perm[-1][1] for perm in permutations(grupos))
        E={(x,y) for c in list(accumulate(comp))[:-1] for x in range(W-c) for y in range(c)}
        assert all((v[eje[0]],v[eje[1]]) in E for v in Go);paredes.append(E)
    for _ in range(7):
        a=[rng.randint(1,10) for _ in B];h=Counter()
        for S0 in range(8):
            S=[j for j in range(3) if S0>>j&1];rest=[i for i in range(3) if i not in S]
            if not S:F=Go
            elif len(S)==1:F=paredes[S[0]]
            elif len(S)==2:
                ell=next(l for l in L if {B[j] for j in S}<=l)
                F=[(t,) for t in range(W-sum(w[i] for i in set(Q)&ell))]
            else:F=[()]
            q=Counter(sum(f)+sum(a[j] for j in rest) for f in F)
            for j in S:
                g=Counter()
                for d,c in q.items():
                    for u in range(a[j]):g[d+u]+=c
                q=g
            h.update(q)
        ww=w[:]
        for p,val in zip(B,a):ww[p]=val
        assert [h[i] for i in range(sum(ww)-2)]==href(L,ww)
        stats['ensayos']+=1;stats['monomios']+=sum(h.values())
if __name__=='__main__':
    f=Path(__file__).resolve().parents[1]/'raiz'/'paredes_arbitrarias.log'
    st=Counter();rng=Random(35)
    for l in f.read_text().splitlines():check(json.loads(l),st,rng)
    print(dict(st))
