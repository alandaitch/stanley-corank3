"""Adjunción con eliminación simple sin rectas de cuatro puntos."""
from itertools import combinations
from random import Random
from collections import Counter
from pesos import independent_h,lines,test_ideal,join
from obstaculo_peso import candidate,walls

def repair(n,triples,classes):
    d=n-3
    top={(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)}
    holes=set()
    prefix=0
    for group in classes:
        if len(group)==3:
            holes.add((d-prefix,prefix,0))
        prefix+=len(group)
    eligible=sorted(v for v in top if v[2]%2==0)
    assert len(eligible)==(n-1)**2//4
    assert len(holes)<=len(triples)<=len(eligible)
    for v in eligible:
        if len(holes)==len(triples):
            break
        holes.add(v)
    return {(a,b,z) for a in range(d+1) for b in range(d-a+1)
            for z in range(d-a-b+1) if (a,b,z) not in holes}

def test(n,triples,groups,weight):
    base=lines(n,triples)
    ideal=repair(n,triples,groups)
    test_ideal(ideal,independent_h([1]*n,base))
    removed=set(frozenset(g) for g in groups if len(g)==3)
    full=lines(n+1,[t for t in triples if frozenset(t) not in removed]+[
        tuple(g)+(n,) for g in groups if len(g)>=2])
    glued=join(ideal,list(map(len,groups)),weight)
    test_ideal(glued,independent_h([1]*n+[weight],full))

def main():
    rng=Random(937)
    stats=Counter()
    n=9
    rows=[(0,1,2),(3,4,5),(6,7,8)]
    test(n,rows,rows,4)
    example=candidate(10,[{9,*r} for r in rows])
    bad=[min((x,y) for x,y in wall
             if not ((x<6 and y<3) or (x<3 and y<6))) for wall in walls(example['filas'])]
    print('Tres triples disjuntos; cadena D =',example['cadenas'],
          '; testigo faltante por orientación =',bad)
    for n in range(3,13):
        for _ in range(12):
            triples=[]
            candidates=list(combinations(range(n),3))
            rng.shuffle(candidates)
            for t in candidates:
                if len(t)<n and all(len(set(t)&set(l))<=1 for l in triples) and rng.randrange(3):
                    triples.append(t)
            qlines=lines(n,triples)
            rng.shuffle(qlines)
            groups=[]
            used=set()
            for L in qlines:
                if used.isdisjoint(L) and rng.randrange(3):
                    groups.append(tuple(L))
                    used.update(L)
            groups.extend((v,) for v in range(n) if v not in used)
            a=rng.randrange(2,6)
            test(n,triples,groups,a)
            stats['adjunciones']+=1
            stats['partes_triples']+=sum(len(g)==3 for g in groups)
    print(dict(stats))
if __name__=='__main__':
    main()
