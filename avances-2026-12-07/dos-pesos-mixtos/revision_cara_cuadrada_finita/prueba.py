"""Control autónomo de los dos recortes. Python 3.10+."""
from collections import Counter


def square(n,shift=0):
    return Counter(shift+i+j for i in range(n) for j in range(n))


def check(a,u,q,K):
    M=a*K*K
    w,h,c=(2*a+u,2*a-u,a-2*u) if q else (a+u,a-u,a)
    b=0
    if q:
        b=h
        while (b+u)%a:
            b+=h
    D=2*a-2
    profile=square(a)
    if q:
        for j in list(profile):
            profile[j]*=4
    profile-=square(u,a if q else 2*h)
    pts=[(0,0),(-a,u),(u,a-u),(u-a,a)] if q else [(0,0)]
    def canonical(x,y):
        k,r=divmod(y,h)
        return (x+c*k)%w,r
    periodic={canonical(*p) for p in pts}
    ages={}
    for x in range(w):
        for y in range(h):
            ages[x,y]=next(d for d in range(D+1)
                 if any(canonical(x+i,y+d-i) in periodic for i in range(d+1)))
    assert Counter(ages.values())==profile
    # Las filas que integran un período vertical completo.
    base=-a if q else -h
    left=-2*a if q else -w
    lo,hi=(base-b,base+K*h+u+b) if q else (-a,(K-1)*h)
    rows={}
    for y in range(lo+1,hi+1):
        k=min(K-1,max(0,(y-base-1)//h))
        x=left-k*c
        rows[y]=(x,x+w*M)
    marks={(i+j*w-k*c,v+k*h) for i,v in pts for k in range(K) for j in range(M)}
    if q:
        for j in range(M):
            x=left+w*j
            # Bandas baja y alta, con sendos complementos.
            for y in range(lo+a,lo+b+u+1,a):
                marks.add((x+a,y))
            for y in range(lo,lo+b,h):
                marks.update([(x+2*a,y+a),(x+w,y+h)])
            x-=(K-1)*c
            for y in range(hi-b-u+a,hi+1,a):
                marks.add((x+w,y))
            for y in range(hi-b,hi,h):
                marks.update([(x+a,y+a),(x+a+u,y+h)])
    occupied=set()
    for x,y in marks:
        for dx in range(a):
            for dy in range(a-dx):
                assert rows[y-dy][0]<x-dx<=rows[y-dy][1]
                assert (x-dx,y-dy) not in occupied
                occupied.add((x-dx,y-dy))
    above={}
    total=Counter()
    mismatch=core=0
    for y,(start,end) in reversed(list(rows.items())):
        now={}
        in_core=base<y<=base+K*h
        for x in range(end,start,-1):
            z=0 if (x,y) in marks else 1+min(now.get(x+1,99),above.get(x,99))
            assert z<=D
            now[x]=z
            total[z]+=1
            if in_core:
                core+=1
                if ages[canonical(x,y)]!=z:
                    mismatch+=1
                    assert y<=u or y>base+K*h-D or x<=start+3*D or x>end-3*D
        above=now
    assert all(total[j]==(j+1)*total[0] for j in range(a))
    assert core==K*M*w*h
    assert mismatch<=w*M*(a+u+D)+6*D*K*h
    assert sum(abs(total[j]-K*M*profile[j]) for j in range(D+1))<=2*mismatch+sum(total.values())-core
    return sum(total.values()),core,mismatch


for q in (False,True):
    results=[check(a,u,q,k) for a in range(2,10) for u in range(1,1+a//2)
             for k in (2,3,5)]
    print('Q' if q else 'V',len(results),'bandas')
    print('Área, área central, desvíos respecto del patrón',tuple(map(sum,zip(*results))))
