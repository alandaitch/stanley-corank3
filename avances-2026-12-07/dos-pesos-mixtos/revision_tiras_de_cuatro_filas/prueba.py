"""Control independiente de las tiras de cuatro filas. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

rng=Random(987654321)
def cd(a,b):
    return -(-a//b)
def check_ineq():
    kinds=[]
    for mass in range(2,7):
        for j in range(mass//2+1):
            i=mass-2*j
            if i+j<2:continue
            t='1'*i+'2'*j
            B=i//2+2*(mass in (3,5))
            U,V=comb(i,2),i*j
            assert B*5>=U+V
            assert B>=V-U-2*(t=='1122')
            assert B>=2*V-2*(t=='122')-7*U
            kinds.append(t)
    assert len(kinds)==13
    print('tipos',' '.join(kinds))
    for z,m in enumerate((2,2,3,3,3,4,4,4),3):
        def cost(m,c):
            return m+z+(z-1)//2+c*(m*z+comb(z,2))
        a=cd(cost(m,3),z-2)
        b=cd(cost(m+1,1),m-1)
        y=cd(85-z,2)
        assert max(a,b)<=y
        print('z',z,a,b,y)
    for k in range(151):
        assert cd(comb(k,2),5)>=k//2
    for t in range(0,1025):
        assert 2*t-8*max(0,(t-3)//4)<=12

def poly(line):
    a=[0]*5
    for i in range(len(line)-1):
        for x in range(line[i]):
            for y in range(sum(line[i+1:])):
                a[x+y]+=1
    return tuple(a)

def data(rays,extra):
    g=[sum(row) for row in rays]
    assert min(g)>0 and sum(g)-max(g)>=85
    pts={(i,j):a for i,row in enumerate(rays) for j,a in enumerate(row)}
    pairs={(x,y) for x,y in combinations(pts,2)if x[0]!=y[0]}
    lines=Counter()
    for line in extra:
        assert len(set(i for i,j in line))==len(line)
        w=tuple(sorted(pts[x] for x in line))
        assert sum(w)<=6
        lines[w]+=1
        for p in combinations(sorted(line),2):
            pairs.remove(p)
    lines.update(tuple(sorted((pts[x],pts[y]))) for x,y in pairs)
    p=Counter()
    A=[0]*5
    S=0
    for w,n in lines.items():
        p[sum(w)]+=n
        S+=w.count(1)//2*n
        for i,x in enumerate(poly(w)):
            A[i]+=x*n
    return g,[p[i] for i in (6,5,4,3)]+[S],A

def scenario(rays):
    # Particiones de parejas en rectas, sin repetir parejas ni rayos.
    used=set()
    extra=[]
    for _ in range(1000):
        ids=rng.sample(range(len(rays)),rng.randint(3,min(6,len(rays))))
        p=sorted((i,rng.randrange(len(rays[i]))) for i in ids)
        if sum(rays[i][j]for i,j in p)>6:continue
        edges=set(combinations(p,2))
        if not edges&used:
            used|=edges
            extra.append(p)
    return extra

def sequence(g,first):
    od=sorted(i for i in g if i%2)
    ev=sorted(i for i in g if i%2==0)
    if len(od)==1:
        if first in ev:
            ev.remove(first)
            ev=[first]+ev
        return ev+od
    if first in ev:
        ev.remove(first)
        ev=[first]+ev
        before=True
    else:before=False
    if len(od)%2:
        top=od.pop() if before else first
        if not before:od.remove(first)
        z=[top]
        while od:
            z.extend((od.pop(0),od.pop()))
        od=z
    elif od and not before:
        od.remove(first)
        od=[first]+od
    r=(ev+od if before else od+ev)
    assert r[0]==first
    return r

def board(g,p,A):
    global boards,cells,misses
    alpha,beta,gamma,M,S=p
    k=sum(x%2 for x in g)
    excess=k//2
    h=[]
    G=sum(g)
    rest=G
    for x in g:
        rest-=x
        h.extend([rest]*x)
    if G%2:h.append(0)
    n=len(h)//2
    a=h[::2]
    b=h[1::2]+[0]*3
    q=sum(t//2 for t in b)
    L=sum(A)-4*q
    assert L<=G+max(0,(k-2)//2)
    if not k%2:assert L<=G
    if k==1:assert L==G-g[-1]
    f=[]
    left=alpha
    for i in range(n):
        t=min(left,max(0,(b[i+2]-3)//4),max(1,alpha//2))
        f.append(t)
        left-=t
    assert not left and sorted(f,reverse=True)==f
    ell=[4*f[0]]+[4*v for v in f[:-1]]
    if alpha==1:ell[1]=2
    F=sum(ell)//2-2*alpha
    assert F<=alpha
    w=[max(0,(b[i+1]-ell[i])//3)for i in range(n)]
    assert 6*sum(w)>=sum(A)-8*alpha-7*G
    assert sum(w)>=max(beta,G)
    for idx in range(n):
        if b[idx]>=3 and b[idx+1]==1:
            assert ell[idx]==0 and w[idx]==0
            w[idx]=1
    odd=[i for i in range(n) if b[i]%2 and w[i]]
    C=3*alpha+2*beta+gamma
    x=max(0,C-q)
    O=len(odd)
    if k==1:
        assert O>=42
        if g[-1]>1:assert O>=L//2-1
        else:assert O>=(L-g[-2])//2
    assert x<=min(beta,(beta+O)//2)
    if L>2*M+S+2*beta:misses+=1
    ns=[0]*n
    for i in odd[:beta]:ns[i]=1
    left=beta-sum(ns)
    for i in reversed(range(n)):
        dn=2*min(left//2,(w[i]-ns[i])//2)
        ns[i]+=dn
        left-=dn
    for i in range(n):
        dn=min(w[i]-ns[i],left)
        ns[i]+=dn
        left-=dn
    assert not left
    squares=alpha+gamma-F
    marks=set()
    dominoes=[]
    protected=set()
    isolated=0
    for i in range(n):
        j=2*i
        y=0
        for _ in range(f[i]):
            y+=4
            marks.add((j+1,y-1))
        while y<ell[i]:
            y+=2
            marks.add((j+1,y-1))
        for _ in range(ns[i]):
            protected.add((j+2,y))
            y+=3
            marks.add((j+1,y-1))
        while squares and y+2<=b[i]:
            y+=2
            squares-=1
            marks.add((j+1,y-1))
        while y<b[i]:
            dominoes.append(((j,y),(j+1,y)))
            y+=1
        assert y==b[i]
        if (a[i]-y)%2:
            marks.add((j,y))
            isolated+=1
            y+=1
        while y<a[i]:
            dominoes.append(((j,y),(j,y+1)))
            y+=2
    assert squares==0 and isolated==excess
    assert len(dominoes)==M+beta+(S-excess)//2
    assert protected.isdisjoint(marks)
    dominoes.sort(key=lambda pair:pair[0] not in protected)
    for i,(x,y) in enumerate(dominoes):
        marks.add(y)
        if i>=M+beta:marks.add(x)
    assert protected.isdisjoint(marks)
    result=[0]*5
    right=[]
    for j in range(G-1,-1,-1):
        col=[9]*h[j]
        for y in reversed(range(h[j])):
            u=col[y+1] if y+1<h[j] else 9
            r=right[y] if y<len(right) else 9
            age=0 if (j,y) in marks else 1+min(u,r)
            if 9 in (u,r):assert age<=1
            result[age]+=1
            col[y]=age
        right=col
    assert result==A
    cells+=sum(A)
    boards+=1
    return max(0,C-q),beta,O

check_ineq()
boards=cells=misses=0
for a,b in ((43,500),(42,43),(60,48),(100,100)):
    rays=[[2]*a,[2]*b,[1]]
    lines=[[(0,i),(1,i),(2,0)]for i in range(min(a,b))]
    g,p,A=data(rays,lines)
    print('adverso',a,b,*board(g,p,A))
    board([2*b,2*a,1],p,A)
for d in (21,41):
    rays=[[1,1]+[2]*43,[2]*d,[2]*d,[1]]
    lines=[[(0,i),(1,j),(2,(i+j)%d)]for i in range(2) for j in range(d)]
    print('tres unitarios',d,*board(*data(rays,lines)))
for d in (22,31):
    rays=[[2]*d for _ in range(3)]
    lines=[[(0,i),(1,j),(2,(i+j)%d)]for i in range(d)for j in range(d)]
    for q0 in (0,1,2,3,11,d*d):
        board(*data(rays,lines[:q0]))
for _ in range(40):
    rays=[[1]*rng.randrange(5)+[2]*rng.randrange(5,12) for _ in range(rng.randint(8,13))]
    g,p,A=data(rays,scenario(rays))
    for first in (g[0],min(g),max(g)):
        board(sequence(g,first),p,A)
print('tableros',boards,'celdas',cells,'B<L',misses)
