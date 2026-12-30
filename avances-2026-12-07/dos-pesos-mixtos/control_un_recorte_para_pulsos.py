"""Control auxiliar de URPP1 por filas y evaluaciones algebraicas."""
from collections import Counter
from random import Random

rng=Random(31122026)
def prod(s,t):
    return Counter(i+j for i in range(s) for j in range(t))

def check(a,q,r):
    l=a*q+r
    D=a+l-2
    pos={(a+r,2*a),(2*a,l),(3*a,l)}
    y=2*a
    layers=[a]*(q-2-r)+[a+1]*r
    rng.shuffle(layers)
    for t in layers:
        y+=t
        pos.add((a,y))
    assert y==l
    full={(x,y+d) for x,y in pos for d in (0,l)}
    Q=Counter()
    row=[10**9]*(3*a+2)
    for y in range(2*l,0,-1):
        for x in reversed(range(1,3*a+1)):
            row[x]=0 if (x,y) in full else 1+min(row[x],row[x+1])
            if y in (l,2*l):
                assert row[x]<a
            assert row[x]<=D
            Q[row[x]]+=1
    assert all(Q[j]==2*len(pos)*(j+1) for j in range(a))
    ref=prod(a,l)
    cut=prod(r,2*a)
    ref.subtract({j+(q-1)*a:n for j,n in cut.items()})
    assert ref+prod(a,l-a)==prod(a,q*a)+prod(a,(q-1)*a)
    want=ref.copy()
    want.update(prod(a,l))
    want.update(prod(a+r,2*a))
    for h in layers:want.update(prod(a,h))
    for j in range(D+1):
        assert 2*want[j]==Q[j]
    F=[0,0]+[rng.randint(-130,170) for _ in range(D+1)]
    for i in range(1,q+2):
        F[i*a]=i*F[a]-i*(i-1)//2
    F[l+a]=F[l]+F[a]
    def w(v):
        return sum((F[j+2]-2*F[j+1]+F[j])*n for j,n in v.items())
    assert w(prod(a,l))==0
    assert w(ref)==-2*q+1-w(prod(a,l-a))
    return sum(Q.values())

if __name__=="__main__":
    counts=[check(a,q,r) for a in range(2,16) for q in [10*a,10*a+7] for r in range(1,a)]
    print("Bloques dobles",len(counts),"celdas",sum(counts))
