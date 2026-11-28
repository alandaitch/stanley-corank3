"""Construye pilas de secantes ancladas; incluye incidencias racionales proyectivas."""
from itertools import combinations,accumulate
from collections import Counter
from random import Random
from math import comb

def audit(k,h,w,slots,tag,stats):
    # Cada ficha es una secante virtual o real. Las reales de la misma ancla son contiguas.
    L=frozenset(range(k,k+h));m=k+h;edges=set(combinations(range(k),2))
    assert {v for group,_ in slots for v in group}==edges
    anchors={a for _,a in slots if a is not None};assert len(anchors)==sum(a is not None for g,a in slots)
    flats=[L];points=set(range(m));covered=set(combinations(sorted(L),2))
    for group,a in slots:
        assert len({v for e in group for v in e})==2*len(group)
        if a is None:continue
        for x,y in group:
            l=frozenset((x,y,a));flats.append(l);ps=set(combinations(sorted(l),2));assert ps.isdisjoint(covered);covered|=ps
    flats += [frozenset(e) for e in combinations(points,2) if e not in covered];stats['secantes con ancla compartida']+=sum(len(g) for g,a in slots if len(g)>1)
    slots=[([],a) for a in L-anchors]+slots
    ranks=[];tops=[];removed=0
    for v in range(k):
        N={*range(v+1,k),*L};groups=[]
        for edges,a in slots:
            S=set() if a is None else {a}
            S.update(y for edge in edges if v in edge for y in edge if y in N)
            if S:groups.append(frozenset(S))
        assert set(groups)=={t&N for t in flats if v in t and t&N}
        cs=list(accumulate(sum(w[y] for y in t) for t in groups))[:-1];V=sum(w[y] for y in N)
        assert ranks==[] or all(any(c<=a<=c+w[v] for a in ranks) for c in cs)
        ranks=cs;removed+=w[v];tops.extend((c-1,V-c-1,removed-1) for c in cs)
    n=sum(w);assert all(sum(t)==n-3 for t in tops)
    # Calculamos la unión geométrica mediante secciones x,y y máxima altura z.
    H=Counter()
    for x in range(1+max(a for a,b,c in tops)):
        yl=sorted(((y,z) for a,y,z in tops if a>=x),reverse=True);last=0;profile=[]
        for y,z in yl:
            if z>=last:profile.append((y,z));last=z+1
        z0=0
        for y,z in profile:
            for t in range(z0,z+1):H[x+t]+=1;H[x+t+y+1]-=1
            z0=z+1
    hseq=list(accumulate(H[d] for d in range(n-2)))
    num=Counter({0:1});num.subtract(n-sum(w[x] for x in l) for l in flats)
    for i,p in enumerate(w):num[n-p]+=sum(i in g for g in flats)-1
    geo=[sum(s*comb(d-e+2,2) for e,s in num.items() if e<=d) for d in range(n-2)]
    assert hseq==geo;stats[tag]+=1;stats['monomios']+=sum(hseq)

def slots_genericos(k,r,mezcla):
    order=sorted(combinations(range(k),2),key=lambda t:(-(t[1]-t[0]),-t[0]))
    sets=[];a=k
    while order:
        edge=order.pop(0);group=[edge];used=set(edge)
        while mezcla and order and used.isdisjoint(order[0]) and r.randrange(4):
            e=order.pop(0);group.append(e);used.update(e)
        if len(group)==1 and r.randrange(3)==0:sets.append((group,None))
        else:sets.append((group,a));a+=1
    return sets,max(2,a-k+r.randrange(3))

def racional(k):
    # Puntos de la parábola x -> x²; pendiente de secante igual x_i+x_j.
    xs=[(100**(i//4))*(10+[0,1,4,3][i%4]) for i in range(k)]
    order=sorted(combinations(range(k),2),key=lambda t:(-(t[1]-t[0]),-t[0]));freq=Counter(xs[i]+xs[j] for i,j in order)
    p=0;sets=[];a=k
    while p<len(order):
        e=order[p];s=sum(xs[i] for i in e);q=p+1
        while q<len(order) and sum(xs[i] for i in order[q])==s:q+=1
        if q-p==freq[s] and (q-p>1 or s%3==0):sets.append((order[p:q],a));a+=1
        else:sets.extend(([v],None) for v in order[p:q])
        p=q
    return sets,max(a-k,2)

if __name__=='__main__':
    rng=Random(923401);st=Counter()
    for k in range(2,15):
        for j in range(8):
            slots,h=slots_genericos(k,rng,j%2);w=sorted(rng.choices(range(1,8),k=k),reverse=True)+rng.choices(range(1,5),k=h)
            audit(k,h,w,slots,'sistemas abstractos',st)
        if k>=4:
            slots,h=racional(k);w=list(range(k,0,-1))+rng.choices(range(1,5),k=h)
            audit(k,h,w,slots,'sistemas racionales',st)
    print(dict(st))
