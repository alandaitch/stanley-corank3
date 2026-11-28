"""Control de pared exacta y de franjas para tres clases menores colineales."""
from rev_dos_bloques import *
from itertools import accumulate
from math import comb
from pathlib import Path
from collections import Counter
from random import Random
rng=Random(734811)
def level(d):return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def kids(u):return {(u[0]+1,u[1],u[2]),(u[0],u[1]+1,u[2]),(u[0],u[1],u[2]+1)}
def read_cert():
    case={}
    p=Path(__file__).resolve().parents[1]/'hall'/'pared_exacta_tres.cert'
    for ln in p.read_text().splitlines():
        h,q,c,t,mask=ln.split();h,q,c,t=map(int,(h,q,c,t));D=h-3
        top=level(D);R={v for j,v in enumerate(top) if int(mask,16)>>j&1}
        F={(3*i,D-3*i,0) for i in range(c)}
        assert len(R)==3*q+t and (not c or {u for u in R if u[2]==0}==F)
        orphan={u for u in level(D-1) if kids(u)<=R}
        assert len(orphan)==q and all(kids(u)-orphan for u in level(D-2))
        case[h,q,c]=R
    goals=set()
    for h in (3,4,5,6,7,8,10,12,14):
        for N in (h-1,h):
            for X in range(1,min(3*(N//3),comb(N,2)//3)+1):
                for q in range(h*((h-1)//3)//4+1):
                    if X+2*q<=comb(h,2)//3:goals.add((h,q,(X+2)//3))
    assert goals=={v for v in case if v[2]}
    print('Paredes prescritas verificadas',len(goals),flush=True)
    return case
def check(L,h,A,b,cert,stats):
    H=set(range(h));U=set(range(h,h+3));ct=Counter((len(f&H),len(f&U)) for f in L if len(f)>2)
    if any(H<=f for f in L):return
    X=ct[3,1];T=ct[2,1];P=ct[1,3];N=h-P;c=(X+2)//3;q=ct[4,0];t=ct[3,0]+X
    D=h-3;top=set(level(D));F={(3*i,D-3*i,0) for i in range(c)}
    if not c:J=allowed(H,L)
    else:
        if (h,q,c) in cert:
            R=cert[h,q,c];orph={u for u in level(D-1) if kids(u)<=R}
        else:
            cand=[u for u in level(D-1) if u[0]%2==0 and u[2]%2]
            orph=set(rng.sample(cand,q));R=F|{u for u in top if u[2]%2}|set().union(*(kids(u) for u in orph))
        need=F|set().union(*(kids(u) for u in orph));cut=need|set(rng.sample(sorted(R-need),3*q+t-len(need)))
        assert {u for u in cut if u[2]==0}==F
        J={(i+1,i+j+2) for i,j,k in top-cut}
    lost={};slots=[];guard=[]
    for box in range(c):
        i=3*box+1;d=min(3,X-3*box)
        for j in range(h,h+d):lost[i,j]=2*A;lost[i+1,j]=A
        slots.extend((i,j) for j in range(h+d,h+3));guard.append((i+2,h))
    rest=N-3*c;assert rest>=0
    for v in range(rest//2):
        i=3*c+2*v+1;slots.extend((i,j) for j in range(h,h+3));guard.append((i+1,h))
    if rest%2:guard.append((N,h))
    if X:slots.extend((i,j) for i,j in guard if i<j)
    assert T<=len(slots)
    for key in slots[:T]:lost[key]=A
    if P:lost[h,h+1]=b;lost[h,h+2]=2*b
    w=[A]*h+[b]*3;prefix=[0,*accumulate(w)];n=h+3;W=sum(w)
    keep={(i,j) for i in range(1,n) for j in range(i+1,n) if ((i,j) in J and j<h) or (i<=h<=j and (i,j) not in lost)}
    for i in range(1,h+1):
        for j in range(max(i+1,h),n):
            Hmax=max((prefix[b]-prefix[a] for a,b in keep if i<=a<b<=j),default=0)
            assert prefix[j]-prefix[i]-Hmax==lost.get((i,j),0)
    I=set()
    for i,j in keep:I.update(product(range(prefix[i]),range(prefix[j]-prefix[i]),range(W-prefix[j])))
    cf=Counter({0:1})
    for f in L:cf[W-sum(w[x] for x in f)]-=1
    for i,a in enumerate(w):cf[W-a]+=sum(i in f for f in L)-1
    ref=tuple(sum(v*comb(j-i+2,2) for i,v in cf.items() if i<=j) for j in range(W-2))
    test_ideal(I,ref);stats['espacios']+=1;stats['monomios']+=len(I);stats['HHHL']+=X;stats['HHL']+=T;stats['HLLL']+=P
def main():
    cert=read_cert();stats=Counter()
    for h in [3,4,5,6,7,8,9,10,12,14,16,17,21]:
        H=set(range(h));U=set(range(h,h+3))
        for rep in range(5):
            F=U|({h-1} if rep%2 else set());big=[F];avail=H-F
            for k,l in [(3,1)]*3+[(2,1)]*4+[(4,0),(3,0)]*3:
                candidates=[set(x+y) for x in combinations(sorted(avail if l else H),k) for y in combinations(sorted(U),l)]
                rng.shuffle(candidates)
                for f in candidates:
                    if all(len(f&v)<=1 for v in big):big.append(f)
            L=lines(h+3,big);check(L,h,3,2,cert,stats)
    print(dict(stats))
if __name__=='__main__':main()
