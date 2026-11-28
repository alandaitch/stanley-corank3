"""Ordena fichas de secantes, permitiendo compartir el ancla entre parejas disjuntas."""
from functools import lru_cache
from itertools import combinations

def orden_valido(k,colores,rangos=None):
    if rangos is None:rangos=list(range(k))
    # A cada ficha le corresponde una columna; las primeras r posiciones son una guía de pesos.
    e=list(combinations(range(k),2));blocks=[g for g in colores]+[[p] for p in e if not any(p in g for g in colores)]
    weights=[[(i,j) for i,j in g] for g in blocks]
    @lru_cache(None)
    def valido(Q):
        deg=[0]*k
        for d in range(k):
            for n,g in enumerate(weights):
                if Q>>n&1:
                    for i,j in g:
                        if rangos[j]==d:deg[i]+=1
            if any(not 0<=deg[i]-deg[i+1]<=(rangos[i+1]<=d) for i in range(k-1)):return False
        return True
    @lru_cache(None)
    def busca(Q):
        if Q+1==1<<len(blocks):return ()
        for i in range(len(blocks)):
            nxt=Q|(1<<i)
            if nxt==Q or not valido(nxt):continue
            way=busca(nxt)
            if way is not None:return (i,*way)
        return None
    path=busca(0)
    return None if path is None else [weights[i] for i in path]

if __name__=='__main__':
    import sys
    for k in map(int,sys.argv[1:] or [4,5,6]):
        fails=[];wins=0
        for a,b,c,d in combinations(range(k),4):
            for M in [[(a,b),(c,d)],[(a,c),(b,d)],[(a,d),(b,c)]]:
                if orden_valido(k,[M]) is None:fails.append(M)
                else:wins+=1
        print('exteriores',k,'un ancla doble',wins,'fallos',len(fails),fails[:5],flush=True)
