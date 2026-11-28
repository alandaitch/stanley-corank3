"""Guardas en el mismo ciclo, sin imponer un primer punto local."""
from random import Random


def construct(w,M,N):
    n=len(w);S=(M+n//2)%n;low=set(range(n))-{M,N}
    # Un desempate global mantiene el sustituto mientras siga disponible.
    rank=lambda v:(w[v],v)
    caps=[N,M];order=[];cuts=[[],[]]
    current={S}
    for d in range(1,n//2):
        l,r=(S-d)%n,(S+d)%n
        if N in current:
            real=(current-{N})|{max(low-current,key=rank)}
        else:real=set(current)
        order.extend(real-set(order))
        assert len(real)==len(order)==2*d-1
        # K+l empieza con arista l--(l+1); K+r usa el color opuesto.
        cuts[l%2].append(current|{l})
        cuts[l%2^1].append(current|{r})
        nxt=current|{l,r}
        if d==n//2-1:next_real=low
        elif N in nxt:next_real=(nxt-{N})|{max(low-nxt,key=rank)}
        else:next_real=nxt
        new=next_real-real
        assert new
        order.append(min(new,key=rank))
        current=nxt
    assert set(order)==low and len(order)==len(set(order))
    for c,seq in enumerate(cuts):
        old=set()
        for j,g in enumerate(seq):
            delta=g-old;assert len(delta)==2 and any({q,(q+1)%n}==delta and q%2==c for q in delta)
            for v in w:
                a=sum(w[x]>=v for x in order[:2*j+2]);z=sum(w[x]>=v for x in g)
                b=sum(w[x]>=v for x in order[:2*j+1]+[N])
                assert a<=z<=b
            old=g
    return order


if __name__=='__main__':
    rng=Random(40962);trials=steps=0
    for n in range(4,56,2):
        for _ in range(40):
            w=list(range(n));rng.shuffle(w);M=w.index(n-1);N=w.index(n-2)
            order=construct(w,M,N)
            assert order[0] in ((M+n//2)%n,w.index(n-3))
            trials+=1;steps+=len(order)
    print('Vueltas',trials,'ventanas por color',steps)
