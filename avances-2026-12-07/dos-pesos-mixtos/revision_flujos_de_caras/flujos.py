"""Enumeración de cortes y repartos sobre discos con datos perturbados."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

home = Path(__file__).resolve().parent.parent
for folder in (home, home.parent/"rev_redes_oblicuas"):
    if (folder/"revision_redes_oblicuas"/"redes.py").exists():
        sys.path.insert(0,str(folder/"revision_redes_oblicuas"))
        break
from redes import det, faces, inside, mass, minimal, side, sides, test_series

rng = Random(2618)


def disk(n,S):
    E = minimal(S,n)
    while True:
        F = faces(n,E)
        pair = next(((f,e) for f in F for e in sides(f)
                     if e in E and mass(f,n)==mass(e,n)),None)
        if pair is None:
            break
        E.remove(pair[1])
    arcs = {}
    for i,P in enumerate(F):
        for k,w in enumerate(P):
            v = P[k-1]
            assert (v,w) not in arcs
            arcs[v,w] = i
    border = [((n-i,i,0),(n-1-i,i+1,0)) for i in range(n)]
    border+= [((0,n-i,i),(0,n-1-i,i+1)) for i in range(n)]
    border+= [((i,0,n-i),(i+1,0,n-1-i)) for i in range(n)]
    assert all(e in arcs for e in border)
    dual = [(arcs[u,v],arcs[v,u]) for u,v in E]
    return F, E, dual, border, [arcs[e] for e in border]


def distributions(rem,edges,cap):
    # Por variable, acotar con las masas restantes de ambas caras.
    rem = rem.copy()
    remaining = [0]*len(rem)
    for (i,j),d in zip(edges,cap):
        remaining[i]+=d
        remaining[j]+=d
    if any(s<0 or s>t for s,t in zip(rem,remaining)):
        return []
    solutions = []
    stack = []

    def process(k):
        if k==len(edges):
            assert not any(rem)
            solutions.append(tuple(stack))
            return
        i,j = edges[k]
        d = cap[k]
        remaining[i]-=d
        remaining[j]-=d
        lo = max(0,d-rem[j],rem[i]-remaining[i])
        hi = min(d,rem[i],d-rem[j]+remaining[j])
        for x in range(lo,hi+1):
            rem[i]-=x
            rem[j]-=d-x
            stack.append(x)
            process(k+1)
            stack.pop()
            rem[j]+=d-x
            rem[i]+=x
        remaining[i]+=d
        remaining[j]+=d

    process(0)
    return solutions


def verify_embedding(n,F,E,bd,M,cap,flows,original):
    step = {}
    for i,(u,v) in enumerate(E):
        x,y,z = (f[i] for f in flows)
        assert min(x,y,z)==0 and max(x,y,z)==cap[i]
        step[u,v] = (z-x,x-y,y-z)
        step[v,u] = (x-z,y-x,z-y)
    for i,e in enumerate(bd):
        step[e] = ((-1,1,0),(0,-1,1),(1,0,-1))[i//n]
    coords = {bd[0][0]:(n,0,0)}
    while True:
        count = len(coords)
        for (u,v),a in step.items():
            if u not in coords:
                continue
            p = tuple(x+y for x,y in zip(coords[u],a))
            assert coords.setdefault(v,p)==p
        if len(coords)==count:
            break
    sites = {v for P in F for v in P}
    assert set(coords)==sites and len(set(coords.values()))==len(sites)
    assert all(min(q)>=0 for q in coords.values())
    if original:
        assert all(coords[q]==q for q in sites)

    # Distancia por relajaciones sin datos geométricos de los sitios.
    for k in range(3):
        onside = {v for j,e in enumerate(bd) if j//n==(k+1)%3 for v in e}
        dist = {v:0 if v in onside else 10*n*n for v in sites}
        while True:
            old = dict(dist)
            for (v,w),d in list(zip(E,cap))+[(e,1) for e in bd]:
                dist[v]=min(dist[v],dist[w]+d)
                dist[w]=min(dist[w],dist[v]+d)
            if old==dist:
                break
        assert all(dist[v]==coords[v][k] for v in sites)
    new = [[coords[v] for v in P] for P in F]
    for P,m in zip(new,M):
        assert mass(P,n)==m
        assert all(det(P[i-1],P[i],v)>=0 for i in range(len(P)) for v in P)
    assert sum(sum(det(P[0],P[i-1],P[i]) for i in range(2,len(P))) for P in new)==n*n
    interior = [p for p in coords.values() if min(p)>0]
    test_series(n,interior,[(coords[u],coords[v]) for u,v in E],new)
    return sum(u!=v for u,v in coords.items())


def run(n):
    counts = Counter()
    for h in range(1,4):
        for S in combinations(inside(n),h):
            F,E,dual,boundary,index=disk(n,S)
            M = [mass(f,n) for f in F]
            cap = [mass(e,n) for e in E]
            assert sum(M)==n+sum(cap)
            assert sum(m*m for m in M)==n*n+sum(d*d for d in cap)
            counts["discos"]+=1
            for phase in range(6):
                if phase>=2:
                    rng.shuffle(M)
                if phase>=4:
                    rng.shuffle(cap)
                off = 0 if phase==0 else rng.randrange(3*n)
                bd = boundary[off:]+boundary[:off]
                order = index[off:]+index[:off]
                if any(d>=min(M[i],M[j]) for (i,j),d in zip(dual,cap)):
                    assert phase>=2
                    continue
                cuts = []
                for mask in range(1<<len(F)):
                    rhs=sum(m for i,m in enumerate(M) if mask>>i&1)
                    rhs-=sum(d for (i,j),d in zip(dual,cap) if mask>>i&mask>>j&1)
                    cuts.append((mask,rhs))
                witness = []
                for color in range(3):
                    B = Counter(order[color*n:(color+1)*n])
                    passed = all(sum(val for i,val in B.items() if mask>>i&1)<=rhs
                                 for mask,rhs in cuts)
                    W=distributions([m-B[i] for i,m in enumerate(M)],dual,cap)
                    assert bool(W)==passed
                    witness.append(W)
                counts["ensayos"]+=1
                if not all(witness):
                    assert phase
                    counts["fallan"]+=1
                    if max(map(len,witness))>1:
                        counts["no únicos por separado"]+=1
                    continue
                assert all(len(W)==1 for W in witness)
                moves=verify_embedding(n,F,E,bd,M,cap,[W[0] for W in witness],phase==0)
                counts["cumplen"]+=1
                counts["movimientos"]+=int(moves>0)
    print(n,sorted(counts.items()),flush=True)


if __name__=="__main__":
    for n in range(3,8):
        run(n)
