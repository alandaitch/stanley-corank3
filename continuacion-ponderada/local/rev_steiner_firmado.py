"""Auditoría de D doble prima en diseños de rectas sobre cuerpos primos."""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt
from random import Random


class Design:
    def __init__(self, family, q, dim):
        self.family, self.q, self.dim = family, q, dim
        if family == 'binario':
            self.v, self.r = 2**dim - 1, 3
            self.points = range(1, self.v + 1)
        elif family == 'afin':
            self.v, self.r = q**dim, q
            self.points = list(product(range(q), repeat=dim))
        elif family == 'proyectivo':
            assert dim == 2
            self.v, self.r = q*q+q+1, q+1
            self.points = [(*x, 1) for x in product(range(q), repeat=2)]
            self.points += [(1,j,0) for j in range(q)] + [(0,1,0)]
        self.d = (self.v-1) // (self.r-1)
        self.B = self.v*self.d // self.r
        assert self.v*self.d == self.r*self.B and self.d >= 100

    def normalize(self, vec):
        v = [x%self.q for x in vec]
        f = pow(next(x for x in v if x), -1, self.q)
        return tuple(x*f%self.q for x in v)

    def secant(self, a, b):
        if self.family == 'binario':
            return tuple(sorted([a, b, a^b]))
        if self.family == 'proyectivo':
            return self.normalize((a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]))
        direction = self.normalize([y-x for x,y in zip(a,b)])
        pivot = next(i for i,t in enumerate(direction) if t)
        intercept = tuple((x-a[pivot]*z)%self.q for x,z in zip(a,direction))
        return direction,intercept

    def histogram(self, weights):
        multi = {}
        for a,b in combinations(weights,2):
            multi.setdefault(self.secant(a,b),set()).update((a,b))
        singles = Counter({x:self.d for x in weights})
        result = Counter()
        for points in multi.values():
            assert len(points) <= self.r
            result[self.r+sum(weights[p]-1 for p in points)] += 1
            for p in points: singles[p] -= 1
        for p,j in singles.items():
            result[self.r+weights[p]-1] += j
        result[self.r] += self.B-result.total()
        assert sum(k*j for k,j in result.items()) == (self.v+sum(x-1 for x in weights.values()))*self.d
        return result


class Rows:
    """Árbol de frecuencias. Cada rango se resuelve desde las longitudes menores."""
    def __init__(self,k,K):
        self.k=k
        self.a=[0]+[j&-j for j in range(1,k+1)]
        self.total=k
        self.add(k,K-1)
    def add(self,j,z):
        self.total+=z
        while j<=self.k:
            self.a[j]+=z
            j+=j&-j
    def below(self,j):
        t=0
        while j:
            t+=self.a[j]
            j-=j&-j
        return t
    def order(self,j):
        assert 1<=j<=self.total
        pos=0
        for i in reversed(range(self.k.bit_length())):
            nxt=pos+(1<<i)
            if nxt<=self.k and self.a[nxt]<j:
                pos=nxt
                j-=self.a[nxt]
        return pos+1


def verify(space,weights):
    d,v=space.d,space.v
    ex=sum(a-1 for a in weights.values())
    n=v+ex;hist=space.histogram(weights)
    K=max(hist);hist[K]-=1
    J=max(s for s,c in hist.items() if c)-2
    k=n-K;assert J<k
    degrees=getattr(space,"selected_degrees",dict.fromkeys(weights,d))
    b=space.B-1-sum(degrees[p]-1 for p in weights)
    R=[sum(c*max(0,s-i-1) for s,c in hist.items())-
       sum((degrees[p]-1)*max(0,a-i-1) for p,a in weights.items()) for i in range(1,J+1)]
    assert b+sum(R)+R[0]==K*k+comb(k,2)
    assert all(a>b for a,b in zip(R,R[1:])) and R[-1]>0
    if J>=2:
        assert b>=(k+1+isqrt(R[0]-R[1]))//3+comb(J,2)
    for i in range(2,J+1):
        delta=R[i-2]-R[i-1]
        assert R[i-1]-k<=delta+(i+1)*comb(delta,2)
    rows=Rows(k,K)
    remaining=R[:];paid=[0]*J;parts=Counter()
    rounds=0;strict=0
    while any(remaining):
        while not remaining[-1]:
            remaining.pop()
        p=len(remaining);assert rows.total>p
        f=rows.order(rows.total-p)
        offered=[min(k,f+p-j) for j in range(p+1)]
        q=next((j for j in range(p) if offered[j+1]>remaining[j]),p)
        chain=offered[1:q+1]+remaining[q:]
        assert all(a>b or a==b==k for a,b in zip(chain,chain[1:]))
        if q:
            for _ in range(q+1):
                rows.add(rows.order(rows.total),-1)
            strict+=offered[0]-offered[1]
        for j in range(q,p):
            for _ in range(1+int(j==0)):
                need=chain[j]
                h=rows.order(rows.below(need-1)+1)
                rows.add(h,-1)
        for j,h in enumerate(chain):paid[j]+=h
        for j,h in enumerate(chain):
            parts[j+2]+=h-(chain[j+1] if j+1<p else 0)
        remaining=[remaining[j]-chain[j] for j in range(q)]
        rounds+=1
    assert paid==R
    for m in range(3,K+1):
        # Numerador en exponente n-m, incluyendo la recta principal.
        a=parts[m]-parts[m-1]-int(m==K)
        geom=-(hist[m]+int(m==K))+sum(degrees[p]-1 for p,a in weights.items() if a==m)
        assert a==geom
    return rounds,strict


def main():
    rng=Random(170929);all_stats=Counter()
    designs=[Design('binario',2,e) for e in [8,9,10,11]]
    designs += [Design('afin',q,m) for q,m in [(3,6),(3,7),(5,4),(7,4),(17,3),(101,2),(211,2)]]
    designs += [Design('proyectivo',q,2) for q in [101,211]]
    for S in designs:
        stats=Counter()
        for trial in range(8):
            budget=S.d//100
            pick=rng.sample(S.points,min(budget,len(S.points)))
            weights={}
            for p in pick:
                if not budget:break
                a=1+(1 if trial%3==0 else min(budget,S.r-1) if trial%3==1 else rng.randint(1,min(budget,S.r-1)))
                weights[p]=a;budget-=a-1
            if trial>=6 and S.family=="binario" and S.d//100>=6:
                h=S.d//100
                weights=dict.fromkeys([1,2,3]+rng.sample(range(4,S.v+1),h-3),3)
                assert len(weights)<=h and 6<=h
                stats["con_triple_pesada"]+=1
            elif trial>=6 and S.r==3 and S.d//100>=6:
                h=S.d//100
                triple=[(x,)+(0,)*(S.dim-1) for x in range(3)]
                more=rng.sample([p for p in S.points if p not in triple],h-3)
                weights=dict.fromkeys(triple+more,3)
                stats["con_triple_pesada"]+=1
            if sum(w-1 for w in weights.values())>S.d//100:
                stats["exceso_superior_global"]+=1
            rounds,strict=verify(S,weights)
            stats.update(casos=1,rondas=rounds,pendientes=strict)
            all_stats['mayor_peso']=max(all_stats['mayor_peso'],max(weights.values()))
            all_stats['mayor_soporte']=max(all_stats['mayor_soporte'],len(weights))
        print(S.family,S.q,S.dim,'v,r,d',S.v,S.r,S.d,dict(stats),flush=True)
        all_stats.update(stats)
    print('Totales',dict(all_stats))
if __name__=='__main__':main()
