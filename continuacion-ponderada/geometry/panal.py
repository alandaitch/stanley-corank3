"""Busca un testigo sin redondeo local mediante dos hexágonos contiguos."""
from itertools import combinations
from collections import Counter


def hexagono(a,b,r):
    return [(a+x,b+y,r-a-b-x-y) for x,y in [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]]


def nucleo(r,a=1,b=1):
    E=set()
    for x,y in ((a,b),(a+1,b+1)):
        pts=hexagono(x,y,r)
        E.update(tuple(sorted((u,v))) for u,v in zip(pts,pts[1:]+pts[:1]))
    return sorted(set(tuple(1+i+j for i,j in zip(u,v)) for u,v in E))


def opciones(core,r):
    d=2*r+3
    return [(x,y,d-x-y) for x in range(1,d) for y in range(1,d-x)
            if all(max(abs(i-j) for i,j in zip(u,(x,y,d-x-y)))>=2 for u in core)]


if __name__=='__main__':
    for r in (5,6,7):
        u=nucleo(r);op=opciones(u,r)
        print(r,'fijas',len(u),'disponibles',len(op),u if r==5 else '')

def buscar(r):
    u=nucleo(r)
    d=2*r+3
    pts=[(x,y,z) for x in range(d+1) for y in range(d-x+1) for z in range(d-x-y+1)]
    filas=[sum(1<<i for i,v in enumerate(pts) if sum(v)==j) for j in range(d+1)]
    def caja(top):
        return sum(1<<i for i,v in enumerate(pts) if all(x<=t for x,t in zip(v,top)))
    op=opciones(u,r)
    mc=[caja(v) for v in op]
    prox=[sum(1<<j for j in range(i+1,len(op)) if max(abs(x-y) for x,y in zip(op[i],op[j]))>=2) for i in range(len(op))]
    union=0
    for v in u:union|=caja(v)
    stats=Counter()
    def verifica(M):
        stats['verificados']+=1
        h=[(t&M).bit_count() for t in filas]
        q=[h[i]-3*(h[i-1] if i>=1 else 0)+3*(h[i-2] if i>=2 else 0)-(h[i-3] if i>=3 else 0) for i in range(d+1)]
        if any(q[j] for j in range(1,d+1,2)):return
        Hb=[1]
        for i in range(1,r+1):
            Hb.append(h[2*i]-3*Hb[-1])
        assert all(h[2*i+1]==3*Hb[i]+(Hb[i-1] if i else 0) for i in range(r+1))
        assert h[-1]==Hb[-1] and h[-2]==3*Hb[-1]
        stats['divisibles']+=1
        if stats['divisibles']<=3:print('h',Hb,'aristas',u,'nuevas',[op[i] for i in picks],flush=True)
    picks=[]
    def rec(live,M):
        verifica(M)
        while live:
            bit=live&-live;live^=bit
            i=bit.bit_length()-1
            picks.append(i)
            rec(live&prox[i],M|mc[i])
            picks.pop()
    rec(2**len(op)-1,union)
    print('estadísticas',dict(stats),flush=True)
if __name__=='__main__':buscar(5)
