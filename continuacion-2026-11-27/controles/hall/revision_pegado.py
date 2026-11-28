"""Pegado con dos grupos grandes. Implementación independiente sobre incidencias."""
from itertools import combinations,product
from collections import Counter
from random import Random
from control_incidencias import perfil
from separa_reglas import corrida
from revision_ponderada import cuenta_h


def cierre(n, big):
    used=set()
    lines=[]
    for block in big:
        if len(block)<3:
            continue
        pares=set(combinations(sorted(block),2))
        assert not used & pares
        used |= pares
        lines.append(frozenset(block))
    lines.extend(frozenset(x) for x in combinations(range(n),2) if x not in used)
    return lines


def escalera(w):
    S=sum(w)
    return set().union(*(set(product(range(S-c),range(c))) for c in (sum(w[:r]) for r in range(1,len(w)))))


def crear_nucleo(W,lines):
    sizes=sorted(map(len,lines),reverse=True)
    if sizes[0]==W:
        return None
    K,S=sizes[:2]
    data=perfil(W,lines)
    cadenas=corrida(data,True) if data and data[2]>0 else []
    # Cada parte lleva el índice de su cadena, o None para un uno suelto.
    parts=[(len(c)+1,idx) for idx,c in enumerate(cadenas)]
    parts.sort(key=lambda par: -par[0])
    parts.extend([(1,None)]*(W-1-sum(a for a,_ in parts)))
    gamma=set()
    for s in range(1,W-K+1):
        e=escalera([a for a,_ in parts])
        gamma.update((x,y,s-1) for x,y in e)
        if s==W-K:
            continue
        bajar=[j for j,(a,idx) in enumerate(parts)
                 if idx is not None and s in cadenas[idx]]
        if not bajar:
            parts.remove((1,None))
            continue
        new=[]
        for j,(a,idx) in enumerate(parts):
            if j not in bajar:
                new.append((a,idx))
                continue
            new.append((a-1,idx if a-1>=2 else None))
            if j!=bajar[-1]:new.append((1,None))
        parts=new
    assert all(x<=W-S-1 and z<=W-K-1 for x,_,z in gamma)
    return gamma


def comprobar(W,big,especial=3,comun=1):
    # p es el punto W. Los índices anteriores coinciden con los del núcleo.
    lines=cierre(W+1,big)
    divisiones=sorted([len(L)-1 for L in lines if W in L],reverse=True)
    assert sum(g>2 for g in divisiones)<=2 and sum(divisiones)==W
    B=cierre(W,[L-{W} for L in lines if len(L-{W})>=3])
    g=crear_nucleo(W,B)
    if g is None:return 0
    groups=[divisiones[0],*divisiones[2:],divisiones[1]]
    E=escalera([comun*v for v in groups])
    dil=set((comun*z+dz,comun*x+dx,comun*y+dy)
            for x,y,z in g for dz,dx,dy in product(range(comun),repeat=3))
    assert all((z,x) in E for z,x,y in dil)
    ideal={(z,x,y+especial) for z,x,y in dil}|{(z,x,y) for z,x in E for y in range(especial)}
    n=W*comun+especial
    h=[0]*(n-2)
    for cell in ideal:
        h[sum(cell)]+=1
        final=True
        for idx in range(3):
            up=list(cell);up[idx]+=1
            if tuple(up) in ideal:final=False
            down=list(cell);down[idx]-=1
            assert cell[idx]==0 or tuple(down) in ideal
        if final: assert sum(cell)==n-3
    assert h==cuenta_h([comun]*W+[especial],lines)
    return len(ideal)


def main():
    rng=Random(8121321)
    tot=Counter()
    for rep in range(175):
        W=rng.randint(5,22)
        pts=list(range(W));rng.shuffle(pts)
        a=rng.randint(2,W-2)
        b=rng.randint(2,W-a)
        big=[{W,*pts[:a]},{W,*pts[a:a+b]}]
        for _ in range(40):
            g=set(rng.sample(range(W+1),rng.randint(3,min(7,W))))
            if W in g and len(g)>3:continue
            if all(len(g&t)<=1 for t in big):big.append(g)
        cells=comprobar(W,big,especial=rng.randint(1,5),comun=1+(rep%9==0))
        if cells:
            tot['espacios']+=1
            tot['monomios']+=cells
            tot['doble_larga']+=int(min(a,b)>2)
    print(dict(sorted(tot.items())))

if __name__=='__main__':
    main()
