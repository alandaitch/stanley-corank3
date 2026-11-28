"""Alinea módulos cinco en lápices reales y reconstruye todas sus capas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from rev_pegado_masa_cinco import lines_on,seed,rank,stack,cuts
from recta_y_centro import check_h

def trial(w,L,rng):
    locs=set(range(len(w)));bg=[j for j in locs if w[j]==1];active=[j for j in locs if w[j]==2];large=list(locs-set(bg)-set(active))
    def row(S,q):
        return [set(g)-{q} for g in lines_on(S,L) if q in g]
    def weights(R):
        return [sum(w[i] for i in g) for g in R]
    if any(max(weights(row(locs,q)))>3 for q in large):return None
    S=set(bg+active)
    for q in active:
        k=Counter(weights(row(S,q)))
        if k[1]<k[4]:return None
    rows=[];S=set(bg+active)
    while active:
        rng.shuffle(active);rs={q:row(S,q) for q in active}
        critical=lambda q:sum(x>=4 for x in weights(rs[q]))
        q=min(active,key=critical);groups=rs[q];rng.shuffle(groups)
        A={v:[g for g in groups if sum(w[j] for j in g)==v] for v in range(1,6)}
        assert len(A[4])<=len(A[1])
        m=len(A[4]);tail=A[3]+A[2]+A[1][m:]
        data=A[5]+[g for z in zip(A[4],A[1][:m]) for g in z]+tail
        assert len(data)==len(groups) and sum(map(len,data))==len(S)-1
        rows.append((q,data,m+len(A[5]),m));active.remove(q);S.remove(q)
    rows=rows[::-1];S=set(bg)|{p for p,_,_,_ in rows};rng.shuffle(large)
    for q in large:S.add(q);rows.append((q,row(S,q),0,0))
    S=bg[:];W=len(S);state=None;last=None;oldc=None;st=Counter(geometrias=1)
    for q,G,t,m in rows:
        prev=S[:];S.append(q)
        if last is not None and t==last+1:
            st['subidas']+=1
            if sum(w[i] for i in next(z for z in G if oldp in z))==4:st['subidas_por_cuatro']+=1
        last=t;oldp=q
        c=cuts(G,w)
        if oldc is not None:
            for s in oldc:assert any(s<=b<=s+oldw for b in c)
        oldc=c;oldw=w[q]
        if rank(S,L)<3:W+=w[q];continue
        if state is not None:state,win=stack(state,c,W,w[q])
        elif rank(prev,L)==3:state,win=seed(prev,S,q,w,L,rng,G,max_length=6)
        else:state=[(b,W-b,w[q]) for b in c];win=0
        X={a:j for j,a in enumerate(S)};L0=[[X[a] for a in l] for l in lines_on(S,L) if len(l)>=3]
        st['monomios']+=check_h(state,len(S),L0,[w[i] for i in S])
        st['ventanas']+=win;st['filas']+=1;W+=w[q]
    return st

def main():
    rng=Random(58234);st=Counter()
    for c in range(1000):
        n=rng.randrange(6,19);s=rng.randrange(2,n);w=[1]*s+[2]*(n-s)
        if c%7==0 and n-s>1:w[-1]=3
        L=[];taken=set()
        for _ in range(15*n):
            t=rng.randint(3,min(6,n));g=tuple(sorted(rng.sample(range(n),t)));e=set(combinations(g,2))
            if not taken&e and sum(w[i] for i in g)<=min([7]+[w[j]+3 for j in g if w[j]>=3]):
                L.append(g);taken|=e
        if rank(range(n),L)==3:
            res=trial(w,L,rng)
            if res:st.update(res)
    print(dict(st));assert st['subidas_por_cuatro']>5
if __name__=='__main__':main()
