"""Bloques de rectas designadas con puntos independientes y triples transversales."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from perfil_simple import incidence
from prolongar_maxima import allocate
from recta_y_centro import check_h


def simple_seed(m,L,b):
    lengths=sorted(map(len,L),reverse=True);H=lengths[0];k=m-H
    chains=allocate([H]+[1]*k,[range(x) for x in lengths[1:]])
    def part(j,s):return 1+sum(v>=s for v in chains[j])
    order=list(range(len(chains)));parts=[(j,part(j,1)) for j in order]
    parts.extend([(None,1)]*(m-1-sum(v for _,v in parts)))
    gen=[]
    for s in range(1,k+1):
        gen.extend((b*c,b*(m-s-c),b*s) for c in list(accumulate(v for j,v in parts))[:-1])
        if s==k:break
        diff=[i for i,(j,v) in enumerate(parts) if j is not None and part(j,s+1)<v]
        if not diff:parts.remove((None,1));continue
        nxt=[]
        for i,(j,v) in enumerate(parts):
            if i not in diff:nxt.append((j,v));continue
            nxt.append((None if v==2 else j,v-1))
            if i!=diff[-1]:nxt.append((None,1))
        parts=nxt
    return gen


def sample(rng,rank,trans,b):
    W=rng.randrange(6,16) if rank in (2,3) else rank
    Q=set(range(W));base=[];blocked=set()
    if rank==2:base=[tuple(Q)];blocked=set(combinations(Q,2))
    if rank==3:
        for _ in range(2*W):
            L=tuple(sorted(rng.sample(range(W),rng.randint(3,min(6,W-1)))))
            pairs=set(combinations(L,2))
            if not pairs&blocked:base.append(L);blocked|=pairs
    actual=incidence(W,base) if rank>=2 else []
    lines=[tuple(L) for L in actual]
    rng.shuffle(lines);seeds=lines[:rng.randrange(1, min(7,len(lines))+1)] if lines else []
    seeds.extend([()] * rng.randrange(2,5))
    if W:seeds.append((rng.randrange(W),))
    seeds.sort(key=len,reverse=True)
    used={tuple(sorted(e)) for A in seeds+base for e in combinations(A,2)}
    blocks=[];other=[L for L in base if L not in seeds]; weights=[b]*W;rows=[];mixed=0
    for G in seeds:
        new=[];orig=set(G)
        for h in range(rng.randrange(1,4)):
            q=len(weights);new.append(q)
            weights.append(rng.randint(b if trans else 1,5*b+2));T=list(Q-orig);rng.shuffle(T);pairs=[]
            while T:
                u=T.pop();cand=[v for v in T if tuple(sorted((u,v))) not in used]
                if cand and trans and rng.randrange(3):
                    v=rng.choice(cand);T.remove(v);used.add(tuple(sorted((u,v))))
                    other.append((q,u,v));pairs.append([u,v]);mixed+=1
                else:pairs.append([u])
            g=list(G)+new[:-1];prev=[(x,) for _,B in blocks for x in B]
            A=[*prev]+([g] if g else [])+pairs;rows.append((q,A))
        blocks.append((G,new))
    large=other+[(*G,*vs) for G,vs in blocks if len(G)+len(vs)>=3]
    final=incidence(len(weights),large)
    if any(len(v)==len(weights) for v in final):return None
    gen=simple_seed(W,actual,b) if rank==3 else []
    controls=mon=stages=0;lc=None
    for q,A in rows:
        assert Counter(tuple(sorted(v)) for v in A)==Counter(
                tuple(sorted(x for x in L if x<q)) for L in final if q in L and any(x<q for x in L))
        if any(all(x in L for x in range(q+1)) for L in final):continue
        N=sum(weights[:q]);cuts=list(accumulate(sum(weights[x] for x in G) for G in A))[:-1]
        assert cuts and sum(sum(weights[x] for x in G) for G in A)==N
        if lc is not None:
            cut0,w0=lc
            assert all(any(c<=v<=c+w0 for v in cuts) for c in cut0)
        for x,y,z in gen:
            assert any(x<=c and z<=N-c for c in cuts);controls+=1
        w=weights[q];gen=[(x,y+w,z) for x,y,z in gen]+[(c,w,N-c) for c in cuts]
        partial=[tuple(x for x in L if x<=q) for L in final];partial=[L for L in partial if len(L)>=3]
        mon+=check_h(gen,q+1,partial,weights[:q+1]);stages+=1;lc=(cuts,w)
    return mixed,controls,mon,stages

if __name__=='__main__':
    rng=Random(29756)
    for s in (False,True):
        records=[]
        for i in range(100):
            q=sample(rng,i%4,s,rng.randint(1,3))
            if q:records.append(q)
        print('Con mixtas',s,'geometrías',len(records),'triples, proyecciones, monomios y etapas',
              [sum(x[j] for x in records) for j in range(4)])
