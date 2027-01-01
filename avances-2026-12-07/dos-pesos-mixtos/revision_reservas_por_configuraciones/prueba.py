"""Comprobación independiente de RPC1 y RPC2. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm

counts = Counter()

def prod(u,v):
    return Counter(i+j for i in range(u) for j in range(v))

def pieces(n):
    assert n>=2
    return [2]*((n-3*(n%2))//2)+[3]*(n%2)

def fill(x,y,w,h):
    out=set()
    for dx in pieces(w):
        t=y
        for dy in pieces(h):
            out.add((x+dx-1,t+dy-1))
            if dx==dy==3:
                out.add((x+1,t+1))
            t+=dy
        x+=dx
    return out

def table(w,h,S,label):
    assert all(0<=x<w and 0<=y<h for x,y in S)
    # Las celdas externas tienen edad infinita.
    ret=[[0]*h+[10**8] for x in range(w)]+[[10**8]*(h+1)]
    for x in reversed(range(w)):
        for y in reversed(range(h)):
            if (x,y) not in S:
                ret[x][y]=1+min(ret[x][y+1],ret[x+1][y])
    q=Counter(r for col in ret[:w] for r in col[:h])
    counts[label]+=w*h
    return q,ret

def tail(q,d):
    return {k:v for k,v in q.items() if k>d and v}

def exceptional(ws,d):
    K=sum(ws)
    B=max(3,max((w+1)//2 for w in ws))
    h=d+K
    S=set()
    x=0
    q=Counter()
    for w in ws:
        p=1+w%2
        l=w+d-2
        stop=l-p+1
        for i in range(w-1,0,-2):
            S.update((x+i,j) for j in range(stop-1,l-i-1,-2))
        S |= fill(x,stop,w,h-stop)
        q.update(prod(w,d))
        # w representa exteriores repartidos en 2 y 3 salvo cuando es 2 o 3.
        r=0
        for z in pieces(w):
            q.update(prod(r,z))
            r+=z
        x+=w
    q0,_=table(K,h,S,'centros')
    assert 2*q0[0]==q0[1]
    assert tail(q0,B)==tail(q,B),(ws,d,B,q0,q)

def free(K,w,d,B):
    l=w+d-2
    if l<=B:
        return
    t=max(2,l-B)
    h=K+2
    S=fill(0,0,K-t,h)
    stop=l-t%2
    for i in range(t-1,0,-2):
        S.update((K-t+i,j) for j in range(stop-1,l-i-1,-2))
    S|=fill(K-t,stop,t,h-stop)
    q,_=table(K,h,S,'rectas')
    assert 2*q[0]==q[1]
    assert tail(q,B)=={j:l+1-j for j in range(B+1,l+1)}
    if d==1:
        q,_=table(K,2,{(1,1),(2,1)} | fill(3,0,K-3,2),'déficit')
        assert 2*q[0]==q[1]+1 and max(q)<=3

def special(F):
    h=F+4+F%2
    S={(2,3),(3,1),(5,2),(5,F+1),(3,h-1),(5,h-1)}
    S|={(1,i) for i in range(1,h,2) if i!=3}
    q,_=table(6,h,S,'especiales')
    assert 2*q[0]==q[1]
    assert tail(q+prod(2,F-1),3)==tail(prod(3,F-1)+prod(3,F-1),3)

def contact(a,b,c,u,A,s):
    # Una columna conservada de ancho u seguida por el suplemento y un ajuste.
    K=u+s+A
    L=max(c,b,u)
    T,H=2*c*a,3*c*b
    h=T+H+(L+1-a)
    S=set()
    ordinary=[]
    def block(x,y,w,d):
        ordinary.append((x,y,w,d))
        S.add((x+w-1,y+d-1))
    for y in range(0,T+H,c):
        block(0,y,u,c)
    for x in range(u,K,c):
        for y in range(T,T+H,b):
            block(x,y,c,b)
    for x in range(u,u+s,c):
        for y in range(0,T,a):
            block(x,y,c,a)
    for x in range(u+s,K,a):
        for y in range(0,T,c):
            block(x,y,a,c)
    z=0
    for w in ([1]*K if a==1 else pieces(K)):
        S.add((z+w-1,T+H+L-a))
        z+=w
    _,r=table(K,h,S,'contactos')
    for x,y,w,d in ordinary:
        for i,j in product(range(w),range(d)):
            assert r[x+i][y+j]==w+d-2-i-j

def rational(bs,c,A,vs):
    a,b,K=min(bs),max(bs),sum(bs)
    L=max(b,c)
    s=K-sum(i*n for i,n in zip(bs,vs[0]))-A
    m=[(K-sum(i*n for i,n in zip(bs,v)))//c for v in vs]
    assert s%c==0 and s>=0 and (s or K==A)
    E=[Fraction(sum(ns),len(vs)) for ns in zip(*vs)]
    assert max(E)<=1 and E[0]<1
    t=min(Fraction(c,2*len(vs)),a*(1-E[0])/(2*m[0]))
    Q=lcm(*(n*r for n in bs for r in m if r))
    P=Q*a*c*A*len(vs)*t.denominator
    for scale in (1,3,8):
        G=P*scale if b>c else 0
        B=G*(1+int(a==2 and c==3))
        lam=P*max(1,2*scale)
        U=1000*lam
        R=U+lam
        T=t*U
        Z=(m[0]*T+lam*K-B*b)/a
        alpha=(A*T-a*G*L)/(a*c)
        assert alpha>0 and Z>0 and alpha%(A//a)==0
        assert Z-alpha-s*T/(a*c)==Fraction(lam*K-B*b,a)+Fraction(G*L,c)
        residues=[R-U*v for v in E]
        residues[0]-=Z
        residues[-1]-=B
        assert all(x>=0 and x%Q==0 for x in residues)
        capacities=[(Fraction(U*c,len(vs))-(T if h==0 else 0))*v for h,v in enumerate(m)]
        assert all(x>=0 and x%Q==0 for x in capacities)
        assert sum(capacities)==sum(x*v for x,v in zip(residues,bs))
        counts['repartos']+=1

for d in (2,3,7,19,43):
    for w,t in product(range(2,16),repeat=2):
        exceptional((w,t,5),d)
for K in range(8,28):
    for w in range(4,K+1):
        for B in range(3,7):
            for d in (0,1):
                free(K,w,d,B)
for F in range(5,75):
    special(F)
for a,c,b,u in product((1,2),range(2,8),range(2,9),range(2,6)):
    if a==b==c==2:
        continue
    A=lcm(c,a)
    while A<max(8,b+2,2*c+2):
        A+=lcm(c,a)
    contact(a,b,c,u,A,c)
rational((2,3,3,6),4,8,[(1,0,0,0),(0,1,1,0)])
rational((2,3,4,8),3,12,[(1,0,0,0),(0,0,2,0)])
for a in (1,2):
    for c in range(2,10):
        A=10*c*a
        rational((a,A-a),c,A,[(0,0)])
for name,n in counts.items():
    print(name,n)
print('Sin discrepancias.')
