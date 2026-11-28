"""Incidencias proyectivas genuinas y reconstrucción de variables de la relajación."""
from collections import Counter
from itertools import combinations,product
from random import Random
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'raiz'))
from particion_por_testigos import model

def plane(p):
    points=[t for t in product(range(p),repeat=3) if next((x for x in t if x),0)==1]
    return len(points),[frozenset(i for i,(x,y,z) in enumerate(points) if not (a*x+b*y+c*z)%p) for a,b,c in points]

def audit(points,flats,D,stats,build):
    d=set(D);units=points-d
    pure=[l for l in flats if not (l&d)];e=len(pure);H=max(map(len,pure),default=0)
    pair={ij:l for l in flats for ij in combinations(sorted(l),2)}
    find=lambda x,y:pair[tuple(sorted((x,y)))]
    card=lambda l:len(l)+len(l&d)
    ab,ac=find(D[0],D[1]),find(D[0],D[2]);ordered=sorted(flats,key=card,reverse=True)
    if ab==ac:return
    u,v=ab-d,ac-d;Y=units-u-v
    secondary=max(card(l) for l in flats if l not in (ab,ac))
    J=max(card(ac),secondary)-2
    for anchors,opp,other in ((u,v,D[2]),(v,u,D[1])):
        if len(anchors)<2:continue
        width=len(opp);gap=len(Y)-width*(width-1)
        if gap<=0:continue
        grid={find(a,b) for a in anchors for b in opp}
        assert len(grid)==len(anchors)*len(opp) and grid<=set(pure)
        off={a:{l for l in pure if a in l and l not in grid} for a in anchors}
        blockers={a:len((find(a,other)-d)&Y) for a in anchors}
        assert all(n<=J-1 for n in blockers.values())
        for a,b in combinations(anchors,2):
            both={(next(iter(find(a,y)&opp)),next(iter(find(b,y)&opp))) for y in Y if (find(a,y)&opp and find(b,y)&opp)}
            count=sum(bool(find(a,y)&opp) and bool(find(b,y)&opp) for y in Y)
            assert len(both)==count and count<=width*(width-1)
        for cap,allow in (((gap-1)//2,1),(gap-1-(J-1),int(e-len(grid)>=len(anchors)-1))):
            if cap<0:continue
            few={a for a in anchors if blockers[a]<=cap}
            extras=set().union(*off.values())
            assert len(few)<=len(extras)+allow
            stats['cotas por bloqueador']+=1;stats['igualdades alcanzadas']+=len(few)==len(extras)+allow
            stats['bloqueadores chicos']+=len(few)
    # Comprueba toda fila LP, incluidos los testigos ya retirados, con variables geométricas exactas.
    if not build or H<2 or card(ab)!=card(ordered[0]) or card(ac)!=card(ordered[1]):return
    third=next(l for l in pure if len(l)==H);gs=[ab,ac,third]
    signature=lambda x:sum(1<<i for i,l in enumerate(gs) if x in l)
    groups=[(sum(1<<i for i,x in enumerate(D) if x in l),len(l-d)) for l in gs]
    common=sorted(signature(x) for x in units if signature(x).bit_count()>1)
    M=model(J,len(units),card(ab),e,H,False,groups,common)
    assert M is not None
    cells=[({x for x in units if signature(x)==s} if w==1 else {D[sum(u[1]==2 for u in M.cells[:idx])]})
           for idx,(v,w,s) in enumerate(M.cells)]
    assert all(len(S)==v for S,(v,w,s) in zip(cells,M.cells))
    vc=Counter(tuple(len(l&s) for s in cells) for l in flats if l not in gs)
    assert set(vc)<=set(M.vectors)
    values=[vc[t] for t in M.vectors]
    for idx in M.large:
        values.append(sum((g:=sum(x in l for l in pure))*(g-1)//2 for x in cells[idx]))
    vals=np.array(values)
    assert (M.A@vals<=M.b).all() and (vals<=M.caps).all()
    stats['matrices en incidencias efectivas']+=1;stats['desigualdades de matriz']+=len(M.b)

def main():
    rng=Random(788230);stats=Counter()
    for p in (3,5,7):
        n,full=plane(p)
        for _ in range(95):
            d=rng.sample(range(n),3);frac=rng.uniform(.35,.98)
            pts=set(d)|{v for v in range(n) if rng.random()<frac}
            flats=[l&pts for l in full if len(l&pts)>=2]
            audit(pts,flats,d,stats,stats['matrices en incidencias efectivas']<80)
    print(dict(stats))
if __name__=='__main__':main()
