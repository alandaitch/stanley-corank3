"""Estados máximos de Diseños uniformes. Control independiente."""
from itertools import combinations,accumulate
from collections import Counter,defaultdict
from math import comb

def block(h,b):
    # Para d óptimo, calcular la menor longitud y la única omisión.
    d=max(i for i in range(h+1) if comb(i+1,2)<=b)
    if not d:return [0]*h
    m,ex=divmod(b-comb(d,2),d)
    u=[x for x in range(m,m+d+1) if x!=m+d-ex]
    return u[::-1]+[0]*(h-d)

def state(n,x):
    return tuple(sum(v>=n-r for v in x) for r in range(n))

def tests(n):
    families=defaultdict(list)
    for j in range(n):
        for x in combinations(range(1,n),j):
            families[sum(x)].append(state(n,x))
    count=Counter()
    for h in range(1,6):
        for H in range(1,5):
            # Todos los vectores de sumas obtenidos de un conjunto de saltos.
            options=set()
            for d in range(min(n-1,h*H)+1):
                for X in combinations(range(1,n),d):
                    x=X[::-1]+(0,)*(h*H-d)
                    options.add(tuple(sum(x[i:i+h]) for i in range(0,h*H,h)))
            for b in options:
                x=sum((block(h,t) for t in b),[])
                if any(y>=z and y for z,y in zip(x,x[1:])):continue
                assert x[0]<n
                count['pedidos']+=1
                A=state(n,x)
                assert A[0]==0 and all(y-z in [0,1] for z,y in zip(A,A[1:]))
                for j in range(h):
                    col=state(n,x[j::h])
                    assert all(sum(u>=t for u in col)==x[j+h*(t-1)] for t in range(1,H+1))
                caps=list(accumulate(A[::-1]))
                for v in families[sum(b)]:
                    if any(sum(max(0,q-h*j) for q in v)>sum(b[j:]) for j in range(1,H+1)):continue
                    count['comparados']+=1
                    assert all(u<=a for u,a in zip(accumulate(v[::-1]),caps))
    print('n',n,dict(count))

def designs():
    count=Counter()
    for q in range(2,19):
        for R in range(q+2,4*(q+1)+1):
            n=q*R+1
            b,r=divmod(n*R,q+1)
            if r:continue
            for c in range(min(b//2,2*q-1)+1):
                h=(c*(q+1)+n-1)//n
                if h==0: continue
                y=((b-c)*(q+1)+n-1)//n
                count[(h,'menor')]+=1
                X=sum((block(h,j*c) for j in range(q,0,-1)),[])
                assert max(X)<n and min(X)>0 and len(set(X))==len(X) and X==sorted(X,reverse=True)
                assert h in [1,2]
                freq=Counter(r-z for r,z in enumerate(state(n,X)))
                assert max(freq)<=y*q and sum(d*f for d,f in freq.items())==comb(q+1,2)*(b-c)
                W=sum(sorted([f for v,f in freq.items() if 0<v<y*q],reverse=True)[:y+q-2])
                assert W<=b-c
                for t in range(1,q):
                    assert sum(max(0,v-y*t)*f for v,f in freq.items())<=(b-c)*comb(q-t+1,2)
            for c in range(2*q,b//2+1):
                h=(c*(q+1)+n-1)//n
                y=((b-c)*(q+1)+n-1)//n
                assert c>=h+2*q-2 and b-c>=y+2*q-2
                count['densos']+=1
    print('diseños',dict(count))
for n in range(2,12):tests(n)
designs()
