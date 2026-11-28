"""Busca violaciones de la cota y calcula los parámetros de planos proyectivos genuinos."""
from itertools import combinations,product
from random import Random
from collections import Counter

def cuenta(ap):
    I=set()
    for x,y,z in ap:I.update(product(range(x+1),range(y+1),range(z+1)))
    def near(q,i,d):return tuple(x+(d if j==i else 0) for j,x in enumerate(q))
    border={near(v,i,1) for v in I for i in range(3)}-I
    mins=[v for v in border if all(v[i]==0 or near(v,i,-1) in I for i in range(3))]
    top=[v for v in I if all(near(v,i,1) not in I for i in range(3))]
    return len(mins),len(top)

def pg(q):
    P=[u for u in product(range(q),repeat=3) if next((a for a in u if a),None)==1]
    L=[{v for v in P if sum(i*j for i,j in zip(v,n))%q==0} for n in P]
    pc=Counter(t for l in L for t in combinations(sorted(l),2))
    assert len(pc)==len(P)*(len(P)-1)//2 and all(v==1 for v in pc.values())
    T=1-len(P)+sum(len(l)-1 for l in L);mu=(T+6)//2
    print('q',q,'puntos',len(P),'rectas',len(L),'tipo',T,'generadores necesarios',mu)
def main():
    rng=Random(79950);stat=Counter()
    for rep in range(1200):
        deg=rng.randrange(1,12);cand=[(a,b,deg-a-b) for a in range(deg+1) for b in range(deg-a+1)]
        if rep%2:ap=rng.sample(cand,rng.randint(1,len(cand)))
        else:ap=[tuple(rng.randrange(7) for j in range(3)) for u in range(rng.randrange(1,14))]
        mu,t=cuenta(ap);assert t<=2*mu-5
        stat['ideales']+=1;stat['igualdades']+=t==2*mu-5
    print(dict(stat))
    for q in (2,3,5,7,11):pg(q)
if __name__=='__main__':main()
