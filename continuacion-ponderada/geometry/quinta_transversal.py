"""Construye el caso residual realizable mediante las ocho direcciones de F_7²."""
from collections import Counter
from itertools import combinations,product
from una_clase_moderada import check


def main():
    sizes=(7,7,7,7,7,7,2,1)
    points={(i,j) for i,val in enumerate(sizes) for j in range(val)}
    blocks=[]
    for x,y in product(range(7),repeat=2):
        allpoints={(i,(x+i*y)%7) for i in range(7)}|{(7,y)}
        blocks.append(allpoints&points)
    paircount=Counter(pair for block in blocks for pair in combinations(sorted(block),2))
    assert all(paircount.get((a,b),0)==int(a[0]!=b[0]) for a,b in combinations(sorted(points),2))
    ext=sorted(map(len,blocks));assert Counter(ext)==Counter({6:30,7:17,8:2})
    stats=Counter();check(5,sizes,ext,stats)
    print('Puntos simples exteriores',len(points),'rectas exteriores',dict(Counter(ext)))
    print('Polinomios reconstruidos',stats['polinomios_por_subconjuntos'],'monomios',stats['monomios'])
if __name__=='__main__':main()
