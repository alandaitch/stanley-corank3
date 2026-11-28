"""Tres brazos con contactos. Verifica ideales punto por punto y por líneas."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from rev_pegado_masa_cinco import lines_on

def trial(rng):
    C=rng.randint(3,6);sizes=[rng.randint(1,4) for _ in range(3)];w=[1]*C
    arms=[];lines=[];cuts=[];ends=[];Ts=[];used=set();marked=set()
    def insert(g):
        pairs=set(combinations(sorted(g),2))
        if pairs&used:return False
        used.update(pairs);lines.append(tuple(sorted(g)));return True
    for n in sizes:
        arm=list(range(len(w),len(w)+n));arms.append(arm);w.extend(rng.randint(1,4) for _ in arm)
        col=n>=3 and rng.randrange(2)
        if col:insert(arm)
        ts=[w[v] for v in arm];P=list(accumulate(ts));ends.append(P);Ts.append(P[-1])
        rows=[]
        for i in range(n):
            side=ts[i+1:]
            if col and side:side=[sum(side)]
            comp=[1]+side+[1]*(C-1)
            rows.append(list(accumulate(comp))[:-1])
        cuts.append(rows)
    for _ in range(65):
        i,j=sorted(rng.sample(range(3),2));u=rng.choice(arms[i]);v=rng.choice(arms[j])
        if u!=arms[i][-1] and v!=arms[j][-1]:continue
        if insert((u,v,rng.randrange(C))):marked.add((u,v))
    W=sum(w);n=len(w);T=Ts;d=W-3;ideal=set()
    for a in range(d+1):
        for b in range(d-a+1):
            for c in range(d-a-b+1):
                v=(a,b,c);low=[i for i in range(3) if v[i]<T[i]]
                ids={i:next(t for t,e in enumerate(ends[i]) if v[i]<e) for i in low}
                if len(low)==3:accept=True
                elif not low:accept=sum(v)-sum(T)<=C-3
                elif len(low)==2:
                    i,j=low;k=3-i-j
                    g=(arms[i][ids[i]],arms[j][ids[j]]) in marked
                    accept=v[k]-T[k]<C+T[i]-ends[i][ids[i]]+T[j]-ends[j][ids[j]]-g
                else:
                    i=low[0];j,k=(i+1)%3,(i+2)%3;s=ids[i]
                    accept=any(v[j]-T[j]<q and v[k]-T[k]<C+Ts[i]-ends[i][s]-q for q in cuts[i][s])
                if accept:ideal.add(v)
    H=Counter(map(sum,ideal))
    for v in ideal:
        assert all(tuple(x-(j==i) for j,x in enumerate(v)) in ideal for i in range(3) if v[i])
        if sum(v)<d:assert any(tuple(x+(j==i) for j,x in enumerate(v)) in ideal for i in range(3))
    full=lines_on(range(n),lines);num=Counter({0:1})
    for L in full:num[W-sum(w[x] for x in L)]-=1
    for p in range(n):num[W-w[p]]+=sum(p in L for L in full)-1
    want=[num[h] for h in range(d+1)]
    for _ in range(3):want=list(accumulate(want))
    assert want==[H[h] for h in range(d+1)]
    return len(marked),len(ideal)

if __name__=='__main__':
    rng=Random(6701);st=Counter()
    for _ in range(120):
        c,v=trial(rng);st['geometrias']+=1;st['contactos']+=c;st['monomios']+=v
    print(dict(st))
