"""Control de cambios P/N entre bloques con centro compartido."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from perfil_simple import incidence
from recta_y_centro import seed,doubled,check_h


def sample(rng,signed,case):
    W=rng.randrange(6,15);p=W;m=W+1
    bmass=2 if signed else rng.randint(2,7)
    base=[];seen=set()
    for _ in range(3*m):
        L=tuple(sorted(rng.sample(range(m),rng.randint(3,min(m-1,6)))))
        pairs=set(combinations(L,2))
        if not pairs&seen:base.append(L);seen|=pairs
    lines=incidence(m,base);P=[L for L in lines if p in L];N=[L for L in lines if p not in L]
    rng.shuffle(P);rng.shuffle(N)
    selected=P[:rng.randint(1,min(4,len(P)))]+N[:rng.randint(1,min(4,len(N)))]+[(p,),()]
    rng.shuffle(selected);selected.sort(key=lambda G:len(set(G)-{p})+bmass*(p in G),reverse=True)
    used={tuple(sorted(e)) for L in base+selected for e in combinations(L,2)}
    grown=[];others=[L for L in base if L not in selected]
    weights=[1]*W+[bmass];lft=[];stages=[];ct=Counter()
    for idx,G in enumerate(selected):
        g=len(set(G)-{p});is_p=p in G;new=[]
        for j in range(1+rng.randrange(3)):
            q=len(weights);weights.append(bmass+rng.randint(0,7))
            center=tuple(G)+tuple(new);tail=list(set(range(W))-set(G));rng.shuffle(tail)
            secondary=[]
            if not is_p:
                available=[v for v in tail if tuple(sorted((v,p))) not in used]
                if available and rng.randrange(4)==0:
                    u=rng.choice(available);tail.remove(u);used.add(tuple(sorted((p,u))))
                    secondary.append((p,u));others.append((q,p,u));ct['grupos p+1']+=1
                else:secondary.append((p,))
            while tail:
                x=tail.pop();options=[u for u in tail if tuple(sorted((x,u))) not in used]
                if options and rng.randrange(3):
                    y=rng.choice(options);tail.remove(y);used.add(tuple(sorted((x,y))))
                    secondary.append((x,y));others.append((q,x,y));ct['triples']+=1
                else:secondary.append((x,))
            secondary.sort(key=lambda pair:p in pair)
            groups=[(v,) for v in lft]+([center] if center else [])+secondary
            stages.append((q,groups));new.append(q)
        grown.append(tuple(G)+tuple(new))
        lft.extend(new)
        if idx+1<len(selected):
            nxt=p in selected[idx+1]
            if nxt!=is_p:ct['P-N' if is_p else 'N-P']+=1
    final=incidence(len(weights),others+[L for L in grown if len(L)>=3])
    first=selected[0];g=len(set(first)-{p});pf=next((len(G)-1 for G in stages[0][1] if p in G),0)
    if signed:gen=doubled(m,lines,p,0 if p in first else g,g if p in first else pf)
    else:gen=seed([set(L)-{p} for L in P],N,bmass)
    if p not in first:gen=[(z,y,x) for x,y,z in gen]
    check_h(gen,m,base,weights[:m]);old=None
    for q,groups in stages:
        actual=[tuple(sorted(set(L)&set(range(q)))) for L in final if q in L]
        assert Counter(G for G in actual if G)==Counter(tuple(sorted(G)) for G in groups)
        N0=sum(weights[:q]);cuts=list(accumulate(sum(weights[v] for v in G) for G in groups))[:-1];w=weights[q]
        if old is not None:assert all(any(c<=v<=c+oldw for v in cuts) for c in old)
        for x,y,z in gen:
            assert any(x<=c and z<=N0-c for c in cuts);ct['proyecciones']+=1
        gen=[(x,y+w,z) for x,y,z in gen]+[(c,w,N0-c) for c in cuts]
        ll=[[v for v in L if v<=q] for L in final if len(L)>=3]
        ct['monomios']+=check_h(gen,q+1,[v for v in ll if len(v)>=3],weights[:q+1])
        old=cuts;oldw=w
    return ct

if __name__=='__main__':
    rng=Random(283770104)
    for signed in (False,True):
        ct=Counter()
        for j in range(40):ct.update(sample(rng,signed,j))
        print('Firmado',signed,'geometrías',40,dict(ct),flush=True)
