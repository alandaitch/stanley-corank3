"""Rellena las zonas libres con parejas de rectas. Control por incidencias y polinomios."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from banda_rayos import residual_rows

def fill_top(g,S,ell,remaining):
    a=ell-1
    regions=[]
    for x in range(g-1-a,-1,-a):
        if not remaining[0]:break
        pairs=min(x//ell,(remaining[0]-1)//2)
        regions.append((x,pairs*ell));remaining[0]-=2*pairs+1
    out=[]
    for h in reversed(range(g)):
        cut=set(range(h,S+1))|{0}
        for x,rows in regions:
            if h>=rows+a:continue
            if h>=rows:
                u=rows+a-h
                assert 1<=u<=a and h<=x+a-u
                cut.difference_update(range(x+a-u+1,x+a))
            else:
                assert h<=x
                cut.difference_update(range(x+1,x+a))
                split=h%ell
                if 0<split<a:cut.add(x+split)
        linear=sorted(cut);out.append([j-i for i,j in zip(linear,linear[1:])])
    return out

def stacked(groups,external,stats):
    gs=list(map(len,groups));G=gs[-1];S=max(gs[:-1])-1;k=sum(gs[:-1]);W=k+G
    sizes=list(map(len,external));ell=max(sizes);J=ell-2
    remaining=[sizes.count(ell)];bands=[]
    for g in gs[:-1]:bands.extend(fill_top(g,S,ell,remaining))
    paid=sizes.count(ell)-remaining[0]
    demand=[ell]*remaining[0]+[l for l in sizes if l!=ell]
    top=max(demand)-2
    gain=paid*(comb(ell,2)-1)
    initial=len(external)+sum(comb(g,2) for g in gs[:-1])-k*S
    threshold=k//2+comb(top,2)+top-1
    if initial+gain<threshold:return
    mat=residual_rows(G-S,k,demand) if top else [[1]*(G-S+k-v-1) for v in range(k)]
    prev=None;mom=Counter();target=Counter({0:1,W-1:sum(sizes)+sum(g for g in gs if g>=2)-W})
    for l in sizes+[g for g in gs if g>=2]:target[W-l]-=1
    target[W]=-sum(target.values());ends=list(accumulate(gs))[:-1]
    for v,(left,right) in enumerate(zip(bands,mat),1):
        row=left+right;w=sum(row);assert w==W-v
        cuts=list(accumulate(row))[:-1];assert len(cuts)>0
        if prev: assert all(t in prev or t+1 in prev for t in cuts)
        prev=set(cuts);assert any(v<=r<=v+row[0] for r in ends)
        # Multiplicar (1-y)^3 por cada sección de espesor 1 y sumarlas.
        shift=v-1
        mom[shift]+=1;mom[shift+1]-=1
        for a in row:mom[shift+w-a]-=1;mom[shift+w-a+1]+=1
        mom[shift+w]+=len(cuts);mom[shift+w+1]-=len(cuts)
    assert all(mom[d]==target[d] for d in set(mom)|set(target))
    stats.update(geometrias=1,pisos=k,rectas_pagadas=paid,tableros_estrechos=G-S<ell,
                 presupuesto_inicial_insuficiente=initial<threshold,K_uno=G-S==1)

def main():
    stats=Counter()
    for q,n in ((7,4),(11,5),(13,6),(17,6),(19,7),(23,7),(29,9),(31,7),(37,9),(41,10),(43,9)):
        groups=[list(range(i*q,(i+1)*q)) for i in range(n)]
        lines=[[i*q+(u*i+v)%q for i in range(n)] for u,v in product(range(q),repeat=2)]
        for jump in sorted({0,1,n-1,q//3,q//2}):
            extra=list(range(n*q,n*q+jump));gs=groups[:-1]+[groups[-1]+extra]
            ext=lines+[[u,v] for u in extra for G in gs[:-1] for v in G]
            allpairs=set()
            for seq in gs+ext:
                for a,b in combinations(seq,2):
                    p=tuple(sorted((a,b)));assert p not in allpairs;allpairs.add(p)
            assert len(allpairs)==comb(n*q+jump,2)
            stacked(gs,ext,stats)
    print(dict(stats))
if __name__=='__main__':main()
