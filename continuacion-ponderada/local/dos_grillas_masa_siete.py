"""Incidencias racionales y descarte exhaustivo de todas las pilas con eje común."""
from collections import Counter
from itertools import combinations,accumulate
from math import gcd
from functools import reduce

def line(a,b):
    x,y,z=a;u,v,w=b;c=(y*w-z*v,z*u-x*w,x*v-y*u)
    g=reduce(gcd,c);v=tuple(i//g for i in c)
    return v if next(i for i in v if i)>0 else tuple(-i for i in v)
def test():
    X=[(0,1,7,31),(67,103,181,353)]
    Y=[(0,2,11,41,73),(131,283,457,563,811)]
    points=[(x,y,1) for g,h in zip(X,Y) for x in g for y in h]+[(1,0,0),(0,1,0)]
    w=[1]*40+[2,2];inc={}
    for i,j in combinations(range(42),2):inc.setdefault(line(points[i],points[j]),set()).update((i,j))
    assert all(sum(i in L and j in L for L in inc.values())==1 for i,j in combinations(range(42),2))
    print('Rectas por cardinal',dict(sorted(Counter(map(len,inc.values())).items())))
    print('Peso máximo',max(sum(w[i] for i in L) for L in inc.values()))
    assert max(sum(w[i] for i in L) for L in inc.values())==7
    for p,q in [(40,41),(41,40)]:
        prev=[len(L-{p,q}) for L in inc.values() if p in L and len(L-{p,q})]
        new=[sum(w[i] for i in L-{q}) for L in inc.values() if q in L]
        assert new.count(2)==1 and len(set(prev))==1
        regular=[v for v in new if v!=2];obst=[]
        for r in range(len(regular)+1):
            c=list(accumulate(regular[:r]+[2]+regular[r:]))[:-1]
            fail=[s for s in list(accumulate(prev))[:-1] if not any(s<=v<=s+2 for v in c)]
            assert fail;obst.append(fail[0])
        print('Pesos anterior, siguiente y testigos por posición del dos',prev[0],regular[0],obst)
if __name__=='__main__':test()
