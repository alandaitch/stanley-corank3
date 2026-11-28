"""Búsqueda exacta de las bandas, con estados memorizados por subconjuntos."""
from itertools import permutations,product,accumulate
from functools import lru_cache
from collections import Counter
from random import Random
from bandas import cortes, completo,validar


def bandas_dp(grupos,L,p,w,lim=10000000):
    estados=0
    @lru_cache(None)
    def cerca(before,after,slack):
        return not before or all(any(c<=b<=c+slack for b in before) for c in after)
    for G in permutations(grupos):
        path={}
        data={}
        for gidx,g in enumerate(G[:-1]):
            tarde=set().union(*G[gidx+1:])
            for v in g:
                parts=tuple(sorted(sum(w[x] for x in r&tarde) for r in L if p not in r and v in r and r&tarde))
                if len(parts)>7:raise TimeoutError
                data[v]=cortes(parts)
        @lru_cache(None)
        def dfs(gidx,rest,prev):
            nonlocal estados
            estados+=1
            if estados>lim:raise TimeoutError
            if not rest:
                if gidx==len(G)-2:return ()
                return dfs(gidx+1,tuple(sorted(G[gidx+1])),prev)
            for v in rest:
                other=tuple(a for a in rest if a!=v)
                for cuts in data[v]:
                    if cerca(prev,cuts,w[v]):
                        tail=dfs(gidx,other,cuts)
                        if tail is not None:return ((v,cuts),)+tail
            return None
        sol=dfs(0,tuple(sorted(G[0])),())
        if sol is not None:return (G,sol),estados
    return False,estados


def main():
    import json,sys
    rng=Random(7825);cnt=Counter()
    for rep in range(int(sys.argv[1]) if len(sys.argv)>1 else 300):
        r=rng.choice((3,3,4))
        p=3*r;G=tuple(frozenset(range(i*r,(i+1)*r)) for i in range(3))
        triples=[{b,r+c,2*r+(b+c)%r} for b,c in product(range(r),repeat=2)]
        L=completo(p+1,[{p,*g} for g in G]+triples)
        exp=list(range(p));rng.shuffle(exp)
        # Pesos genéricos, y pesos con varios órdenes de magnitud.
        w=([1<<a for a in exp] if rep%2 else [rng.randint(1,18) for _ in range(p)])+[1]
        try:s,ev=bandas_dp(G,L,p,w)
        except TimeoutError:cnt['limite']+=1;continue
        if not s:
            print('contra',json.dumps(dict(q=r,wt=w,estados=ev)),flush=True);break
        if max(w)<20:validar(s,L,p,w)
        cnt['exito']+=1
        if rep%30==29:print(rep,cnt,flush=True)
    print(cnt,flush=True)

if __name__=='__main__':main()
