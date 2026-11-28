"""Comprueba las pilas por dominancia y los tamaños exactos de sus órbitas."""
from itertools import product,permutations
from collections import Counter,defaultdict
from math import perm
from pathlib import Path
import sys,z3
from functools import lru_cache

P=sorted(v for v in product(range(3),repeat=3) if any(v) and next(x for x in v if x)==1)
L={sum(1<<i for i,v in enumerate(P) if sum(x*y for x,y in zip(q,v))%3==0) for q in P}
def normal(v):
    k=next(x for x in v if x)
    return tuple((x*k)%3 for x in v)
G=set()
for a,b,c in permutations(P,3):
    det=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-c[(i+1)%3]*b[(i+2)%3]) for i in range(3))
    if det%3:
        for e,f in product((1,2),repeat=2):
            G.add(tuple(P.index(normal(tuple((v[0]*a[j]+v[1]*e*b[j]+v[2]*f*c[j])%3 for j in range(3)))) for v in P))
assert len(G)==5616
back=defaultdict(list)
for prefix in permutations(range(13),4):
    if prefix in back:continue
    for t in G:
        inv=tuple(t.index(i) for i in range(13))
        back[tuple(t[i] for i in prefix)].append(inv)

def row_failure(rest,prefixes,stats,gaps):
    data=iter(map(int,rest.split()));stages=next(data);remain=(1<<13)-1;prev=None;possible=[]
    @lru_cache(None)
    def mass(m):return sum(x*(m&P).bit_count() for x,P in zip(gaps,prefixes))
    for _ in range(stages):
        v=next(data);vbit=1<<v;assert remain&vbit and not any(remain&~ln==0 for ln in L)
        remain^=vbit; cuts=[next(data) for _ in range(next(data))];prior=0;groups=set()
        for mask in [*cuts,remain]:
            assert mask!=prior and prior&~mask==0;groups.add(mask^prior);prior=mask
        assert groups=={ln&remain for ln in L if ln&vbit and ln&remain}
        if prev is not None:
            for cut in cuts:
                if any(all((a&P).bit_count()>=(cut&P).bit_count() and (a&P).bit_count()<=(cut&P).bit_count()+bool(P&vbit) for P in prefixes) for a in prev):continue
                assert gaps
                possible.append(z3.And(*[z3.Or(mass(a)<mass(cut),mass(a)>mass(cut|vbit)) for a in prev]))
            stats['ventanas']+=len(cuts)
        prev=cuts
    assert next(data,None) is None and any(remain&~ln==0 for ln in L)
    return z3.Or(*possible) if gaps else None

def run(k,path):
    H=(1<<13)-1;orbits=set();stats=Counter()
    repairs={}
    for file in sorted(path.parent.glob(f'parches_{k}_*.cert')):
        with file.open() as lines:
            for head in lines:
                key,n=head.split();assert key not in repairs
                repairs[key]=[next(lines) for _ in range(int(n))]
    with path.open() as src:
        for line in src:
            pattern,rest=line.split(' ',1);off=ord(min(pattern));r=[ord(c)-off for c in pattern]
            counts=Counter(r);same,rep=counts.most_common(1)[0]
            assert rep==13-k and sorted(counts.values())==[1]*k+[rep]
            seq=[r.index(i) for i in range(k+1) if i!=same]
            actions=back[tuple(seq[:4])];canonical=min(tuple(t[i] for i in seq) for t in actions)
            key=(same,canonical)
            if key not in orbits:
                fixed=sum(tuple(t[i] for i in seq)==canonical for t in actions)
                orbits.add(key);stats['asignaciones']+=5616//fixed
            prefixes=[sum(1<<i for i,a in enumerate(r) if a<=j) for j in range(k+1)]
            if rest.strip()=='0':
                assert pattern in repairs; gaps=z3.Reals(' '.join(f'x{i}' for i in range(k+1)))
                sol=z3.SolverFor('QF_LRA'); sol.add(*(x>=0 for x in gaps),sum(gaps)==1)
                for row in repairs.pop(pattern):
                    sol.add(row_failure(row,prefixes,stats,gaps));stats['pilas numéricas']+=1
                assert sol.check()==z3.unsat;stats['conos SMT']+=1
            else:row_failure(rest,prefixes,stats,())
            stats['filas']+=1
    assert not repairs
    assert stats['asignaciones']==perm(13,k)*(k+1)
    print(k,'excepcionales',dict(stats),'órbitas',len(orbits),flush=True)

if __name__=='__main__':
    base=Path(__file__).resolve().parent.parent/'geometry'
    for k in map(int,sys.argv[1:] or [5,6,7,8]):
        run(k,base/('cinco_ordenes.cert' if k==5 else f'ordenes_{k}.cert'))
