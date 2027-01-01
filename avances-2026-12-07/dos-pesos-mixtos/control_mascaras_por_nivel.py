"""Máscaras. Pruebas por enumeración exacta, sin dependencias externas."""
from collections import Counter
from functools import lru_cache
from itertools import product,accumulate,permutations
from math import comb

def ceil(a,b):
    return (a+b-1)//b

def reach(n,ma,mb):
    # Pedidos por nivel b_j, desde cero hasta r. Se enumeran estados intermedios.
    masks=(ma,mb)
    m=ma+mb
    ranges=[range(n*v+1) for v in m]
    states=[tuple(accumulate((0,)+xs)) for xs in product(range(2),repeat=n-1)]
    def all_b(pref,left):
        i=len(pref)
        if i==len(m):
            if not left:yield pref
            return
        bound=min(ranges[i].stop-1,left)
        if i and i!=len(ma):bound=min(bound,pref[-1])
        for b in range(bound+1):
            yield from all_b(pref+(b,),left-b)
    def masks_ok(b):
        for j in range(1,len(m)):
            if j==len(ma):continue
            W=min(n-1,m[j]+len(m)-2)
            if m[j]*b[j-1]<m[j-1]*(b[j]+W):return False
        return True
    def hall(b):
        for J in product((0,1),repeat=len(m)):
            t=sum(u*v for u,v in zip(J,m))
            if sum(u*v for u,v in zip(J,b))>sum(min(i,t) for i in range(n)):
                return False
        return True
    wanted={v for v in all_b((),comb(n,2)) if masks_ok(v) and hall(v)}
    if not wanted:return 0,0,0
    @lru_cache(None)
    def transitions(cur,g,h):
        out=[]
        for nxt in states:
            z=[y-x for x,y in zip(cur,nxt)]
            if min(z)<0 or max(z)>h:continue
            b=[0]*len(m)
            for i in range(h):
                b[i+g*len(ma)]=sum(v>i for v in z)
            out.append((nxt,b))
        return out
    @lru_cache(None)
    def realizations(cur,word):
        if not word:return {(0,)*len(m)} if cur==states[-1] else set()
        g=word[0]
        rank=masks[g][0]+1-word.count(g)
        h=sum(a>=rank for a in masks[g])
        return {tuple(x+y for x,y in zip(b,c))
                for nxt,b in transitions(cur,g,h)
                for c in realizations(nxt,word[1:])}
    words=set(permutations((0,)*ma[0]+(1,)*mb[0]))
    for word in words:
        assert wanted<=realizations(states[0],word)
    return len(wanted),sum(v[len(ma)-1]>0 for v in wanted),len(wanted)*len(words)

def check_lemma():
    examples=[((2,1),(1,)),((2,1),(2,)),((3,1),(2,)),
              ((2,2,1),(1,)),((2,1),(2,1)),((3,2),(1,))]
    for n in range(3,8):
        print('estados',n,*(sum(v) for v in zip(*(reach(n,a,b) for a,b in examples))),flush=True)

def masked(K,n,z,marked):
    counts=[sum(q for h,q in z.items() if h>=v) for v in range(1,K)]
    cut=16*K
    kept=[max(0,q-1) if q>cut else 0 for q in counts]
    if marked:
        # Igualación de las frecuencias bajas por tandas hasta el siguiente empate.
        while max(kept)>cut:
            width=kept.count(kept[0])
            room=n-sum(counts)-counts[0]+sum(kept)+kept[0]
            steps=min(kept[0]-max([cut]+kept[width:]),room//(width+1))
            if not steps:break
            for i in range(width):kept[i]-=steps
    x=[v for v,(a,b) in enumerate(zip(counts,kept),1) for _ in range(a-b)]
    x=[0]*(n-len(x))+x
    assert len(x)==n and x[0]==0
    assert all(2*s<=(i+1)*u for i,(s,u) in enumerate(zip(accumulate(x),x)))
    return x,[y for y in kept if y]

def widths(K,n,c,bound):
    if not c:return [],[]
    b=[sum(c[j:]) for j in range(len(c))]
    I=[v+(j+1)*c[j] for j,v in enumerate(b)]
    m=[min(bound,ceil(I[0],n))]
    for j in range(1,len(b)):
        m.append(max(min(m[0],ceil(I[j],n)),
                     ceil(m[-1]*(b[j]+4*K),b[j-1]-m[-1])))
    assert all(x>=y>=1 for x,y in zip(m,m[1:]))
    assert all(v*n>=w-K for v,w in zip(m,I))
    return b,m

def verify(K,n,z,out):
    m=max(2,ceil(sum((h+1)*v for h,v in z[1].items()),n))
    remain=comb(n,2)-sum(comb(h+1,2)*v for Z in z for h,v in Z.items())
    assert remain>=0
    z[0][1]+=remain
    A,ca=masked(K,n,z[1],True)
    C,cc=masked(K,n,z[0],False)
    d=[r-a-c for r,(a,c) in enumerate(zip(A,C))]
    assert min(d)>=0 and 2*sum(d)>=n*max(d)
    freq=Counter(d)
    top=sorted((q for v,q in freq.items() if v),reverse=True)
    sums=[0]+list(accumulate(top))
    units=[]
    for c,bound in [(ca,m-1),(cc,n)]:
        b,w=widths(K,n,c,bound)
        if not b:continue
        out['deficit']+=int(w[0]*n<b[0]+c[0])
        out['estrecha']+=int(w[-1]<w[0])
        units.extend(zip(b,w))
        for i in range(1,len(w)):
            W=sums[min(len(sums)-1,w[i]+len(ca)+len(cc)-2)]
            assert w[i]*b[i-1]>=w[i-1]*(W+b[i])
    capacity=[0]
    tail=n
    for v in range(max(d)):
        tail-=freq[v]
        capacity.append(capacity[-1]+tail)
    assert sum(v for v,_ in units)==capacity[-1]
    # Cada duplicado de suma de topes se visita una vez por subconjunto.
    tests=[(0,0)]
    for demand,width in units:
        tests+=[(a+demand,t+width) for a,t in tests]
    for a,t in tests:
        assert a<=capacity[min(t,len(capacity)-1)]
    out['perfiles']+=1
    out['cortes']+=len(tests)

def check_profiles():
    for K in range(2,9):
        out=Counter()
        for n in (128*K*K,128*K*K+1,128*K*K+K-1):
            verify(K,n,[Counter(),Counter({K-1:n})],out)
            verify(K,n,[Counter(),Counter()],out)
            for h in range(1,K):
                for v in [1,16*K,16*K+1,n//K]:
                    u=Counter({K-1:v})
                    q=Counter({K-1:16*K})
                    u[1]+=n*n//7
                    q[h]+=n//2
                    verify(K,n,[q,u],out)
        print('K',K,sorted(out.items()),flush=True)
if __name__=='__main__':
    assert __debug__
    check_lemma()
    check_profiles()
