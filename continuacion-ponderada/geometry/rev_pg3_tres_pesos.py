"""Auditoría independiente del certificado para tres pesos distintos en PG(2,3)."""
from collections import deque
from functools import cache
from itertools import product, accumulate
from pathlib import Path
import sys
import z3


def normal(v):
    a=next(x for x in v if x%3)%3
    return tuple(a*x%3 for x in v)


points=sorted({normal(v) for v in product(range(3),repeat=3) if any(v)})
lines={sum(1<<i for i,q in enumerate(points) if sum(a*b for a,b in zip(p,q))%3==0)
       for p in points}
full=(1<<len(points))-1
gaps=z3.Reals('g0 g1 g2')


def gen_tables():
    tables=[]
    for f in (lambda x,y,z:(y,z,x),lambda x,y,z:(-x,y,z),
              lambda x,y,z:(x,y+x,z),lambda x,y,z:(x,z,y)):
        perm=[points.index(normal(f(*p))) for p in points]
        assert {sum(1<<perm[i] for i in range(13) if m>>i&1) for m in lines}==lines
        tabs=[]
        for start,end in ((0,4),(4,8),(8,13)):
            tabs.append([sum(v//3**(j-start)%3*3**perm[j] for j in range(start,end))
                         for v in range(3**(end-start))])
        tables.append(tabs)
    return tables


def orbit(rep,vis,tables):
    assert not vis[rep]
    vis[rep]=1
    q=deque([rep])
    while q:
        a=q.popleft()
        hi,low=divmod(a,6561)
        mid,low=divmod(low,81)
        for x,y,z in tables:
            nb=x[low]+y[mid]+z[hi]
            if not vis[nb]:
                vis[nb]=1
                q.append(nb)


@cache
def inequality(a):
    if min(a)>=0:return z3.BoolVal(True)
    return sum(c*g for c,g in zip(a,gaps))>=0


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def read_stack(tokens):
    n=next(tokens)
    stages=[]
    remain=full
    for _ in range(n):
        p=next(tokens)
        assert remain>>p&1 and not any(remain&~L==0 for L in lines)
        remain^=1<<p
        cuts=tuple(next(tokens) for _ in range(next(tokens)))
        groups=[L&remain for L in lines if L>>p&1 and L&remain]
        prev=0
        for cut in cuts+(remain,):
            assert prev&~cut==0 and cut in range(1,full+1)
            groups.remove(cut^prev)
            prev=cut
        assert not groups
        stages.append((p,cuts))
    assert next(tokens,None) is None and any(remain&~L==0 for L in lines)
    return stages


def formula(stages,wt):
    windows=[]
    for (_,prev),(p,cuts) in zip(stages,stages[1:]):
        for c in cuts:
            valid=[]
            for s in prev:
                delta=sub(wt(s),wt(c))
                resto=sub(wt(1<<p),delta)
                if min(delta+resto)>=0:break
                valid.append(z3.And(inequality(delta),inequality(resto)))
            else:windows.append(z3.Or(valid))
    return z3.And(windows)


def main():
    repo=Path(__file__).resolve().parents[1]
    path=Path(sys.argv[1]) if len(sys.argv)>1 else repo/'hall/pg_tres_valores.cert'
    vis=bytearray(3**13)
    tables=gen_tables()
    nchecks=nstacks=nwindows=0
    with path.open() as cert:
        for line in cert:
            rep,n=map(int,line.split())
            colors=[rep//3**i%3 for i in range(13)]
            assert len(set(colors))==3
            orbit(rep,vis,tables)
            masks=[sum(1<<i for i,j in enumerate(colors) if j==k) for k in range(3)]
            @cache
            def wt(mask):
                return tuple(accumulate((mask&m).bit_count() for m in masks))
            s=z3.SolverFor('QF_LRA')
            s.add(*[g>=0 for g in gaps],sum(gaps)==1)
            for _ in range(n):
                stages=read_stack(iter(map(int,next(cert).split())))
                s.add(z3.Not(formula(stages,wt)))
                nwindows+=sum(len(cuts) for _,cuts in stages[1:])
            res=s.check()
            assert res==z3.unsat,(rep,res,s.model())
            nchecks+=1
            nstacks+=n
            if nchecks%150==0:print('órbitas verificadas',nchecks,flush=True)
    assert sum(vis)==3**13-3*2**13+3
    print('Puntos',len(points),'rectas',len(lines),'coloraciones sobreyectivas',sum(vis))
    print('Dominio normalizado A≥B≥C≥0. Consultas UNSAT',nchecks,'pilas',nstacks,'ventanas',nwindows)


if __name__=='__main__':main()
