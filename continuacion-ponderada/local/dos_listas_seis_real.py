"""Geometrías genuinas con una recta distinguida, incluyendo pesos pequeños sobre ella."""
from collections import defaultdict
from itertools import combinations
from random import Random
from perfil_simple import incidence
from recta_y_centro import check_h
from exteriores_en_dos_listas import cuts,search,cut_wall,data,hilbert,store_ideal

def build(rng,k):
    long=[];pairs=set()
    for _ in range(20*k):
        l=rng.randrange(3,k) if k>3 else 3
        G=sorted(rng.sample(range(k),l))
        edges=set(combinations(G,2))
        if edges&pairs or l==k:continue
        long.append(G);pairs|=edges
    core=incidence(k,long);seq=list(core);rng.shuffle(seq)
    count=rng.randrange(2,13);arms=[[] for _ in range(count)]
    for G in seq:
        avail=[a for a in range(count) if not any(set(G)&set(S) for S in arms[a])]
        if avail and rng.random()<.82:arms[rng.choice(avail)].append(G)
    shape={}
    for a,parts in enumerate(arms):
        shape[a]=tuple(sorted([len(G) for G in parts]+[1]*(k-sum(map(len,parts))),reverse=True))
    paths=search(k,tuple(map(len,core)),tuple(set(shape.values())))
    if paths is None:return None
    paths=list(paths);full=(1<<len(data(k)[-1]))-1
    wall=[cut_wall(k,path[0],axis) if path else {full:()} for axis,path in enumerate(paths)]
    H=hilbert(k,tuple(map(len,core)))
    for m0,cm0 in wall[0].items():
        for m1,cm1 in wall[1].items():
            mask=store_ideal(k,H,m0&m1)
            if mask:break
        if mask:break
    b=rng.randint(1,6);w=[b]*k+[rng.randint(1,15) for _ in arms];N=k*b
    W=[(tuple(b*(q+1) for q in xyz)) for i,xyz in enumerate(data(k)[-1]) if mask>>i&1]
    current=[cm0,cm1];streams=[]
    for path in paths:
        streams.append([v for pat in path for v in shape if shape[v]==pat])
    nprev=0;valid=0
    while any(streams):
        i=rng.choice([j for j in (0,1) if streams[j]])
        v=streams[i].pop(0);c=next(s for s in cuts(shape[v]) if set(current[i])<=set(s))
        rel=[x*b for x in c]+([k*b] if nprev else [])
        yaxis=1-i
        for xyz in W:
            assert any(xyz[2]<=z<=N-xyz[i] for z in rel);valid+=1
        R=[]
        for z in rel:
            box=[N-z,N-z,z];box[yaxis]=w[k+v];R.append(tuple(box))
        for xyz in W:
            xyz=list(xyz);xyz[yaxis]+=w[k+v];R.append(tuple(xyz))
        W=R;N+=w[k+v];nprev+=1;current[i]=c
    extend={tuple(sorted(G)):k+i for i,parts in enumerate(arms) for G in parts}
    cor=[[*G,extend[tuple(sorted(G))]] if tuple(sorted(G)) in extend else G for G in core]
    long=[line for line in cor if len(line)>=3]+[list(range(k,k+count))]
    return valid,check_h(W,len(w),long,w),max(map(len,core))
if __name__=='__main__':
    rng=Random(6349321)
    for k in range(3,8):
        samples=[build(rng,k) for _ in range(40)]
        ok=[r for r in samples if r is not None]
        print('Exteriores',k,'espacios verdaderos',len(samples),'ideales',len(ok),'cortes',sum(a for a,_,_ in ok),
              'monomios',sum(b for _,b,_ in ok),'mayor recta exterior',max(c for _,_,c in ok),flush=True)
