"""Comprueba cada altura y los coeficientes de h para rectas mixtas 2+2."""
from collections import Counter
from itertools import accumulate,product,combinations
from math import comb
from random import Random
from rev_dos_bloques import allowed,lines,test_ideal
rng=Random(12039413)
def check(n,L,H,A,b,stats):
    U=set(range(n))-H;h=len(H);l=len(U);g=h//2
    pattern=Counter((len(F&H),len(F&U)) for F in L if F&H and F&U)
    s,t1,t2=pattern[2,2],pattern[1,2],pattern[2,1]
    if s>g*(l//2):return
    nums=[];extra=s
    for i in range(g):
        q=min(extra,l//2);extra-=q;nums.append(q)
    rng.shuffle(nums);ds=[0]*g;rem=t2
    if l%2:
        for i in rng.sample(range(g),min(g,t2)):ds[i]=1;rem-=1
    for i in rng.sample(range(g),g):
        v=min(rem,l-2*nums[i]-ds[i]);ds[i]+=v;rem-=v
    assert rem==0
    losses={}; can=[]
    for ij,(q,d) in enumerate(zip(nums,ds)):
        i=2*ij+1;j=h
        for _ in range(q):
            losses[i,j]=A;losses[i,j+1]=A+b;losses[i+1,j+1]=b;j+=2
        for _ in range(d):losses[i,j]=A;j+=1
        if d:
            for k in range(j,n):can.append((i if (k-j)%2 else i+1,k))
        else:
            can.extend((v,k) for v in [i,i+1] for k in range(j+1,n,2))
    if h%2:can.extend((h,k) for k in range(h+1,n,2))
    assert len(can)>=t1
    for q in rng.sample(can,t1):assert q not in losses;losses[q]=b
    HL=allowed(H,L);UL=allowed(U,L)
    keep={(i,j) for i in range(1,n) for j in range(i+1,n)
          if (j<h and (i,j) in HL) or (i>h and (i-h,j-h) in UL)
            or (i<=h<=j and (i,j) not in losses)}
    P=[0,*accumulate([A]*h+[b]*l)]
    for i in range(1,h+1):
        for j in range(max(h,i+1),n):
            y=max((P[v]-P[u] for u,v in keep if u>=i and v<=j),default=0)
            assert P[j]-P[i]-y==losses.get((i,j),0)
    I=set()
    for i,j in keep:I.update(product(range(P[i]),range(P[j]-P[i]),range(P[n]-P[j])))
    w=[A if i in H else b for i in range(n)]
    W=sum(w);cf=Counter({0:1})
    for F in L:cf[W-sum(w[j] for j in F)]-=1
    for i,a in enumerate(w):cf[W-a]+=sum(i in F for F in L)-1
    prof=tuple(sum(v*comb(j-i+2,2) for i,v in cf.items() if i<=j) for j in range(W-2))
    test_ideal(I,prof);stats['monomios']+=len(I);stats['espacios']+=1
    stats['cuadruples']+=s;stats['ambos_impares']+=(h%2 and l%2);stats['profun_despues_cuad']+=any(x*y for x,y in zip(nums,ds))
def main():
    stats=Counter()
    for rep in range(270):
        n=rng.randrange(5,17);h=rng.randrange(2,n-1)
        H=set(range(h));U=set(range(h,n));non=[]
        for size in [(2,2)]*5+[(2,1),(1,2),(3,0),(0,3)]*8:
            k,l=size
            if k>h or l>n-h:continue
            F=set(rng.sample(sorted(H),k)+rng.sample(sorted(U),l))
            if all(len(F&G)<=1 for G in non):non.append(F)
        L=lines(n,non); A=rng.randrange(2,7);b=rng.randrange(1,A+1)
        check(n,L,H,A,b,stats)
    print(dict(stats))
if __name__=='__main__':main()
