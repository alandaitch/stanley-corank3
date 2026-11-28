"""Recupera las cajas por sumas de sufijos, desde una semilla con rayo completo."""
from itertools import accumulate
from collections import Counter
from random import Random
from rev_lapiz_transversal import verification

def simulate(rng,st):
    w=[rng.randint(1,7),rng.randint(0,6),rng.randint(0,6),rng.randint(0,6)]
    def pt(v):w.append(v);return len(w)-1
    p,c,a0,b0=range(4);priv=[pt(rng.randint(1,5)) for _ in range(rng.randint(1,5))]
    seed=[a0,p,*priv,b0];K=sum(w[v] for v in seed)
    base=[(t,K-t,w[c]) for t in list(accumulate(w[i] for i in seed))[:-1] if 0<t<K and w[c]]
    R0=set(seed);L={a0,c};T={b0,c};rays=[R0]
    before=[[[p],[b0],*([i] for i in priv),[a0,c]],[[p],[a0],*([i] for i in priv),[b0,c]]]
    def cut(pieces):
        s=list(accumulate(sum(w[i] for i in f) for f in pieces))
        return [z for z in s[:-1] if 0<z<s[-1]]
    n=rng.randint(2,7);history=[];allA=0;allB=0
    for k in range(n):
        old=sum(w);a=pt(rng.randint(0,7));b=pt(rng.randint(0,7));L.add(a);T.add(b);rays.append({p,a,b})
        gr=[[f[:] for f in line] for line in before]
        for i,(v,u) in enumerate(((a,b),(b,a))):
            before[i][-1].append(v);before[i].insert(1,[u])
        history.append((a,b,old,gr))
        allA+=w[a];allB+=w[b]
    boxes=[(x+allA,y+allB,z) for x,y,z in base]
    aafter,bafter=allA,allB
    for a,b,wt,gr in history:
        aafter-=w[a];bafter-=w[b]
        for i in cut(gr[0]):
            if w[a]:boxes.append((aafter+w[a],bafter+w[b]+i,wt-i))
        for i in cut(gr[1]):
            if w[b]:boxes.append((aafter+w[a]+i,bafter+w[b],wt-i))
    verification(w,[L,T,*rays],boxes,st)
    a,b,_,gr=history[-1];first=[p,a,b];tail=[v for f in gr[0][1:] for v in f]
    for step in range(rng.randint(1,5)):
        old=sum(w);cuts=cut([first]+[[v] for v in tail])
        assert all(any(y<=r and z<=old-r for r in cuts) for x,y,z in boxes)
        z=pt(rng.randint(1,6));rays[-1].add(z)
        boxes=[(x+w[z],y,z0) for x,y,z0 in boxes]+[(w[z],r,old-r) for r in cuts]
        first.append(z)
        verification(w,[L,T,*rays],boxes,st)
    st['geometrias']+=1
if __name__=='__main__':
    r=Random(91815);s=Counter()
    for i in range(120):simulate(r,s)
    print(dict(s))
