"""Vida de D″ para una clase triple. Simulación independiente y cotas de las uniones."""
from itertools import combinations
from collections import Counter
from math import comb
from random import Random
from dos_pesos_mixtos import lineas_completas

def audit(space,x,st):
    weights=[3 if x in L else 1 for L in space]
    masses=[len(L)+(2 if x in L else 0) for L in space];n=len(set().union(*space))+2
    rays=[L for L in space if x in L];outside=[L for L in space if x not in L]
    W=n-3;delta=sum(len(L)>=3 for L in outside);S=sum(max(len(L)-3,0) for L in outside)
    if delta<3:return
    best=max(masses);principal=next(i for i,w in enumerate(masses) if w==best);K=best;k=n-K
    J=max(z for i,z in enumerate(masses) if i!=principal)-2
    if not (J<k and len(outside)>=W+2):return
    e=len(outside);assert e>=k//2+comb(J,2)
    β=[sum(z>=j+2 for i,z in enumerate(masses) if i!=principal)-(len(rays)-1 if j==1 else 0) for j in range(1,J+1)]
    R=[sum(β[i:]) for i in range(J)];assert β[0]==delta
    if J>=2:assert R[1]==k+S
    assert R==sorted(R,reverse=True)
    for j in range(delta+2,J+1):assert R[j-1]<k
    if x in space[principal]:assert S<=k+comb(delta,2)-2*delta
    else:assert S<=K+k-2*delta-4+comb(delta-1,2)
    for i in range(3,J+1):
        z=β[i-2]
        assert R[i-1]-k<=comb(z,2)-(i-2)*z
    rows=[k]*K+list(range(k-1,0,-1));need=R[:];sub=0;rounds=0;first=None
    while any(need):
        while need and need[-1]==0:need.pop()
        v=len(need);assert len(rows)>v
        offers=[min(k,rows[v]+v-i) for i in range(v+1)]
        q=0
        while q<v and need[q]>=offers[q+1]:q+=1
        if first is None:first=q;assert q<=delta+1
        if v>=2 and need[1]>0:
            assert sub<delta
            if rounds==1:assert offers[2]>=k-2
            if rounds==2:assert offers[2]>=k-first-3
            if q>=2 and offers[2]<k:sub+=1
        assert all(a>b for a,b in zip(need,need[1:]))
        if q:del rows[:q+1]
        for i in range(q,v):
            for _ in range(1+(i==0)):
                c=next(h for h in rows[::-1] if h>=need[i]);rows.remove(c)
        need=[a-c for a,c in zip(need[:q],offers[1:])]
        rounds+=1
    st.update(espacios=1,primaria_por_p=x in space[principal],excede_vida_anterior=S>delta+3*comb(delta,2),
              rondas=rounds,niveles_subregulares=sub)


def main():
    r=Random(175342);st=Counter()
    for i in range(120):
        primary=r.randrange(11,32);delta=r.randrange(3,7);x=0
        nxt=1;long=[]
        if i%2==0:long.append((x,*range(nxt,nxt+primary)));nxt+=primary
        for _ in range(delta):
            size=r.randrange(4,primary+6)
            long.append(tuple(range(nxt,nxt+size)));nxt+=size
        if i%2:
            pick=[r.choice(L) for L in long];long.append((x,*pick))
        # Distintos rayos que atraviesan al menos dos rectas grandes.
        used=set().union(*(set(combinations(sorted(z),2)) for z in long))
        for _ in range(20):
            v=(x,*r.sample(range(1,nxt),r.randrange(2,5)))
            pr=set(combinations(sorted(v),2))
            if pr&used:continue
            used|=pr;long.append(v)
        audit(lineas_completas(nxt+r.randrange(3),long),x,st)
    for δ in range(3,151):
        for k in range(3*δ-1,δ*δ+δ+5):
            for t in (1,2,3):
                if t*(k-δ-2)>2*k-δ*δ-2*δ-3:continue
                assert t==1 and 2*δ*δ<2*k-7
    print(dict(st))
if __name__=='__main__':main()
