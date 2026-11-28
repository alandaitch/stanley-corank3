"""Contraste de franjas por recurrencia de máximos, con borrados internos aleatorios."""
from collections import Counter
from itertools import combinations, product
from random import Random

def trial(nc,na,l,tr,w,rng):
    h=nc+na;n=h+l;labels=[w[0]]*nc+[w[1]]*na+[w[2]]*l
    expected=Counter(tuple(sorted(labels[i] for i in edge)) for edge in tr if edge[0]<h<=edge[-1])
    rgb=tuple(sorted(w));r=expected[rgb]
    def keys(v):return tuple(sorted((v,v,w[2]))),tuple(sorted((v,w[2],w[2])))
    if not 1<=r<=l:return
    slots={}; singles=[];shallow={w[0]:[],w[1]:[]}
    for start,end in ((0,nc-1),(nc+1,h)):
        v=labels[start] if start<end else (w[0] if not start else w[1]);deep,thin=keys(v)
        t=expected[deep];ns=end-start
        if 2*((t+l-1)//l)>ns:return
        for i in range(start,end-1,2):
            d=min(t,l);t-=d;slots[(i,i+1)]=d
        assert t==0
        if ns%2:singles.append(end-1)
    slots[nc-1,nc]=r
    removed=set()
    for (i,k),d in slots.items():
        for col in range(d):removed.add((i,h-1+col))
        for pos in (i,k):
            start=(d+(pos==i) if d else 1)
            shallow[labels[pos]] += [(pos,h-1+c) for c in range(start,l,2)]
    for i in singles:shallow[labels[i]] += [(i,h-1+c) for c in range(1,l,2)]
    for v,sites in shallow.items():
        amount=expected[keys(v)[1]];assert len(sites)>=amount
        removed.update(rng.sample(sites,amount))
    pairs={(i,j) for i in range(n-1) for j in range(i+1,n-1)}
    assert removed<=pairs
    internal={ij for ij in pairs if ij[0]>=h or ij[1]<h-1}
    gone={ij for ij in internal if rng.randrange(3)<2}
    pref=[0]
    for q in labels:pref.append(pref[-1]+q)
    def depth(omit):
        best={}
        for delta in range(1,n-1):
            for i in range(n-1-delta):
                j=i+delta
                best[i,j]=max(best.get((i+1,j),0),best.get((i,j-1),0)) if (i,j) in omit else pref[j+1]-pref[i+1]
        return best
    was=depth(gone);now=depth(gone|removed)
    seen=Counter(tuple(sorted((labels[i],labels[j+1],was[i,j]-now[i,j]))) for i,j in pairs if was[i,j]!=now[i,j])
    assert seen==expected
    return (len(pairs),len({tuple(sorted(labels[i] for i in t)) for t in tr})==10)

if __name__=='__main__':
    rng=Random(823595);stats=Counter()
    for z in range(600):
        nc,na=rng.sample(range(2,10),2);l=2*rng.randrange(1,9);n=nc+na+l
        triples=list(combinations(range(n),3));rng.shuffle(triples);tr=[];used=set()
        for e in triples:
            pairs=set(combinations(e,2))
            if not pairs&used and rng.randrange(7):tr.append(e);used|=pairs
        assert len(used)==3*len(tr)
        b,c,a=sorted(rng.sample(range(1,40),3))
        out=trial(nc,na,l,tr,(c,a,b),rng)
        if out:
            cells,ten=out;stats.update(geometrias=1,columnas=cells,diez_tipos=int(ten))
    print(dict(stats))
