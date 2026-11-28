"""Comprueba la pared inicial y cada paso con un punto excepcional adicional."""
from itertools import product,accumulate
from collections import Counter
from random import Random
from plano_recta import complete,cadenas,ideal,href


def check(q,b,A,rng):
    n=q*q;p=0
    core=set(range(n))-{p};L=set(range(n,n+q+1));lines=[L];AG=[]
    for m in range(q+1):
        for r in range(q):
            g={q*x+y for x in range(q) for y in range(q) if (x if m==q else (y-m*x)%q)==r}
            lines.append(g|{n+m});AG.append(g)
    cores=complete([J&core for J in AG if len(J&core)>2],core)
    C,k=cadenas(n-1,cores,Counter());G=ideal(n-1,k,C,return_elements=True)
    G={(b*x+s,b*z+t,b*y+u) for x,y,z in G for s,t,u in product(range(b),repeat=3)}
    def add(gs,G,h):
        E={(x,y) for c in list(accumulate(gs))[:-1] for x in range(sum(gs)-c) for y in range(c)}
        assert all((x,y) in E for x,y,z in G)
        return {(x,y,z+h) for x,y,z in G}|{(x,y,j) for x,y in E for j in range(h)}
    G=add([(q-1)*b]*(q+1),G,A)
    weights=[rng.randint(1,7) for _ in L];prev=0
    for h in weights:
        gs=([prev] if prev else [])+[A+(q-1)*b]+[q*b]*(q-1)
        G=add(gs,G,h);prev+=h
    w=[A]+[b]*(n-1)+weights;hh=Counter(map(sum,G))
    assert [hh[j] for j in range(sum(w)-2)]==href(lines,w)
    return len(G)
if __name__=='__main__':
    r=Random(1415);total=0
    for q in (2,3,5):
        for b in (1,2):
            for gap in (0,4):
                total+=check(q,b,(q-1)*b+gap,r)
    print('ensayos',12,'monomios',total)
