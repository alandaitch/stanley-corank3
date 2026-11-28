"""Busca incidencias concretas para inventarios sin certificado algebraico."""
from ast import literal_eval
from itertools import combinations,permutations,product
from functools import cache
from pathlib import Path
from collections import Counter
from sys import argv

@cache
def geometries(longtypes):
    k=8;allm=[sum(1<<c for c in G) for G in combinations(range(k),longtypes[0])]
    base=(1<<longtypes[0])-1
    group=[a+b for a,b in product(permutations(range(longtypes[0])),permutations(range(longtypes[0],k)))]
    imgs=[[sum(1<<p[a] for a in range(k) if mask>>a&1) for mask in range(256)] for p in group]
    coll={(base,)}
    for size in longtypes[1:]:
        lines=[sum(1<<i for i in c) for c in combinations(range(k),size)]
        nxt=set();cache_orbits=set()
        for s in coll:
            for l in lines:
                if any((m&l).bit_count()>1 for m in s):continue
                key=tuple(sorted((*s,l)))
                if key in cache_orbits:continue
                copies={tuple(sorted(perm[m] for m in key)) for perm in imgs}
                cache_orbits|=copies;nxt.add(key)
        coll=nxt
    return tuple(tuple(s)+tuple((1<<i)|(1<<j) for i,j in combinations(range(k),2)
                                if not any((m>>i)&(m>>j)&1 for m in s)) for s in coll)
@cache
def lines_for_type(Q,typ):
    large=[j for j in typ if j>1];got=set()
    def dfs(k,res,occupied):
        if k==len(large):got.add(res);return
        for j,L in enumerate(Q):
            if L.bit_count()==large[k] and not L&occupied:dfs(k+1,res|1<<j,occupied|L)
    dfs(0,0,0);return tuple(got)

def exists(inventory,S):
    active=[p for p,m in S for _ in range(m)]
    for Q in geometries(inventory):
        opts=sorted((lines_for_type(Q,p) for p in active),key=len)
        if not opts or not opts[0]:continue
        @cache
        def dfs(i,used):
            if i==len(opts):return ()
            for x in opts[i]:
                if x&used:continue
                probe=dfs(i+1,used|x)
                if probe is not None:return (x,*probe)
        common=dfs(0,0);dfs.cache_clear()
        if common is not None:return Q,common
    return None
if __name__=='__main__':
    src=Path(__file__).with_name(argv[1]);stat=Counter();checks=Counter()
    for line in src.read_text().splitlines():
        if not line.startswith('NO '):continue
        x,y=line[3:].split(') (',1);inv=literal_eval(x+')');S=literal_eval('('+y);cert=exists(inv,S)
        stat[inv,cert is not None]+=1;checks[inv]=len(geometries(inv))
        if cert is not None:print('REAL',inv,S,cert,flush=True)
    print('Geometrías exteriores por inventario',dict(checks));print('Realizabilidad de inventarios',dict(stat))
