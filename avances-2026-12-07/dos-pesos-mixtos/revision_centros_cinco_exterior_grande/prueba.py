"""CCEG1. Distancias directas y eliminación exacta."""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,product
from math import gcd
from pathlib import Path

def resid():
    formas=[(1,1,1,1,2,2),(1,1,1,2,2,2),(1,1,1,1,2,3)]
    resto={tuple(sorted(k*i%5 for i in r)) for k in range(1,5) for r in formas}
    n=0
    for t in combinations_with_replacement(range(1,5),6):
        n+=1
        opts=[v for l in range(4,7) for v in combinations(t,l) if sum(v)%5==0]
        assert opts
        if not any(len(v)>=5 or any(x+y==5 for x,y in combinations(v,2)) for v in opts):
            resto.remove(t)
    assert n==84 and not resto
    print(n,'listas de residuos')

def det(M):
    a=list(map(list,M));f=1;sgn=1
    for i in range(len(a)-1):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return 0
        if i!=k:
            a[i],a[k]=a[k],a[i];sgn*=-1
        for j in range(i+1,len(a)):
            for l in range(i+1,len(a)):
                h=a[j][l]*a[i][i]-a[i][l]*a[j][i]
                assert h%f==0
                a[j][l]=h//f
        f=a[i][i]
    return sgn*a[-1][-1]

def cone(K,L):
    d=len(L[0])
    idx=gcd(*(det(m) for m in combinations(L,d)))
    assert idx>0
    for m in combinations(L,d-1):
        vals=[det(m+(v,)) for v in L]
        assert not any(vals) or min(vals)<0<max(vals)
    print(K,len(L),'vectores',d,'dimensión')
def hist(X,Y,M,cap,ciclo=False,banda=False):
    assert all(1<=x<=X and 1<=y<=Y for x,y in M)
    q=Counter()
    for x in range(1,X+1):
        for y in range(1,Y+1):
            d=min(u-x+(v-y)%Y for u,v in M if u>=x and (v>=y or ciclo))
            q[d]+=1
            if banda and y==1:assert d==4+(-x)%5
    assert max(q)<=cap and [q[j] for j in range(5)]==[q[0]*i for i in range(1,6)]
    return q

def rect(t):
    return Counter(i+j for i in range(t) for j in range(5))

def coords(q,cap,mul=1):
    area=mul*sum(q.values())
    assert area%25==0
    return tuple(mul*q[j]-(area//25)*rect(5)[j] for j in [0,*range(5,cap)])

def tablas():
    C=defaultdict(list);B=defaultdict(list)
    celdas=0
    for s in Path('piezas_centros_cinco_exterior_grande.txt').read_text().splitlines():
        tipo,*rest=s.split()
        if tipo=='C':
            k,h,t,d=map(int,rest[:4])
            top=set(map(int,rest[4].split(',')))
            masks=[int(a,16) for a in rest[5:]]
            U=len(masks)+4
            assert U<=k and (k-U)%5==0 and h>=11 and max(masks)<1<<h and min(top)>=5
            M={(U-j,i+1) for j,r in enumerate(masks) for i in range(h) if r>>i&1}
            q=hist(U,h,M,8,True)
            C[k].append(coords(q,8,25))
            old=None
            for n in (4,5,6):
                H=n*h+d+9
                N={(x,H) for x in top}
                for a in range(H-9):
                    N.update((x,a+5) for x,y in M if (t+a)%h==y-1)
                new=hist(U,H,N,11)
                if old:assert new==old+q
                old=new
                celdas+=U*H
        else:
            assert tipo=='B'
            t=int(rest[0]); H=len(rest)+4
            assert H%5==0
            M={(x,H) for x in [5,10,15]}
            for j,m in enumerate(rest[1:],1):
                m=int(m,16)
                assert m<1<<15
                M.update((x+1,j) for x in range(15) if m>>x&1)
            q=hist(15,H,M,t+3,banda=True)
            B[t].append(coords(q,t+3))
            celdas+=15*H
    assert set(C)==set(range(35,40)) and set(B)=={8,9,10}
    for k,L in C.items():cone(k,L)
    for t,L in B.items():
        if t==8:assert gcd(*(det(m) for m in combinations(L,len(L[0]))))==1
        R=coords(rect(t),t+3,5)
        cone(t,L+[R,tuple(-x for x in R)])
    print(celdas,'celdas finitas')

def clips():
    count=0
    for j in range(10,108,5):
        for s in range(j+5,j+9):
            H=s+2
            M={(5,6),(10,6),(15,5),(15,H),(5,H+6),(10,H+6),(15,H+6)}
            if s==15:M.update([(7,13),(9,H)])
            elif s<=18:
                mid=(s-4)//2
                M.update([(5,11),(9,6+mid),(5,11+mid),(9,H)])
            else:M.update([(8,14),(9,H)])
            q=hist(15,H+6,M,s)
            assert all(q[t]==2*(s+1-t)-(s-t) for t in range(j+4,s+1))
            count+=1
    print(count,'recortes')

resid()
tablas()
clips()

def periodos():
    count=0
    for n in range(2,6):
        for residues in product(range(1,5),repeat=n):
            if sum(residues)%5:continue
            p=[5*(1+i%3)+r for i,r in enumerate(residues)]
            prev=0
            q=[]
            for i,t in enumerate(p,1):
                delta=sum(p[:i])%5 if i<n else 5
                q.append(t+prev-delta)
                prev=delta
            T=sum(q)
            assert min(q)>=5 and all(t%5==0 for t in q)
            right=[j for t in q for j in range(t)]
            for _ in range(n*2):
                now=[j for i,t in enumerate(p) for j in range(5*(not i),t)]
                assert len(now)==T
                for i,x in enumerate(now):
                    if x:assert x==min(now[i-1]+1,right[i]+5)
                    else:assert all(now[i-d] for d in range(1,5))
                offset=now.index(0)
                right=now[offset:]+now[:offset]
                p=p[1:]+p[:1]
                count+=1
    print(count,'recurrencias')

def elecciones():
    count=0
    for v in combinations_with_replacement([x for x in range(6,25) if x%5],6):
        if len(set(v))<3:continue
        M=max(sum(g) for i in range(1,7) for g in combinations(v,i) if sum(g)%5==0)
        b=max(v)
        if v[:4]==(v[0],)*4 and v[4:]==(2*v[0],3*v[0]):continue
        if any((x+y)%5==0 and x+y<M for x,y in combinations(v,2)):continue
        if 5*v[0]<M and (v[0]//5+1)*5<=b:continue
        assert any((x+2*y)%5==0 and x+2*y<M and (min(x,y)//5+1)*5<=b
                   for x,y in product(v,repeat=2))
        count+=1
    print(count,'elecciones por terna')

periodos()
elecciones()
