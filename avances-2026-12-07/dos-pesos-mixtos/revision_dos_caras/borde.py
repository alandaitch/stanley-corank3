"""Control de dos rectas que cubren todos los puntos. Ningún humano revisó este texto."""
from math import comb
from itertools import product
from collections import Counter
import signal
signal.alarm(20)
if not __debug__:raise SystemExit('Activar comprobaciones')

def series(v,K,q):
    h=[0]*(v-2)
    for j in range(v-2):
        count=comb(v,j)-comb(K,v-j)-comb(q+1,v-j)
        for t in range(j,v-2):
            h[t]+=count*(-1)**(t-j)*comb(v-3-j,t-j)
    return h

def test(K,q):
    v=K+q
    D=v-5
    a=q-2
    b=K-3
    assert a+b==D
    h=series(v,K,q)
    if a==0:
        assert h[-1]==2*(v-3)
        return 0
    G={(x,y+1,z+1) for x,y in product(range(a),range(b)) for z in range(D-x-y+1)}
    G.remove((0,1,D+1))
    for x in range(v-2):
        for t in range(v-2-x):
            G.add((x,t,0))
            G.add((x,0,t))
    assert Counter(map(sum,G))==dict(enumerate(h))
    for x,y,z in G:
        assert not x or (x-1,y,z) in G
        assert not y or (x,y-1,z) in G
        assert not z or (x,y,z-1) in G
        assert x+y+z==v-3 or (x+1,y,z) in G or (x,y+1,z) in G or (x,y,z+1) in G
    return len(G)

sizes=[test(K,q) for K in range(5,26) for q in range(2,K)]
print('Ideales',sum(x>0 for x in sizes),'monomios',sum(sizes),'obstrucciones',sizes.count(0))
