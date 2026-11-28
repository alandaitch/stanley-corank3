"""Busca marcas en esquinas de bloques ponderados. Compara primero volúmenes de distancias."""
from itertools import combinations, permutations, product
from collections import Counter
from dataclasses import dataclass

def series(a,b,shift,hist):
    for i in range(a):
        for j in range(b):
            hist[i+j+shift]+=1

def profile(lines,p,w):
    hist=Counter()
    for line in lines:
        if p in line:
            continue
        for s,i in enumerate(line):
            for t in range(s+1,len(line)):
                series(w[i],w[line[t]],sum(w[k] for k in line[s+1:t]),hist)
    return hist

def split(groups):
    for perm in product(*(permutations(g) for g in groups)):
        yield tuple(p for g in perm for p in g)

def enumerate_candidates(lines,p,w):
    groups=[tuple(sorted(set(l)-{p})) for l in lines if p in l]
    target=profile(lines,p,w)
    moment=sum(k*v for k,v in target.items())
    tested=0
    for gs in permutations(groups):
        indices=[i for i,g in enumerate(gs) for _ in g]
        for rows in split(gs):
            cum_y=[0]
            for i in rows:
                cum_y.append(cum_y[-1]+w[i])
            for cols in split(gs):
                cum_x=[0]
                for j in cols:
                    cum_x.append(cum_x[-1]+w[j])
                xy=[(i,j) for i in range(len(rows)) for j in range(len(cols))
                    if indices[i]<indices[j]]
                corners=[n for n,(i,j) in enumerate(xy)
                         if (i+1,j) not in xy and (i,j-1) not in xy]
                options=sorted(set(range(len(xy)))-set(corners))
                nearer=[]; volumes=[]; moment0=0
                for i,j in xy:
                    near=sorted((cum_y[ii+1]-cum_y[i+1]+cum_x[j]-cum_x[jj],k)
                                for k,(ii,jj) in enumerate(xy) if i<=ii and jj<=j)
                    nearer.append(near)
                    a,b=w[rows[i]],w[cols[j]]
                    volumes.append(a*b)
                    moment0+=a*b*(a+b-2)//2
                for more in combinations(options,target[0]-len(corners)):
                    tested+=1
                    mark=set(corners)|set(more)
                    gaps=[next(d for d,k in near if k in mark) for near in nearer]
                    if sum(v*g for v,g in zip(volumes,gaps))+moment0!=moment:
                        continue
                    h=Counter()
                    for (i,j),g in zip(xy,gaps):
                        series(w[rows[i]],w[cols[j]],g,h)
                    if h==target:
                        return tested,(rows,cols,[xy[k] for k in sorted(mark)])
    return tested,None

if __name__=='__main__':
    lines=[sorted([i,(i+1)%7,(i+3)%7]) for i in range(7)]
    for w in [[1]*7,list(range(1,8)),[1,2,4,8,16,32,64],[2,3,5,7,11,13,17]]:
        count,first=enumerate_candidates(lines,0,w)
        print('Fano, centro 0, pesos',w,'tableros probados',count,'certificado',first,flush=True)
