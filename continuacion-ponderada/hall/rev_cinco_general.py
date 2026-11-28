"""Auditoría de cinco rectas generales por regiones cúbicas y sus proyecciones."""
from itertools import combinations,permutations,product,accumulate
from collections import Counter
from random import Random
from rev_tres_designadas import E,hsites
from cuatro_rectas import step

def core(w,AO,BO,ab,cent,side):
    A,B=AO,BO;d=w[ab];X=sum(w[v] for v in A);Y=sum(w[v] for v in B);W=X+Y+d
    ro={v:i for i,v in enumerate(cent)};ax=[side['S'],side['T'],side['U']]
    sa,sb=next(iter(side['S']&set(A))),next(iter(side['S']&set(B)))
    ta,tb=next(iter(side['T']&set(A))),next(iter(side['T']&set(B)))
    ua,ub=next(iter(side['U']&set(A))),next(iter(side['U']&set(B)))
    G={k:[v for v in L if v not in ro] for k,L in side.items()};allq=set(A+B+[ab])
    AO=[sa]+[v for v in A if v!=sa and v!=ta]+[ta];BO=[sb]+[v for v in B if v!=sb and v!=ub]+[ub]
    basis=[[[v] for v in BO if v not in {sb,ub}],[[v] for v in AO if v not in {sa,ta}],[[v] for v in AO if v not in {ua,ta}]]
    gs=[];dims=[(1,2),(0,2),(0,1)]
    for i,(front,last) in enumerate([('S','U'),('S','T'),('U','T')]):
        middle=basis[i];reserved=set(G[front]+G[last]+[v for group in middle for v in group]);middle+=([[ab]] if ab not in reserved else []);reserved.add(ab);middle+=[[v] for v in sorted(allq-reserved)]
        gs.append([G[front]]+middle+[G[last]])
    bodies={}
    XP=list(accumulate(w[v] for v in AO));YP=list(accumulate(w[v] for v in BO))
    grid={q for x in XP for y in YP for q in product(range(x),range(y),range(W-x-y))};bodies[()]=grid
    for i in range(3):bodies[(i,)]=E(w,gs[i])
    for k,(i,j) in enumerate([(0,1),(1,2),(0,2)]):
        wt=sum(w[v] for v in ax[k] if v not in ro);bodies[i,j]=[(x,) for x in range(W-wt)]
    bodies[0,1,2]=[()];I=set()
    for low,face in bodies.items():
        high=[i for i in range(3) if i not in low]
        for u in face:
            for v in product(*(range(w[cent[i]]) for i in low)):
                q=[0]*3
                for i,z in zip(low,v):q[i]=z
                for i,z in zip(high,u):q[i]=w[cent[i]]+z
                I.add(tuple(q))
    for i in range(3):
        x,y=dims[i];wall=E(w,gs[i]);assert all((q[x],q[y]) in wall for q in grid)
    future=[]
    for i in range(3):
        r=(i+2)%3;groups=gs[i] if dims[i][0]==r else gs[i][::-1]
        assert set(groups[-1])==ax[i]-set(cent)
        future.append([[cent[r]]]+[[v] for gr in groups[:-1] for v in gr]+[sorted(ax[i])])
    return I,future

def main():
    rng=Random(51258);st=Counter()
    pairs=list(combinations(range(5),2));idx={p:i for i,p in enumerate(pairs)}
    def inter(x,y):return idx[tuple(sorted((x,y)))]
    for rep in range(62):
        w=[rng.randrange(0,5) if rep%3==0 else rng.randint(1,5) for _ in pairs];fl=[{v for v,p in enumerate(pairs) if i in p} for i in range(5)]
        for A,B,S,T,U in permutations(range(5)):
            if w[inter(A,T)]<=min(w[inter(A,B)],w[inter(B,S)]) and w[inter(B,U)]<=min(w[inter(A,B)],w[inter(A,S)]):break
        else:raise AssertionError('orden')
        ab=inter(A,B)
        for K in (A,B):
            for _ in range(rng.randrange(3)):fl[K].add(len(w));w.append(rng.randint(1,4))
        centers=[inter(S,U),inter(S,T),inter(T,U)];sides=dict(zip(('S','T','U'),[fl[S],fl[T],fl[U]]));axis=[fl[S],fl[T],fl[U]]
        I,groups=core(w,sorted(fl[A]-{ab}),sorted(fl[B]-{ab}),ab,centers,sides)
        hsites(I,w,fl);st.update(semillas=1,monomios=len(I))
        for ax in [rng.randrange(3) for _ in range(4)]:
            a=rng.randint(1,4);v=len(w);I=step(I,w,ax,groups[ax],a)
            for j,g in enumerate(groups):
                if j==ax:next(q for q in g if set(q)==axis[j]).append(v)
                elif ax==(j+2)%3:g.insert(0,[v])
                else:g.append([v])
            axis[ax].add(v);w.append(a);hsites(I,w,fl);st.update(extensiones=1,monomios=len(I))
    print(dict(st))
if __name__=='__main__':main()
