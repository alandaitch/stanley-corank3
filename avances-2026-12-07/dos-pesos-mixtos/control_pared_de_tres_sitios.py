"""Control de la pared de tres sitios. Python 3.10+."""
from collections import Counter
from itertools import combinations, product
from platform import python_version

def pares(a):
    return Counter([sum(p) for p in combinations(a,2)])

def pedido(a):
    p=pares(a)
    p.subtract(a*2)
    return p

def cajas(S):
    n=sum(S[0])
    assert all(sum(t)==n and min(t)>0 for t in S)
    P=Counter({0:-3})
    for k in range(1,4):
        for I in combinations(S,k):
            X=tuple(map(min,zip(*I)))
            for j in range(1,4):
                for sub in combinations(X,j):
                    P[n-sum(sub)]+=(-1)**(j+k)
    return P

def formula(S):
    (a,b,c),(d,e,f),(g,h,i)=S
    assert a<min(d,g) and max(b,h)<e and f<i<c
    v,l=min(b,h),min(d,g)
    n=a+b+c
    P=Counter([n-max(d,g),n-e,n-c,c,n-max(b,h)-f,n-a-i,n-v-i,
               n-l-h,n-l-f,n-a-v-f])
    P.subtract([a,b,c,d,e,f,g,h,i,n-a-b-f,n-a-v-i,n-l-h-f])
    return P

def sitios(x,y,z,w):
    return ((y,z,x+w),(w,y+z,x),(x+y,z,w))

def otra(x,y,z,w):
    return ((x,y,z+w),(x,y+z,w),(x+y,z,w))

def cerca(A,n,radio):
    for a,b in product(*(range(t-radio,t+radio+1) for t in A[:2])):
        if abs(n-a-b-A[2])<=radio:
            yield a,b,n-a-b

print('Python',python_version())
num=0
for a in product(range(1,8),repeat=4):
    assert cajas(otra(*a))==pedido(a),a
    if a[0]+a[1]>=a[3]>max(a[:2]):
        S=sitios(*a)
        assert cajas(S)==formula(S)==pedido(a),a
        num+=1
print('Pruebas de la otra familia',7**4)
print('Pruebas de la familia local',num)
for k in [10,20,30]:
    S0=sitios(2*k,3*k,4*k,5*k)
    for d in [-1,0,1]:
        a=(2*k+d,3*k,4*k,5*k)
        P=pedido(a)
        sols=[]
        num=0
        for S in product(*(cerca(A,sum(a),k//10) for A in S0)):
            assert cajas(S)==formula(S)
            if formula(S)==P:
                sols.append(S)
            num+=1
        assert sols==([sitios(*a)] if d>=0 else [])
        print('k',k,'cambio',d,'ensayos',num,'soluciones',len(sols))
