"""Control de prefijo constante y una parte máxima variable, sin relleno."""
from collections import Counter
from random import Random
from itertools import combinations
from rev_pegado_masa_cinco import lines_on,rank,cuts,stack,seed
from recta_y_centro import check_h

def run(w,L,rng):
    Q=[v for v,a in enumerate(w) if a==1];heavy=set(range(len(w)))-set(Q)
    u=min(w[p] for p in heavy);S=set(range(len(w)));D=u+2;st=Counter(geometrias=1)
    def groups(q):
        A=[set(g)-{q} for g in lines_on(S,L) if q in g];rng.shuffle(A);A.sort(key=lambda g:-sum(w[i] for i in g))
        return A[1:]+A[:1]
    rows=[]
    while heavy:
        cand=[]
        for q in sorted(heavy):
            G=groups(q);arr=[sum(w[i] for i in g) for g in G];large=[v for v in arr if v>=D]
            if any(v>2*u+1 for v in arr) or sum(v>D for v in arr)>1:return None
            score=(len(large),w[q]+min(large or [0]),rng.randrange(10000))
            cand.append((score,q,G))
        sc,q,G=min(cand);rows.append((q,G,sc[0]));S.remove(q);heavy.remove(q)
    state=None;W=len(S);last=None;raw=list(S);old=None
    for q,G,large in rows[::-1]:
        prev=raw[:];raw.append(q);c=cuts(G,w)
        if old is not None:
            for x in old:
                assert any(x<=v<=x+amount for v in c);st['cortes']+=1
            if large>last:st['subidas']+=1
            if large==1 and last==0:st['primera_grande']+=1
        old=c;amount=w[q];last=large
        if rank(raw,L)<3:W+=amount;continue
        if state is not None:state,num=stack(state,c,W,w[q])
        elif rank(prev,L)==3:state,num=seed(prev,raw,q,w,L,rng,G,max_length=6)
        else:state=[(v,W-v,w[q]) for v in c];num=0
        lv={x:j for j,x in enumerate(raw)}
        true=[[lv[i] for i in l] for l in lines_on(raw,L) if len(l)>=3]
        st['monomios']+=check_h(state,len(raw),true,[w[x] for x in raw]);st['ventanas']+=num
        W+=amount
    return st

def main():
    rng=Random(271233);stats=Counter()
    for i in range(1300):
        n=rng.randrange(6,18);s=rng.randrange(2,n-1);u=rng.randrange(2,5)
        w=[1]*s+[u]+[rng.randrange(u,min(u+3,2*u+2)) for j in range(n-s-1)]
        L=[];used=set()
        for j in range(10*n):
            l=sorted(rng.sample(range(n),rng.randrange(3,min(6,n)+1)));edges=set(combinations(l,2))
            if not edges&used and all(sum(w[v] for v in l)-w[q]<=2*u+1 for q in l if w[q]>=u):
                used|=edges;L.append(l)
        if rank(range(n),L)==3:
            out=run(w,L,rng)
            if out:stats.update(out)
    print(dict(stats));assert stats['subidas']>100
if __name__=='__main__':main()
