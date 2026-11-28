"""Busca una sucesión consecutiva de anclas compartidas sobre la cadena de umbrales."""
from itertools import combinations,permutations
from anclas_por_columnas import realize
from ancla_doble_siempre import validate
def consecutive(n,blocks):
    ids={(i,k):1+j for j,(i,k) in enumerate(combinations(range(n),2))}
    efix=set(e for B in blocks for e in B)
    graph=[];var=lambda i,k:ids.get((i,k),0)
    def constraint(a,b,lo,hi): # lo <= a - b <= hi
        graph.extend([(b,a,hi),(a,b,-lo)])
    for i,k in ids:constraint(var(i,k),var(i,k-1),0,int((i,k) not in efix))
    present=set()
    for j in range(len(blocks)+1):
        for i in range(n-1):
            diff=0
            for k in range(i+1,n):
                diff+=int((i,k) in present)-int((i+1,k) in present)
                constraint(var(i,k),var(i+1,k),-diff,1-diff)
        if j<len(blocks):present.update(blocks[j])
    V=1+len(ids);dist=[0]*V
    for _ in range(V):
        same=True
        for a,b,w in graph:
            if dist[a]+w<dist[b]:dist[b]=dist[a]+w;same=False
        if same:break
    else:return None
    H={e for e in ids if dist[var(*e)]-dist[var(e[0],e[1]-1)]==1}
    final=set(ids)-efix-H
    order=realize(n,H)+list(blocks)+list(reversed(realize(n,final)))
    validate(range(n),order)
    return order
def all_pm(S):
    if not S:yield ();return
    x=min(S)
    for y in S-{x}:
        for rest in all_pm(S-{x,y}):yield ((x,y),)+rest
if __name__=='__main__':
    from collections import Counter
    stats=Counter()
    for ps in all_pm(set(range(8))):
        for j in range(1,4):
            a=(ps[0],ps[j]);b=tuple(z for z in ps if z not in a)
            ok=consecutive(8,[a,b]) is not None or consecutive(8,[b,a]) is not None
            stats[ok]+=1
            if not ok and stats[ok]==1:print('primer contraejemplo',a,b)
    print('dos anclas disjuntas, ocho exteriores',dict(stats))
