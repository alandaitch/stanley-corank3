"""Siembra la clase de la cuádruple. Reconstruye todos los grados tras cada elección."""
from collections import defaultdict
from itertools import combinations,accumulate
from random import Random
from perfil_simple import incidence
from recta_y_centro import check_h
from exteriores_en_dos_listas import cuts


def term(q,small,anch,origin,w,b=1):
    n=len(w);ls=[]
    for i,L in enumerate(q):
        extra=[7+j for j,v in enumerate(anch) if i in v]
        G=(*L,*extra)
        if len(G)>2:ls.append(G)
    ls.append(list(range(7,n)))
    return ls


def run(rng,m):
    pre=[[0,1,2,3],*[ [i,4+i%3,4+(i+1)%3] for i in range(m)]]
    Q=incidence(7,pre);ordinary=[i for i,L in enumerate(Q) if len(L)==2]
    for _ in range(1000):
        rest=ordinary[:];rng.shuffle(rest);T=[1]
        mate=next((i for i in rest if not set(Q[i])&set(Q[1])),None)
        if mate is None:continue
        T.append(mate);rest.remove(mate)
        tris=next((x for x in combinations(rest,3) if len(set(sum([list(Q[i]) for i in x],[])))==6),None)
        if tris:break
    else:return None
    anchors=[[0],T,list(tris)]
    if m>1:anchors.append([2])
    remains=[i for i in rest if i not in tris]
    rng.shuffle(remains)
    for i in remains[:rng.randrange(len(remains)+1)]:anchors.append([i])
    anchors.extend([[] for _ in range(rng.randrange(4))])
    b=rng.randrange(1,7);w=[b]*7+[rng.randrange(1,16) for _ in anchors]
    use0=rng.choice((True,False))
    if not use0:w[7]=0
    axes=defaultdict(list)
    groups=[tuple(sorted([len(Q[j]) for j in p]+[1]*(7-sum(len(Q[j]) for j in p)),reverse=True))
            for p in anchors]
    for i,g in enumerate(groups[1:],1):axes[int(3 in g)].append(i)
    for arr in axes.values():arr.sort(key=lambda i:len(groups[i]),reverse=True)
    W=[];N=7*b+w[7]
    for s in (1,2,3):
        d=2 if s<=m else 1
        comp=[d*b,w[7]]+[b]*(7-s-d)
        for x in accumulate(comp[:-1]):
            if 0<x<N-s*b:W.append((x,N-s*b-x,s*b))
    words=[(1,3,5),(1,2,4)];done=[0];ct=0
    while any(axes.values()):
        a=rng.choice([j for j,l in axes.items() if l]);p=axes[a].pop()
        words[a]=next(v for v in cuts(groups[p]) if set(words[a])<=set(v))
        cuts_p=[x*b for x in words[a]]+([7*b] if N>7*b else [])
        z=1-a
        for xyz in W:assert any(xyz[2]<=d<=N-xyz[a] for d in cuts_p);ct+=1
        nextboxes=[]
        for xyz in W:
            u=list(xyz);u[z]+=w[7+p];nextboxes.append(tuple(u))
        for d in cuts_p:
            u=[N-d,N-d,d];u[z]=w[7+p];nextboxes.append(tuple(u))
        W=nextboxes;done.append(p);N+=w[7+p]
    # Eliminamos la clase ficticia de peso cero, si correspondiera.
    ls=term(Q,None,anchors,None,w)
    if not use0:
        ls=[[i-int(i>7) for i in L if i!=7] for L in ls]
        ls=[L for L in ls if len(L)>=3];w.pop(7)
    return ct,check_h(W,len(w),ls,w),use0
if __name__=='__main__':
    rng=Random(433905);count=mon=windows=zero=0
    for m in (1,2,3):
        for _ in range(35):
            r=run(rng,m)
            if r:
                a,b,p=r;windows+=a;mon+=b;zero+=not p;count+=1
    print('Geometrías',count,'de ellas con centro virtual',zero,'ventanas',windows,'monomios',mon)
