"""Busca un bloqueo de una fila ya fijada sobre una incidencia genuina."""
from itertools import accumulate, combinations, permutations
from random import Random

def search():
    rng=Random(336748)
    for n in range(4,9):
        for _ in range(15000):
            ws=[rng.randint(1,15) for i in range(n)]
            v=max(ws)+rng.randrange(2)
            # p y q son los dos centros sucesivos, p pesa v.
            p,q=n,n+1
            weights=ws+[v,v+1]
            used=set()
            lines=[]
            def groups_at(center, available):
                pts=set(available)
                blocks=[]
                edges=list(combinations(sorted(pts),2))
                rng.shuffle(edges)
                for i,j in edges:
                    if i not in pts or j not in pts or rng.randrange(6)==0:continue
                    T=tuple(sorted((center,i,j)))
                    pairs=set(combinations(T,2))
                    if used & pairs:continue
                    lines.append(T)
                    used.update(pairs)
                    blocks.append((i,j))
                    pts-={i,j}
                return blocks+[(i,) for i in sorted(pts)]
            older=groups_at(p,range(n))
            newer=groups_at(q,range(n+1))
            if sum(len(g)==2 for g in newer)<3:continue
            val=lambda t:sum(weights[j] for j in t)
            g=sorted(map(val,older),reverse=True)
            # Los dos grupos mayores están en los extremos.
            o=g[::2]+g[1::2][::-1]
            cuts=list(accumulate(o))[:-1]
            ng=sorted(map(val,newer))
            attainable={i for order in permutations(ng) for i in list(accumulate(order))[:-1]}
            bad=next((c for c in cuts if not any(c<=t<=c+v for t in attainable)),None)
            if bad is not None:
                assert sum(ng)==sum(o)+v
                allpairs=[pair for L in lines for pair in combinations(L,2)]
                assert len(allpairs)==len(set(allpairs))
                print('pesos',weights,'centros',p,q,'triples',lines,'fila',o,
                      'grupos siguientes',ng,'ventana',(bad,bad+v),'cortes posibles',sorted(attainable))
                return
    raise AssertionError('No se encontró el ejemplo')
if __name__=='__main__':search()
