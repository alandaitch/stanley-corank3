"""Ensayo de módulos por parejas para filas de dos colores."""
from itertools import accumulate,product
from functools import lru_cache
from collections import Counter
def choices(k,m):
    return [(t,s,v) for t in range(min(k,m)+1) for s in range((k-t)//2+1) for v in range((m-t)//2+1)]
def seq(k,m,sets,B,C):
    Bfirst=False; t,s,v=sets;M=B+C;u=min(k,m);r=max(0,2*((u-1)//2))
    e=min(2*(t//2),r);out=[M]*e
    q=(r-e)//2;sb=min(q,s);vc=min(q,v)
    for i in range(q):
        out+=([2*C] if i<vc else [C,C])+([2*B] if i<sb else [B,B])
    t-=e;s-=sb;v-=vc
    k-=r+t;m-=r+t
    if Bfirst:
        out += [2*B]*s+[B]*(k-2*s)+[M]*t+[C]*(m-2*v)+[2*C]*v
    else:
        singles=m-2*v
        target=2-t
        put=min(v, target//2)
        rem=min(singles,target-2*put)
        if rem+put*2<target and put<v:put+=1
        out += [C]*rem+[2*C]*put+[M]*t+[2*B]*s+[B]*(k-2*s)+[C]*(singles-rem)+[2*C]*(v-put)
    return tuple(accumulate(out))[:-1]
def transitions(n=8):
    stats=Counter();samples={}
    for B,C in ((3,1),(3,2),(5,4),(11,3)):
        for k,m in product(range(1,n+1),repeat=2):
            old={p:seq(k,m,p,B,C) for p in choices(k,m)}
            new={p:seq(k-1,m,p,B,C) for p in choices(k-1,m)}
            for P,a in old.items():
                for Q,b in new.items():
                    if Q[0]>P[0]:continue
                    bad=next((u for u in b if not any(u<=v<=u+B for v in a)),None)
                    if bad is None:stats['ok']+=1;continue
                    # classify on the lower row: position relative to modular prefix.
                    r=max(0,2*((min(k,m)-1)//2));rr=max(0,2*((min(k-1,m)-1)//2))
                    t1=P[0]-min(2*(P[0]//2),r);t2=Q[0]-min(2*(Q[0]//2),rr)
                    case=((k>m)-(k<m),'module' if bad<r*(B+C) else 'tail',t1,t2)
                    stats[case]+=1
                    if case not in samples:samples[case]=(B,C,k,m,P,Q,a,b,bad)
    print('success',stats.pop('ok'),'fail',sum(stats.values()))
    for key,ct in stats.most_common():print(ct,key,samples[key])
if __name__=='__main__':transitions()
