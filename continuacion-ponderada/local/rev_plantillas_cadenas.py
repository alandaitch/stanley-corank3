"""Auditoría independiente de Hilbert por cadenas fijas. Incluye prefijos saturados."""
from collections import Counter
from functools import cache
from heapq import heappush, heappop
from itertools import product
from random import Random


def actual(rows,k,repeat):
    J=max(map(len,rows))-1
    targets={(0,)*J}
    for row in rows:
        fits=[]
        for perm in product(range(1,k+1),repeat=len(row)-1):
            if perm[0]>row[0] or any(x>y for x,y in zip(perm,row[1:])):continue
            if any(a<=b and not (repeat and a==b==k) for a,b in zip(perm,perm[1:])):continue
            fits.append(perm+(0,)*(J-len(perm)))
        targets={tuple(a+b for a,b in zip(u,v)) for u in targets for v in fits}
    return targets


def tight(row,stop):
    eff=[]
    for j,x in enumerate(row):
        u=min(x,eff[-1]-1 if eff else stop)
        if u<len(row)-j:return
        eff.append(u)
    return eff

def plain(rows,R,k):
    caps=[];J=len(R)
    for row in rows:
        u=tight((min(row[0],row[1]),)+row[2:],k)
        if u is None:return False
        caps.append(u)
    return all(R[i]<=sum(c[i] for c in caps if len(c)>i) and
               R[i]-(R[i+1] if i+1<J else 0)>=sum(len(c)>i for c in caps)
               for i in range(J))


def options(row,k):
    cap=(min(row[0],row[1]),)+row[2:];l=len(cap)
    out=[]
    for h in range(l+1):
        if min(cap[:h],default=k)<k:break
        high=tight(cap[h:],k-1)
        if high is None:continue
        base=(k,)*h+tuple(range(l-h,0,-1));slots=[]
        for j in range(1,(high[0] if high else 0)+1):
            end=h+sum(v-(l-h-i)>=j for i,v in enumerate(high))
            if end>h:slots.append((h,end)) # tiempos de fin entre h y end inclusive
        out.append((base,slots))
    return out


def matching(choice,R):
    J=len(R);res=[0]+list(R)+[0];start=Counter();release=[[] for _ in range(J+1)]
    for baseline,columns in choice:
        for j,v in enumerate(baseline,1):res[j]-=v
        for minimum,end in columns:
            start[minimum+1]+=1
            release[minimum].append(end)
    if min(res)<0:return False
    deadlines=[]
    for t in range(J+1):
        for last in release[t]:heappush(deadlines,last)
        count=res[t]-res[t+1]+start[t+1]
        if count<0 or count>len(deadlines):return False
        for _ in range(count):
            if heappop(deadlines)<t:return False
        if deadlines and deadlines[0]<=t:return False
    return not deadlines


def main():
    rng=Random(14181);stats=Counter()
    for trial in range(1000):
        k=rng.randint(2,5)
        rows=[tuple(rng.randint(1,k) for j in range(rng.randint(2,min(k+2,6)))) for _ in range(rng.randint(1,3))]
        J=max(map(len,rows))-1
        if trial%5==0:
            rows=[(k,)*len(row) for row in rows]
        a=actual(rows,k,False);b=actual(rows,k,True)
        if a!=b:stats['casos_necesitan_saturacion']+=1
        if J<=3 and trial%11==0:
            targets=set(product(range(k*len(rows)+1),repeat=J))
        else:
            targets={tuple(rng.randrange(k*len(rows)+1) for i in range(J)) for _ in range(20)}
        targets|=a|b
        opts=list(product(*(options(row,k) for row in rows)))
        for R in targets:
            assert plain(rows,R,k)==(R in a)
            assert any(matching(ch,R) for ch in opts)==(R in b)
        stats.update(plantillas=1,objetivos=len(targets),estrictas=len(a),con_saturacion=len(b))
    print(dict(stats))
if __name__=='__main__':main()
