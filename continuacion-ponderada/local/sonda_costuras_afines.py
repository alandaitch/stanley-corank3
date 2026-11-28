"""Busca una pila racional con coincidencias simbólicas entre tres pesos distintos."""
from collections import Counter
from itertools import accumulate,combinations,permutations
from random import Random
from costuras_por_partes import solve,graph
from recta_y_centro import check_h
from rev_costura_de_pisos import floors
from prolongar_maxima import allocate

def lines(pts):
    result=set()
    for p,q in combinations(pts,2):
        v=tuple(p[(i+1)%3]*q[(i+2)%3]-p[(i+2)%3]*q[(i+1)%3] for i in range(3))
        assert any(v)
        result.add(tuple(j for j,p in enumerate(pts) if sum(x*y for x,y in zip(p,v))==0))
    return sorted(result)

def try_all(rows,tar):
    for perm in permutations(range(len(tar))):
        s=solve(rows,[tar[i] for i in perm],False)
        if s is not None:return perm,s

def main():
    rng=Random(844213)
    for run in range(3000):
        n=rng.randrange(4,8);s=rng.randrange(3,7)
        inf=[(1,0,0),(0,1,0),(1,1,0),(1,-1,0),(1,2,0),(2,1,0)][:s]
        pts=[(x,y,1) for x,y in rng.sample([(x,y) for x in range(5) for y in range(5)],n)]+inf
        A=tuple(range(n,len(pts)));L=lines(pts);N=len(pts)
        if len(A)<max(map(len,L)):continue
        ch=allocate([len(A)]+[1]*n,[g for g in L if g!=A]);rows=floors(N,n,ch,rng)
        if not rows:continue
        mark=rng.sample(A,3);tar=[Counter(h for g in L if p in g and g!=A for h in range(1,len(g))) for p in mark]
        if max(map(max,tar))<2:continue
        altneg=[(2,-1,3,1),(1,1,2,-1),(1,-1,2,1)]
        for sign in [1,-1]:
            alt=[c.copy() for c in tar]
            for c,(r,v,s,w) in zip(alt,altneg):
                c[r]+=v*sign;c[s]+=w*sign
            if any(min(c.values())<0 for c in alt):continue
            alt=[+c for c in alt]
            joint=try_all(rows,alt)
            if not joint:continue
            if try_all(rows,tar):continue
            perm,path=joint;stats=0
            for a,b in ((2,1),(1,4),(4,3),(17,2)):
                weights=[b]*N
                for v,w in zip(mark,(a,a+b,2*b)):weights[v]=w
                boxes=[]
                for s,(G,sel) in enumerate(zip(rows,path)):
                    values=[b*j for j in G]
                    for j,idx in enumerate(sel):values[idx]+=weights[mark[perm[j]]]-b
                    boxes.extend((x,sum(values)-x,b*(s+1)) for x in list(accumulate(values))[:-1])
                stats+=check_h(boxes,N,[g for g in L if len(g)>=3],weights)
            print('instancia',run,'puntos',pts,'marcas',mark,'cuotas',tar,'efectivas',alt)
            print('pisos',rows,'orden de marcas',perm,'caminos',path,'volumen',stats);return
    print('Sin separacion en el presupuesto.')
if __name__=='__main__':main()
