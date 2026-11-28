"""Revisa el núcleo con una clase triple y una nueva clase arbitraria."""
from itertools import combinations
from random import Random
from collections import Counter
from pegado_cuatro import construct
from pesos import lines,independent_h,join,test_ideal,box,thicken

def trial(rng,s,collinear,scale=1):
    base=[]
    if collinear:
        base=[set(range(s))]
    else:
        for _ in range(s):
            group=set(rng.sample(range(s),rng.randint(2,min(4,s-1))))
            if len(group)>2 and all(len(group&l)<=1 for l in base):base.append(group)
    L=lines(s,base)
    together=rng.choice([None,*range(s)])
    occupied=set(() if together is None else (together,))
    gs=[]; opts=list(L);rng.shuffle(opts)
    for l in opts:
        if l.isdisjoint(occupied) and rng.randrange(3):
            gs.append(l);occupied.update(l)
    gs += [{v} for v in range(s) if v not in occupied]
    q,p=s,s+1
    allgroups=gs+[({q,together} if together is not None else {q})]
    projected=[set(g)-{q} for g in allgroups if set(g)-{q}]
    Ap=rng.randrange(1,7)
    blockP=[set(g)|{p} for g in projected if len(g)>=2]
    sc=[b for b in base if b not in projected]+blockP
    full=[b for b in base if b not in allgroups]+[set(g)|{p} for g in allgroups if len(g)>=2]
    complete=lines(s+2,full)
    if collinear and len(projected)==1:
        # Al borrar q, los unitarios y p son colineales. Queda un prisma.
        sizes=[scale]*s+[Ap]
        total=sum(sizes)
        l=0;E=set()
        for a in sizes[:-1]:
            l+=a;E|=box((total-l-1,l-1))
        final={(x,y,z) for x,y in E for z in range(3*scale)}
    else:
        if not collinear:
            prior=construct([1]*s,L,projected)
            plane=sorted(map(len,projected),reverse=True)
            midd=join(thicken(prior,scale),[g*scale for g in plane],Ap)
        else:
            # Tras quitar p los unitarios son colineales: prisma con escalera completa.
            triangle={(x,y) for x in range(s-1) for y in range(s-1-x)}
            midd={(x,y,z) for x,y in thicken(triangle,scale) for z in range(Ap)}
        sc=[{s if v==p else v for v in g} for g in sc]
        test_ideal(midd,independent_h([scale]*s+[Ap],lines(s+1,sc)))
        size=Ap+scale*int(together is not None)
        grp=[size]+[scale]*(s-int(together is not None))
        final=join(midd,grp,3*scale)
    test_ideal(final,independent_h([scale]*s+[3*scale,Ap],complete))
    return len(final)

if __name__=='__main__':
    rng=Random(37925)
    ct=Counter()
    for _ in range(60):
        collinear=rng.randrange(3)==0
        s=rng.randrange(2,5) if collinear else rng.randrange(4,10)
        ct['casos']+=1;ct['base_colineal']+=int(collinear)
        scale=rng.choice([1,1,2,3])
        ct['dilatados']+=int(scale>1)
        ct['monomios']+=trial(rng,s,collinear,scale)
    print(dict(ct))
