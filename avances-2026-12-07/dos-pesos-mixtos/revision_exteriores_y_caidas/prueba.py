"""Control independiente de EXCF. Python 3.10+."""
from itertools import combinations,product
from math import comb


def lines(m,large):
    return list(large)+[frozenset(p) for p in combinations(range(m),2)
                        if not any(set(p)<=l for l in large)]


def vector(a,ls):
    n=sum(a)
    r=n-3
    # Conteo según soporte del complemento de cada independiente.
    counts=[0]*(r+1)
    for mask in range(1<<len(a)):
        support=[i for i in range(len(a)) if mask>>i&1]
        if any(set(support)<=line for line in ls):
            continue
        poly=[1]
        for i in support:
            nxt=[0]*(len(poly)+a[i])
            for j,v in enumerate(poly):
                for k in range(1,a[i]+1):
                    nxt[j+k]+=comb(a[i],k)*v
            poly=nxt
        for j in range(3,len(poly)):
            counts[n-j]+=poly[j]
    return [sum((-1)**(i-k)*comb(r-k,i-k)*counts[k] for k in range(i+1))
            for i in range(r+1)]


def test(a,ls):
    h=vector(a,ls)
    n=sum(a)
    drops=sum(x>y for x,y in zip(h,h[1:]))
    checks=0
    for s in range(3,n):
        b=[min(x,s) for x in a]
        masses=[sum(b[i] for i in line) for line in ls]
        worst=max(sum(g)-(u-1)*s for u in range(2,len(ls)+1)
                  for g in combinations(masses,u))
        checks+=1
        assert (worst<=sum(b))==(drops<=s-2)
        assert h[n-s-1]-(h[n-s-2] if n-s>1 else 0)==sum(b)-s-sum(
                                      max(v-s,0) for v in masses)
    e=len(a)-max(map(len,ls))
    for c in range(2,8):
        l=sum(sum(a[i] for i in L)>c for L in ls)
        if max(a)<=c:
            s=max(3,c,(l*c+1)//2)
            assert drops<=s-2
        elif e>(l-1)**2:
            p=next(i for i,x in enumerate(a) if x>c)
            assert all(x<=c or i==p for i,x in enumerate(a))
            assert all(p in L or sum(a[i] for i in L)<=l*c for L in ls)
    return checks


if __name__=='__main__':
    examples=[]
    for m in (3,4,5):
        shapes=[[]]
        if m>=4:
            shapes.append([[0,1,2]])
        if m==5:
            shapes.extend([[[0,1,2,3]],[[0,1,2],[0,3,4]]])
        for large in shapes:
            ls=lines(m,list(map(frozenset,large)))
            for a in product(range(1,5),repeat=m):
                examples.append(test(a,ls))
    print("Geometrías ponderadas",len(examples))
    print("Pares de geometría y corte",sum(examples))
