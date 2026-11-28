"""Problema exacto para cupos asignados por nivel; no necesita solver."""
from itertools import product,accumulate
from random import Random
from collections import Counter

def f(t,k):
    return min(1,t)+min(k-1,t)

def levels(slots,k):
    C=[sorted(v,reverse=True) for v in slots]
    C[0]=C[0][1::2]
    n=max(map(len,C))
    for j,row in enumerate(C):
        row.extend([0]*(n-len(row)))
        if j:
            C[j]=[min(v,k if p==k else max(0,p-1)) for v,p in zip(row,C[j-1])]
    return C

def box(U,k,lo,hi):
    n=len(U[0]);out=[];base=[0]*n
    for j in reversed(range(len(U))):
        if sum(base)>lo[j] or sum(U[j])<hi[j]:return
        left=hi[j]-sum(base)
        row=base[:]
        for i in range(n):
            extra=min(left,U[j][i]-base[i]);row[i]+=extra;left-=extra
        assert not left
        out.append(row);base=[f(x,k) for x in row]
    return out[::-1]

def literal(slots,k):
    # Etiquetas no ordenadas entre filas. Los cupos se comprueban por matching global.
    n=max([len(slots[0])//2]+[len(b) for b in slots[1:]])
    rows=[]
    for j,s in enumerate(slots):
        caps=sorted(s,reverse=True)
        cand=[]
        for vals in product(range(k+1),repeat=n):
            pos=[x for x in vals if x>0];need=sorted(pos*(2 if j==0 else 1),reverse=True)
            if len(need)<=len(caps) and all(t>=u for t,u in zip(caps,need)):
                cand.append((vals,sum(vals)))
        rows.append(cand)
    def assign(j,previous,R):
        if j==len(rows):yield tuple(R);return
        for lower,total in rows[j]:
            if all(old>=f(new,k) for old,new in zip(previous,lower)):
                yield from assign(j+1,lower,R+[total])
    return set(assign(0,(k,)*n,[]))

def main():
    stats=Counter();rng=Random(769319)
    for trial in range(1600):
        k=rng.randrange(1,6);J=rng.randrange(1,5);n=rng.randrange(1,3)
        S=[[rng.randrange(1,k+1) for _ in range(rng.randrange(2*n+1))]]+[[rng.randrange(1,k+1) for _ in range(rng.randrange(n+1))] for _ in range(J-1)]
        U=levels(S,k);target=literal(S,k)
        high=[sum(row) for row in U]
        for R in product(*(range(v+2) for v in high)):
            assert (box(U,k,R,R) is not None)==(R in target)
            stats['vectores exactos']+=1
        for _ in range(15):
            a,b=rng.choice(tuple(target)),rng.choice(tuple(target))
            lo,hi=zip(*(sorted((x,y)) for x,y in zip(a,b)))
            genuine=all(rr in target for rr in product(*(range(x,y+1) for x,y in zip(lo,hi))))
            assert (box(U,k,lo,hi) is not None)==genuine
            stats['cajas completas']+=1
        stats['plantillas']+=1
    print(dict(stats))
if __name__=='__main__':main()
