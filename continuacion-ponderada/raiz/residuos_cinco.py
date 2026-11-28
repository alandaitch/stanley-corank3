from itertools import combinations
from fractions import Fraction as F

def pulsos(seq,q):
    P=len(seq);k=seq.count(q);b=[P*(x==q)-k for x in seq];T=[0,0]
    for r in range(P-1):T.append(2*T[-1]-T[-2]+b[r])
    return [P*x-r*T[P] for r,x in enumerate(T[:-1])]

def palabras(m,n,k):
    # m tramos, n alcanzan 2, k alcanzan 3. Empieza cualquier tramo con cero.
    for ix in combinations(range(m),n):
        for jx in combinations(ix,k):
            yield tuple(y for j in range(m) for y in range(2+(j in ix)+(j in jx)))

def probar(m,n,k):
    P=2*m+n+k;best=100000
    for seq in palabras(m,n,k):
        D=[pulsos(seq,j) for j in (1,2,3)]
        gaps=[F(seq.count(j),P)-c for j,c in [(1,F(1,3)),(2,F(1,5)),(3,F(1,10))]]
        v=max(max(d)/max(x*P**2,F(1,10**4)) for d,x in zip(D,gaps))
        if v<best:best=v;w=seq;dr=D
    print(m,n,k,'P',P,'cota',float(best),'máximos',[max(a) for a in dr],'mínimos',[min(a) for a in dr],'palabra',''.join(map(str,w)),flush=True)
    return w,dr
if __name__=='__main__':
    for p in [(3,2,1),(7,4,2),(10,6,3),(6,4,2),(4,2,1),(7,5,2),(9,6,3)]:probar(*p)
