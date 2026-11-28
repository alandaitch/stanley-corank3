"""Pares del rayo mayor y familia auténtica que satura la constante asintótica."""
from itertools import combinations
from math import comb
from collections import Counter
from random import Random

def caso(gs,pre,rng,randomize,st):
    rays=[];rows=[];N=1
    for g in gs:rays.append(tuple(range(N,N+g)));N+=g
    points=range(N);used={}
    def add(line):
        t=frozenset(line);ps=list(combinations(sorted(t),2))
        if any(e in used for e in ps):return False
        rows.append(t)
        for pair in ps:used[pair]=len(rows)-1
        return True
    for ray in rays:assert add((0,*ray))
    for l in pre:assert add([rays[g][i] for g,i in l])
    if randomize:
        for _ in range(300):
            rs=rng.sample(range(len(gs)),rng.randint(2,min(9,len(gs))))
            add([rng.choice(rays[i]) for i in rs])
    for p in combinations(points,2):
        if p not in used:assert add(p)
    assert len(used)==comb(N,2)
    E=[g for g in rows if 0 not in g];e=len(E);r,B,*_=gs;V=sum(gs)-r
    assert max(gs)==r and max(gs[1:])==B
    if max(map(len,E),default=0)<=2:return None
    J=max(map(len,E))-2;S=sum(comb(g,2) for g in gs[1:])
    major=set(rays[0]);good=sum(comb(len(l)-2,2) if len(l)>=4 else 0 for l in E if l&major)
    good+=sum(comb(len(l),2)+1 for l in E if not l&major)
    assert e==r*V-comb(V,2)+S+good and good>=comb(J,2) and J<=V-B
    margin=e+S-V*(B-1)-(V//2+comb(J,2)+J-1)
    assert 2*margin>=2*V*r-V*V-2*B*(V-B)+2
    if 4*r>=3*V:assert margin>=0
    st.update(geometrias=1,pares=len(used),cumplen_tres_cuartos=4*r>=3*V)
    return e,margin
def main():
    rng=Random(4194);st=Counter();nf=0
    for k in range(180):
        small=sorted((rng.randint(1,7) for _ in range(rng.randint(2,12))),reverse=True)
        V=sum(small);r=rng.randint(small[0],V+5)
        caso([r,*small],[],rng,True,st)
    for m in range(4,47):
        r=3*m//2-2
        ls=[[(j+2,0) for j in range(m)]]+[[(0,(i+j)%m),(1,i),(j+2,0)] for i in range(m) for j in range(m)]
        e,margin=caso([r,m]+[1]*m,ls,rng,False,st)
        assert e==2*r*m-m*m+1 and margin==2*r*m-3*m*m+2*m+1 and margin<0
        nf+=1
    print(dict(st),'testigos de margen negativo',nf)
if __name__=='__main__':main()
