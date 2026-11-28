"""Refinamiento exacto de una palabra de anclas al añadir un vértice, con citas arbitrarias."""
from collections import deque
from itertools import combinations
from random import Random
from ancla_doble_siempre import validate
def extend(k,col,order):
    if not order:return [col[0,1]]
    q=len(order);size=2*q*k
    def node(j,i):return j*k+i
    edges=[[] for _ in range(size)];ones=set();zeros=set();deg=[0]*k;current={}
    inverse={s:i for i in range(k) if (s:=col[i,k]) in order}
    oldc={c:[] for c in order}
    for i,v in combinations(range(k),2):oldc[col[i,v]].append(i)
    for t,c in enumerate(order):
        for side in [0,1]:
            stage=2*t+side;current[stage]=deg.copy()
            for i in range(k-1):
                d=deg[i]-deg[i+1];assert d in [0,1]
                a,b=(i,i+1) if d else (i+1,i)
                edges[node(stage,a)].append(node(stage,b))
            if not side:
                for row in oldc[c]:deg[row]+=1
        v=inverse.get(c)
        for i in range(k):
            a=node(2*t,i);b=node(2*t+1,i)
            edges[a].append(b)
            if i==v:zeros.add(a);ones.add(b)
            else:edges[b].append(a)
            if t+1<q:edges[b].append(node(2*t+2,i))
    reach=set(ones);todo=deque(reach)
    while todo:
        for v in edges[todo.popleft()]:
            if v not in reach:
                reach.add(v);todo.append(v)
    if reach&zeros:return None
    done=set();new=[]
    def add(rows,p):
        for i in sorted(rows,key=lambda x:(p[x],x)):new.append(col[i,k])
        done.update(rows)
    for t,c in enumerate(order):
        now={i for i in range(k) if node(2*t,i) in reach}
        add(now-done,current[2*t]);new.append(c)
        if c in inverse:done.add(inverse[c])
        assert done=={i for i in range(k) if node(2*t+1,i) in reach}
    add(set(range(k))-done,current[2*q-1])
    return new
def grow(n,C):
    word=[]
    for k in range(1,n):
        word=extend(k,C,word)
        if word is None:return
        groups={v:[] for v in word}
        for e in combinations(range(k+1),2):groups[C[e]].append(e)
        validate(range(k+1),[groups[v] for v in word])
    return word
def brute(k,C,order):
    from functools import lru_cache
    groups={}
    for u,v in combinations(range(k+1),2):groups.setdefault(C[u,v],[]).append((u,v))
    ids=list(groups);o=[ids.index(c) for c in order];m=len(ids)
    @lru_cache(None)
    def search(mask):
        if mask+1==1<<m:return True
        eligible=next((i for i in o if not (mask>>i&1)),None)
        for t,g in enumerate(ids):
            if mask>>t&1 or (t in o and t!=eligible):continue
            M=mask|1<<t
            E={e for j,c in enumerate(ids) if M>>j&1 for e in groups[c]}
            deg=[[sum((i,x) in E for x in range(i+1,z+1)) for z in range(k+1)] for i in range(k+1)]
            if all(0<=deg[i][z]-deg[i+1][z]<=1 for i in range(k) for z in range(i+1,k+1)):
                if search(M):return True
        return False
    return search(0)
if __name__=='__main__':
    rng=Random(819922);good=bad=0
    for _ in range(160):
        n=rng.randrange(4,7);todo=set(combinations(range(n),2));C={};c=0
        while todo:
            listing=list(todo);rng.shuffle(listing);occ=set()
            for i,j in listing:
                if not occ&{i,j} and (not occ or rng.randrange(4)==0):C[i,j]=c;todo.remove((i,j));occ|={i,j}
            c+=1
        old=grow(n-1,C)
        if old is None:continue
        w=extend(n-1,C,old);ok=brute(n-1,C,old)
        assert (w is not None)==ok
        if ok:good+=1
        else:bad+=1
    print('Comparaciones con todas las intercalaciones: positivas',good,'negativas',bad)
