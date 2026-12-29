"""Ensayo combinatorio de Media y finales, con enteros exactos."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, accumulate
from random import Random

stats=Counter()
random=Random(191121)

def row_test(w,v,A,K,delta,D,cube):
    b=2*A+4*delta+6*K
    d=delta+K
    p=d+K
    U=b+d
    R=3*d+K+A
    r=len(w)
    assert all(b<=a<=b+delta for a in w[:-1])
    prior=None
    for m in range(r):
        reserve=v.get((m,m+1),0)
        S=D+sum(w[:m])
        tau=S-m*U
        aug=[(w[i]+v[i,m],1) for i in range(m)]
        ordinary=D-sum(v[i,m] for i in range(m))-reserve
        rest=[]
        while ordinary:
            a=min(ordinary,A if random.randrange(3) else random.randint(1,A))
            ordinary-=a
            rest.append((a,0))
        random.shuffle(rest)
        first=[(reserve,0)] if reserve else []
        # Se lee siempre desde el extremo alto y se invierte al comparar.
        test=False
        if m:
            x=F(S-reserve,m)
        if not m:
            word=first+rest
        elif cube and m==2 and tau<p:
            word=first+rest+sorted(aug,reverse=True)
            stats['cubo posterior']+=1
            test=True
        elif tau>=p:
            low=[]
            high=first[:]
            for j,i in enumerate(range(m-1,-1,-2)):
                while sum(z for z,_ in low)<j*U-A+1:
                    low.append(rest.pop())
                low.append(aug[i])
            for j,i in enumerate(range(m-2,-1,-2)):
                while sum(z for z,_ in high)+aug[i][0]<(j+1)*U+p:
                    high.append(rest.pop())
                high.append(aug[i])
            word=high+rest+low[::-1]
            stats['inicial']+=1
            if m<r-1 and tau+w[m]-U<p:
                test=True
                stats['enlace']+=1
            if cube and m==2:
                stats['cubo inicial']+=1
        elif m==1:
            word=first+rest+aug
            test=True
        else:
            z=max(x,x0-F(reserve,m-1))
            end=[aug.pop()] if z>x else []
            stats['final reservado' if end else 'final libre']+=1
            entries=rest+aug
            random.shuffle(entries)
            pos=[u for u in entries if u[0]>=u[1]*z]
            neg=[u for u in entries if u[0]<u[1]*z]
            e=F(0)
            word=first[:]
            while pos or neg:
                if (e<z-b and pos) or not neg:
                    val,c=pos.pop()
                else:
                    val,c=neg.pop()
                word.append((val,c))
                e+=val-z*c
                assert 0<=e<=z-b+max(A,U-z)
                assert not c or e<=d+A
            assert not e
            word+=end
            test=True
        assert sum(u for u,i in word)==S and sum(i for _,i in word)==m
        if reserve:
            assert word[0]==(reserve,0)
        cuts=list(accumulate(i for i,j in word))[:-1]
        if cube and m==2:
            for xx in range(w[0]+D-v[1,2]):
                zz=min(D-1,w[0]+D-2-xx)
                assert any(xx<c<=S-zz-1 for c in cuts)
                stats['puntos de seccion']+=1
        elif prior is not None and (not cube or m>=3):
            for c in prior:
                assert any(c<=y<=c+w[m-1] for y in cuts)
                stats['ventanas']+=1
        if test:
            t=k=0
            for val,nc in word:
                t+=val
                k+=nc
                assert 0<=t-reserve-k*x<=R
                stats['cortes de media']+=1
        prior=[S-c for c in cuts[::-1]]
        if m:
            x0=x

def example(r,A,K,delta,cube):
    b=2*A+4*delta+6*K
    w=[b+random.randint(0,delta) for i in range(r-1)]+[1]
    d=delta+K
    j=random.randrange(0,r)
    D=max(1,d+K+(j*(b+d)-sum(w[:j]))+random.randint(-2*d,2*d))
    v={}
    avail=[D]*r
    pairs=list(combinations(range(r),2))
    random.shuffle(pairs)
    for i,k in pairs:
        v[i,k]=random.randint(0,min(A,K,avail[i],avail[k]))
        avail[i]-=v[i,k]
        avail[k]-=v[i,k]
    row_test(w,v,A,K,delta,D,cube)

if __name__=='__main__':
    for _ in range(2000):
        r=random.randint(3,19)
        A=random.randint(1,17)
        K=random.randint(1,A)
        delta=random.randint(0,35)
        example(r,A,K,delta,False)
        example(r,A,K,delta,True)
    print('Sistemas abstractos de filas',4000)
    for key,value in sorted(stats.items()):
        print(key,value)
