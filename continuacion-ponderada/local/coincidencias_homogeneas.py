"""Construye listas globales para anclas repetidas con reserva exterior independiente."""
from itertools import combinations
from collections import Counter
from random import Random
rng=Random(817991)
def build(n,blocks,r):
    # 0..r contienen al menos un extremo de cada arista no privada.
    special={e for b in blocks for e in b}
    private=[[((i,j),) for j in range(i+1,n) if (i,j) not in special] for i in range(n)]
    rows=[0]*n;out=[]
    def fill(target):
        assert all(a<=b for a,b in zip(rows,target))
        for level in range(1,max(target)+1):
            for i in range(n):
                if rows[i]<level<=target[i]:
                    assert rows[i]==level-1 and private[i]
                    rows[i]+=1;out.append(private[i].pop())
                    assert all(0<=x-y<=1 for x,y in zip(rows,rows[1:]))
    h=0
    for B in blocks:
        u=[int(any(i==a for a,b in B)) for i in range(n)]
        assert not any(u[r+1:])
        s=sum(z and (j==0 or not u[j-1]) for j,z in enumerate(u))
        before=[h+sum(max(0,u[j+1]-u[j]) for j in range(i,r)) if i<=r else max(0,h-(i-r-1)) for i in range(n)]
        fill(before);out.append(B)
        for i,z in enumerate(u):rows[i]+=z
        assert all(0<=x-y<=1 for x,y in zip(rows,rows[1:]))
        h+=s
        after=[max(0,h-max(0,i-r)) for i in range(n)]
        fill(after)
    assert h<=n-r-1
    fill([n-i-1 for i in range(n)])
    return out
def verify(n,blocks):
    used=set();deg=[0]*n
    for b in blocks:
        vertices=[x for e in b for x in e];assert len(vertices)==len(set(vertices))
        assert not used&set(b);used.update(b)
        for i,j in b:deg[i]+=1
        assert all(0<=x-y<=1 for x,y in zip(deg,deg[1:]))
    assert used==set(combinations(range(n),2))
def main():
    st=Counter()
    # Un ancla con cualquier número de parejas disjuntas; q parejas, q cierres posteriores.
    for q in range(2,27):
        perm=list(range(q,2*q));rng.shuffle(perm)
        B=[tuple((i,v) for i,v in enumerate(perm))]
        verify(2*q,build(2*q,B,q-1));st['emparejamientos']+=1
    for _ in range(100):
        p=rng.randrange(4,10);buckets=[];used=set()
        for j in range(rng.randrange(2,8)):
            ee=list(range(p));rng.shuffle(ee);B=tuple(sorted(tuple(sorted(v)) for v in zip(ee[::2],ee[1::2]) if tuple(sorted(v)) not in used))
            if len(B)>=2:buckets.append(B);used.update(B)
        if not buckets:continue
        h=sum(sum((i==0 or i-1 not in {a for a,b in B}) for i in {a for a,b in B}) for B in buckets)
        n=p+h;head=p-1
        verify(n,build(n,buckets,head));st['espacios']+=1;st['aristas compartidas']+=len(used)
    print(dict(st))
if __name__=='__main__':main()
