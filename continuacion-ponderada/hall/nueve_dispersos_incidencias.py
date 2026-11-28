"""Reconstruye ambas escaleras extremas con pesos y contaminación verdaderos."""
from itertools import accumulate,combinations
from functools import cache
from random import Random
from collections import Counter
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes


def haz(T,S,A):
    sub=[(l-{A})&S for l in T if A in l and (l-{A})&S]
    uni=set().union(*sub)
    return sub+[frozenset({p}) for p in sorted(S-uni)]


def cono(A,d,B,e):
    return 2*len(A)+d<=2*len(B)+e and all(sum(x>=j for x in A)<=sum(x>=j for x in B) for j in range(9))


def cert(T):
    @cache
    def paso(S,q):
        if len(S)<=1:return tuple(S)+(q,)
        for p in sorted(S,reverse=True):
            pos=[]
            for G in haz(T,S,q):
                mark=int(len(G)==1 and not any(q in l and bool(l&G) for l in T))
                if not cono(G,mark,{p},1):pos.append((G,mark))
            if len(pos)>2:continue
            prev=haz(T,S-{p},p)
            opt=[{i for i,B in enumerate(prev) if cono(G,e,B|{p},0)} for G,e in pos]
            if any(not s for s in opt) or (len(opt)==2 and len(set.union(*opt))<2):continue
            h=paso(S-{p},p)
            if h:return h+(q,)
        return None
    for q in range(9):
        h=paso(frozenset(range(9))-{q},q)
        if h:return h
    return None


def case(r,st,t):
    A=set(range(9));F=set(range(9,9+r.randrange(4,12)));U=A|F;T=[];u=set();L=[]
    def add(s):
        h=frozenset(s);ps=set(combinations(sorted(h),2))
        if ps&u:return False
        L.append(h);u.update(ps);return True
    possibles=list(combinations(sorted(A),3));r.shuffle(possibles)
    for s in possibles:
        if len(T)==t:break
        if add(s):T.append(frozenset(s))
    order=cert(tuple(T));assert order
    mix=list(combinations(sorted(U),3));r.shuffle(mix)
    for s in mix:
        if set(s)<=A:continue
        if (set(s)&A or r.randrange(3)==0) and r.randrange(3)==0:add(s)
    L+=[frozenset(k) for k in combinations(sorted(U),2) if k not in u]
    w=dict(enumerate(sorted(r.randrange(2,18) for a in A)))|{b:1 for b in F}
    W=len(F);G=[(x+1,y+1,W-2-x-y) for x in range(W-2) for y in range(W-2-x)]
    alt=[c for c in G if c[2]%2];r.shuffle(alt);rem=set(alt[:sum(len(l)==3 and l<=F for l in L)])
    G=[g for g in G if g not in rem];S=set(F);prev=[]
    for q in order:
        v=sorted((sum(w[j] for j in l&S) for l in L if q in l and l&S),reverse=True)
        mids=v[2:];r.shuffle(mids);parts=[v[0],*mids,v[1]];cuts=list(accumulate(parts))[:-1]
        assert all(any(x<=c<=W-y for c in cuts) for x,y,z in G)
        if prev:
            assert max(v[2:],default=0)<=ww+1
            assert v[0]<=prev[0]+ww and v[1]<=prev[1]+ww
        prev=v;ww=w[q];G=[(x,y,z+ww) for x,y,z in G]+[(c,W-c,ww) for c in cuts]
        W+=ww;S.add(q)
    H=volumeboxes(G,W);assert H==ranked(L,w,U)
    st.update(espacios=1,pasos=9,monomios=sum(H),triples_internas=len(T),
              ordenes_con_inversion=sum(a>b for a,b in zip(order,order[1:]))>=2)
def main():
    r=Random(712855);st=Counter()
    for i in range(150):case(r,st,i%7)
    print(dict(st))
if __name__=='__main__':main()
