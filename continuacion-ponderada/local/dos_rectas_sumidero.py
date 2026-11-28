"""Ensaya dos elecciones de orden para una pila sobre dos rectas y un punto."""
from rev_dos_bloques import *
from itertools import accumulate
rng=Random(57281)
def check(a,b,c,free,mode):
    m=len(a);n=2*m+len(free)+1
    last=n-1;L=set(range(m));T=set(range(m,last));N=L|T|{last}
    flats=lines(n,[L,T]+[{i,m+i,last} for i in range(m)])
    w=a+b+free+[c]
    extra=list(range(2*m,last))
    if mode=='fin':
        order=sorted(range(m),key=lambda i:a[i]);assert all(a[x]>=c for x in order[1:])
    else:
        order=sorted(range(m),key=lambda i:(-b[i],-a[i]))
        assert all(0<=b[x]-b[y]<=a[y] for x,y in zip(order,order[1:]))
    live=N.copy();prev=None;z=0;ideal=set()
    for s,x in enumerate(order+[last]):
        live.remove(x)
        if x==last:seq=extra+[m+j for j in order]
        elif mode=='fin':seq=extra+[m+j for j in order]
        else:seq=extra+[m+x]+[m+j for j in order if j!=x]
        if x==last and mode!='fin':seq=extra+[m+order[-1]]+[m+j for j in order[:-1]]
        groups=[{p,last} if x!=last and p==m+x else {p} for p in seq]
        if live&L:groups.append(live&L)
        assert {frozenset(g) for g in groups}=={g&live for g in flats if x in g and g&live}
        cut=list(accumulate(sum(w[v] for v in g) for g in groups))[:-1];W=sum(w[v] for v in live)
        if prev is not None:assert all(any(d<=u<=d+w[x] for u in prev) for d in cut)
        for d in cut:ideal.update(product(range(W-d),range(d),range(z,z+w[x])))
        z+=w[x];prev=cut
    assert live==T
    W=sum(w);cf=Counter({0:1})
    for f in flats:cf[W-sum(w[j] for j in f)]-=1
    for i,u in enumerate(w):cf[W-u]+=sum(i in f for f in flats)-1
    h=tuple(sum(v*comb(j-i+2,2) for i,v in cf.items() if i<=j) for j in range(W-2))
    test_ideal(ideal,h);return len(ideal)
if __name__=='__main__':
    st=Counter()
    for r in range(90):
        m=rng.randrange(2,8);z=rng.randrange(1,8)
        extras=[rng.randrange(1,6) for _ in range(rng.randrange(4))]
        if r%2==0:
            a=[rng.randrange(z,z+5) for _ in range(m)];a[0]=rng.randrange(1,z+1)
            b=[rng.randrange(1,9) for _ in range(m)];mode='fin'
        else:
            b=sorted([rng.randrange(1,9) for _ in range(m)],reverse=True)
            a=[rng.randrange(1,8)]+[rng.randrange(max(1,b[i-1]-b[i]),10) for i in range(1,m)]
            mode='inicio'
        st[mode]+=1;st['monomios']+=check(a,b,z,extras,mode)
    print(dict(st))
