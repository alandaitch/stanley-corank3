"""Verifica directamente dos emparejamientos con las guardas en ciclos separados."""
from random import Random
from ciclo_guardas import arc_seed


def trial(weights,a,b,first):
    N=a[-1];M=b[-1];A=a[:-1];D=b[:-1]
    pos={v:i for cycle in (a,b) for i,v in enumerate(cycle)}
    order=[first];cuts={0:[],1:[]}
    for arc in arc_seed(A,first):
        i=pos[arc[0]];j=pos[arc[-1]]
        l=a[i-1];r=a[j+1]
        cuts[(i-1)%2].append(set(arc)|{l})
        cuts[j%2].append(set(arc)|{r})
        if len(arc)==len(A):break
        if l==N: order += [r,a[j+2]]
        elif r==N: order += [l,a[i-2]]
        else: order += sorted([l,r],key=weights.__getitem__)
    root=len(D)//2;order.append(D[root])
    for j in range(1,root+1):
        v=D[root-j:root+j+1];i=pos[v[0]]
        order+=sorted([v[0],v[-1]],key=weights.__getitem__,reverse=True)
        cuts[i%2].append(set(a)|set(v[:-1]))
        cuts[(i+1)%2].append(set(a)|set(v[1:]))
    assert set(order)==set(A+D) and len(order)==len(A+D)
    for c,seq in cuts.items():
        pairs=[set(cyc[k:k+2]) if k+1<len(cyc) else {cyc[k],cyc[0]}
               for cyc in (a,b) for k in range(c,len(cyc),2)]
        prev=set()
        for j,s in enumerate(seq):
            assert prev<=s and s-prev in pairs
            lo=order[:2*j+2];hi=order[:2*j+1]+[N]
            for h in range(1,max(weights)+1):
                cnt=lambda z:sum(weights[t]>=h for t in z)
                assert cnt(lo)<=cnt(s)<=cnt(hi)
            prev=s
    return 2*len(cuts[0])

if __name__=='__main__':
    rng=Random(77741);systems=checks=0
    for n in range(2,18,2):
        for m in range(2,18,2):
            for _ in range(20):
                size=n+m;labels=list(range(size-2));rng.shuffle(labels)
                a=labels[:n-1]+[size-2];b=labels[n-1:]+[size-1]
                w=list(range(1,size+1))
                checks+=trial(w,a,b,rng.choice(a[:-1]));systems+=1
    print('Sistemas',systems,'niveles de corte',checks)
