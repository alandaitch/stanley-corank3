"""Comprobación independiente en el anillo de Laurent de siete variables."""
from itertools import combinations, product
from collections import Counter

def add(*args):
    return tuple(sum(col) for col in zip(*args))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def subsets(xs):
    for k in range(len(xs)+1):
        yield from combinations(xs,k)

axes=range(3)
E=range(6)
O=(0,)*7
W=[tuple(int(i==j) for j in range(7)) for i in range(7)]
n=add(*W[:6])
triples=[(0,4,5),(1,3,5),(2,3,4)]
lines=triples+[ab for ab in combinations(E,2) if not any(set(ab)<=set(t) for t in triples)]
target=Counter({O:1,n:-7})
for line in lines:
    target[sub(n,add(*(W[i] for i in line)))]-=1
for i in E:
    target[sub(n,W[i])]+=sum(i in line for line in lines)-1

# Reconstrucción a partir de las sumas de filas y las de pares opuestos.
u=[W[(i+1)%3] for i in axes]
z=[add(u[i],W[3+i]) for i in axes]
T=[add(*(W[i] for i in t)) for t in triples]
R=[add(W[i],W[3+i],W[3+(i+2)%3]) for i in axes]
x={(0,1):W[6]}
for a in axes:
    b,c=(a+1)%3,(a+2)%3
    x[b,a]=sub(R[c],x[a,b])
    expr=sub(T[b],x[b,a])
    if (b,c) in x:
        assert x[b,c]==expr
    x[b,c]=expr
Q=[tuple(sub(n,T[i]) if i==j else x[i,j] for j in axes) for i in axes]
P=[tuple(u[i] if i==j else add(x[3-i-j,j],W[j+3*((j-i)%3==1)])
         for j in axes) for i in axes]
sites=P+Q+[tuple(z)]
assert all(add(*p)==n for p in sites)

def ordered(bits):
    result=[]
    for i in axes:
        j,k=(i+1)%3,(i+2)%3
        lo=[3+j,3+k]
        hi=[j,k]
        if bits[i]: lo.reverse()
        if bits[i+3]: hi.reverse()
        result.append([i]+lo+[6]+hi+[3+i])
    return result

def numerator(orders):
    poly=Counter()
    for J in subsets(range(7)):
        if not J:
            continue
        sides=tuple(sites[next(v for v in orders[i] if v in J)][i] for i in axes)
        for coords in subsets(sides):
            poly[add(O,*coords)]+=(-1)**(len(J)+1+len(coords))
    return poly

for bits in product([0,1],repeat=6):
    assert numerator(ordered(bits))==target, bits
print("Órdenes simbólicos",64,"intersecciones por orden",127)
print("Formas distintas con coeficiente no nulo",len([k for k,v in target.items() if v]))

for K in [256,258,320,512,1024,3136]:
    a=[K-2**i for i in E]
    N=sum(a)
    dp=[1]+[0]*N
    for c in a:
        for j in range(c,N+1):
            dp[j]+=dp[j-c]
    assert dp[-1]==1
    ok=[]
    for t in range(1,N):
        nums=[tuple(dot(e,a+[t]) for e in p) for p in sites]
        if any(min(p)<=0 or sum(p)!=N for p in nums):
            continue
        assert any(not dp[v] for p in nums for v in p)
        if all(nums[i][i]<=nums[3+j][i]<=nums[6][i]<=nums[j][i]<=nums[3+i][i]
               for i in axes for j in axes if i!=j):
            assert len(set(nums))==7
            ok.append(t)
    assert 3*K//2 in ok and ok==list(range(min(ok),max(ok)+1))
    print("K",K,"masa",N,"intervalo",min(ok),max(ok),"t enteros",len(ok))
