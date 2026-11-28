"""Verifica exclusividad de ápices en el uniforme y relajación de rectas triples."""
from collections import Counter
from itertools import accumulate, combinations, product
from random import Random


def apices(w):
    P=[0,*accumulate(w)];W=P[-1]
    return {(i,j):(P[i],P[j]-P[i],W-P[j]) for i,j in combinations(range(1,len(w)),2)}


def privada(w,tag,top):
    i,j=tag
    # Los índices i,j son cantidades de puntos a la izquierda de cada corte.
    side=(w[i-1],min(w[i],w[j-1]),w[j])
    return {tuple(long-1-off for long,off in zip(top,xyz))
            for xyz in product(*(range(k) for k in side))}


def verificar(w,rng):
    tops=apices(w)
    allboxes={ij:set(product(*(range(k) for k in r))) for ij,r in tops.items()}
    union=set.union(*allboxes.values())
    multiplicity=Counter()
    for x in allboxes.values():multiplicity.update(x)
    private={}
    for ij,B in allboxes.items():
        private[ij]=privada(w,ij,tops[ij])
        assert private[ij]=={v for v in B if multiplicity[v]==1}
    candidatos=list(tops);rng.shuffle(candidatos)
    rm=set()
    for i,j in candidatos:
        if rng.randrange(2) and all((a,b) not in rm for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1))):
            rm.add((i,j))
    surviving=set().union(*(B for k,B in allboxes.items() if k not in rm))
    assert union-surviving==set().union(*(private[k] for k in rm))
    return len(tops),len(rm)

def run():
    rng=Random(983047);stats=Counter()
    for m in range(3,13):
        for _ in range(15):
            w=[rng.randint(1,6) for _ in range(m)]
            c,r=verificar(w,rng)
            stats['instancias']+=1;stats['apices']+=c;stats['eliminados']+=r
    print(dict(stats))

if __name__=='__main__':run()
