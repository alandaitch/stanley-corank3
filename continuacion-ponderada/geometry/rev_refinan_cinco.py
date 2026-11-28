"""Ejercita refinamientos no triviales junto a tres centros sobre una recta."""
from collections import Counter
from itertools import combinations,accumulate,product
from ciclos import apilar
from nbc import href

def completo(V,grandes):
    pares=set(combinations(sorted(V),2));lin=[]
    for G in grandes:
        if len(G)<2:continue
        g=set(combinations(sorted(G),2))
        assert g<=pares
        pares-=g;lin.append(set(G))
    return lin+[set(e) for e in pares]

def pared(gs):
    n=sum(gs);return {(x,y) for c in list(accumulate(gs))[:-1] for x in range(n-c) for y in range(c)}

def primera(W,gs,ls):
    E=pared(gs)
    F=[sum(max(0,len(G)-j-1) for G in ls) for j in range(4)]
    assert sum(F)==len(E)
    for phase in ('012010123','012301201','010123012'):
        bands=[{u for u in E if int(phase[(W-2-sum(u))%9])==j} for j in range(4)]
        if all(len(bands[j])>=F[j] for j in (1,2,3)):break
    else:raise ValueError
    chosen=set();holes=set()
    for j in (3,2,1):
        req={(x+dx,y+dy) for x,y in chosen for dx,dy in ((1,0),(0,1)) if (x+dx,y+dy) in E}
        assert req<=bands[j] and len(req)<=F[j]
        chosen=req|set(sorted(bands[j]-req)[:F[j]-len(req)])
        holes.update(chosen)
    U=E-holes
    return {(x,y,z) for a,b in U for z in range(W-2-a-b) for x in range(a+1) for y in range(b+1)}

def prueba(c,b,aspec):
    # Tres clases paralelas afines sobre F5, divididas progresivamente.
    # Se conserva una cuarta dirección con rectas completas de cinco.
    n=25+c;Q=set(range(n));ps=tuple(range(n,n+3));L=set(range(25,n))|set(ps)
    grandes=[L];rays=[]
    for shift in range(4):
        fam=[]
        for intercept in range(5):
            vert=[5*x+(shift*x+intercept)%5 for x in range(5)]
            sizes=[[5],[3,2],[2,1,2],[5]][shift]
            off=0
            for sz in sizes:
                eg=set(vert[off:off+sz]);off+=sz
                if shift<3:fam.append(eg);grandes.append(eg|{ps[shift]})
                else:grandes.append(eg)
        rays.append(fam)
    N=completo(Q|set(ps),grandes)
    old_lines=completo(Q|{ps[0]},[K&(Q|{ps[0]}) for K in N if len(K&(Q|{ps[0]}))>=2])
    ext=[K for K in old_lines if ps[0] not in K]
    assert max(map(len,ext))==5
    core=primera(n,([c] if c else [])+list(map(len,rays[0])),ext)
    core={tuple(b*u[i]+r[i] for i in range(3)) for u in core for r in product(range(b),repeat=3)}
    base=c*b;w=[b]*n+list(aspec)
    for j,v in enumerate(ps):
        gs=([base] if base else [])+[b*len(g) for g in rays[j]]
        core=apilar(pared(gs),core,w[v]);base+=w[v]
    hist=Counter(map(sum,core))
    assert [hist[i] for i in range(sum(w)-2)]==href(N,w)
    assert all(sum(q)==sum(w)-3 or any(tuple(u+(i==k) for i,u in enumerate(q)) in core for k in range(3)) for q in core)
    return len(core)
if __name__=='__main__':
    counts=[prueba(c,b,a) for c in (0,1,3) for b in (1,2) for a in ((1,5,2),(9,1,3))]
    print('espacios ponderados',len(counts),'monomios',sum(counts),'máximo individual',max(counts))
