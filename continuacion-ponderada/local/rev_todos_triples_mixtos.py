"""Control independiente del parche de pares de filas, en pseudoplanos reales."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from random import Random
from rev_dos_bloques import allowed,lines,test_ideal
from saltos_binarios import binary_space

def audit(n,L,H,A,b,rng,stats,inspect):
    U=set(range(n))-H;h=len(H);l=len(U)
    # Los índices del orden de bloques no necesitan coincidir con las etiquetas originales.
    T=[sum(len(F)==3 and len(F&H)==s for F in L) for s in (1,2)]
    assert all(len(F)<=3 or F<=H or F<=U for F in L)
    t1,t2=T
    g=h//2
    active=min(g,t2)
    amounts=[1]*active+[0]*(g-active)
    rest=t2-active
    for i in range(active):
        extra=min(rest,l-1);amounts[i]+=extra;rest-=extra
    assert rest==0
    rng.shuffle(amounts)
    deep=set();candidates=[]
    # Cortes numerados de 1 hasta n-1. El primer corte pesado vale uno.
    for k,d in enumerate(amounts):
        i=2*k+1
        if d:
            deep.update((i,j) for j in range(h,h+d))
            for z,j in enumerate(range(h+d,n)):
                candidates.append((i if z%2 else i+1,j))
        else:
            candidates.extend((row,j) for row in (i,i+1) for j in range(h+1,n,2))
    if h%2:candidates.extend((h,j) for j in range(h+1,n,2))
    assert len(deep)==t2 and len(candidates)>=t1 and deep.isdisjoint(candidates)
    shallow=set(rng.sample(candidates,t1)); dropped=shallow|deep
    Hlocal=allowed(H,L);Ulocal=allowed(U,L)
    keep={(i,j) for i in range(1,n) for j in range(i+1,n)
          if ((i,j) in Hlocal and j<h) or ((i-h,j-h) in Ulocal and i>h)
          or (i<=h<=j and (i,j) not in dropped)}
    P=[0,*accumulate([A]*h+[b]*l)]
    for i in range(1,h+1):
        for j in range(max(i+1,h),n):
            # Altura máxima tras sustituir las cajas. Mide directamente toda la pérdida.
            y=max((P[v]-P[u] for u,v in keep if u>=i and v<=j),default=0)
            assert P[j]-P[i]-y==(A if (i,j) in deep else b if (i,j) in shallow else 0)
    if inspect:
        I=set()
        for i,j in keep:I.update(product(range(P[i]),range(P[j]-P[i]),range(P[n]-P[j])))
        w=[A if i in H else b for i in range(n)]
        W=sum(w);cf=Counter({0:1})
        for F in L:cf[W-sum(w[j] for j in F)]-=1
        for i,a in enumerate(w):cf[W-a]+=sum(i in F for F in L)-1
        prof=tuple(sum(v*comb(j-i+2,2) for i,v in cf.items() if i<=j) for j in range(W-2))
        test_ideal(I,prof);stats['monomios']+=len(I)
    stats['casos']+=1;stats['profundos']+=t2;stats['simples']+=t1
    stats['pares_saturados']+=2*(t1+t2)==h*l
    stats['ultimo_par_profundo']+=bool(h%2==0 and amounts and amounts[-1])
    stats['h_y_l_impares']+=h%2==1 and l%2==1

def main():
    rng=Random(883173);st=Counter()
    for dim in [3,4,5]:
        n,L=binary_space(dim)
        for rep in range(45):
            if rep%3==0:
                m=n-1
                G={frozenset(B&set(range(m))) for B in L if len(B&set(range(m)))>=2}
            else:m=n;G=L
            H=set(rng.sample(range(m),rng.randrange(1,m)))
            b=rng.randrange(1,4);A=rng.randrange(b,7)
            audit(m,G,H,A,b,rng,st,dim<5 and rep<15)
    for n in range(4,18):
        for _ in range(6):
            H=set(rng.sample(range(n),rng.randrange(1,n)));U=set(range(n))-H
            arr=[]
            for R in (H,U):
                if len(R)>2:arr.append(set(rng.sample(sorted(R),rng.randrange(3,len(R)+1))))
            for _ in range(4*n):
                B=set(rng.sample(range(n),3))
                if all(len(B&F)<=1 for F in arr):arr.append(B)
            L=lines(n,arr);A=rng.randrange(2,6);b=rng.randrange(1,A+1)
            audit(n,L,H,A,b,rng,st,True)
    print(dict(st))
if __name__=='__main__':main()
