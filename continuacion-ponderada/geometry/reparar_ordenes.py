"""Cubre cada orden fallido mediante pilas numéricas y un separador racional."""
from ctypes import CDLL,c_int
from functools import cache
from itertools import accumulate
from pathlib import Path
from math import lcm
from fractions import Fraction
import sys
import z3

here=Path(__file__).resolve().parent
lib=CDLL(str(here/'ventanas_especiales.so'))
lib.init()

def solve(rank):
    K=max(rank)+1
    assert not lib.prepara((c_int*13)(*rank),K)
    masks=[sum(1<<p for p in range(13) if rank[p]<=h) for h in range(K)]
    gaps=z3.Reals(' '.join('g%d'%i for i in range(K)))
    solver=z3.SolverFor('QF_LRA')
    solver.add(*[g>=1 for g in gaps])
    @cache
    def mass(m):return sum((m&b).bit_count()*g for b,g in zip(masks,gaps))
    def universal(a,b,p):
        plus=b|1<<p
        return all((m&b).bit_count()<=(m&a).bit_count()<=(m&plus).bit_count() for m in masks)
    jobs=[]
    for _ in range(1024):
        result=solver.check()
        if result==z3.unsat:return jobs
        assert result==z3.sat
        m=solver.model()
        v=[Fraction(str(m[g])) for g in gaps];den=lcm(*(r.denominator for r in v))
        w=[sum(int(x*den) for x in v[i:]) for i in rank]
        vals=[0]*8192
        for s in range(1,8192):vals[s]=vals[s&(s-1)]+w[(s&-s).bit_length()-1]
        pos={x:i for i,x in enumerate(sorted(set(vals)))}
        out=(c_int*99)()
        n=lib.numerica((c_int*8192)(*(pos[x] for x in vals)),out)
        assert n
        record=list(out[:n]);jobs.append(record)
        tokens=iter(record);sz=next(tokens);prev=None;conds=[]
        for _ in range(sz):
            p=next(tokens);cuts=tuple(next(tokens) for _ in range(next(tokens)))
            if prev is not None:
                for b in cuts:
                    if any(universal(a,b,p) for a in prev):continue
                    conds.append(z3.Or([z3.And(mass(b)<=mass(a),mass(a)<=mass(b|1<<p)) for a in prev]))
            prev=cuts
        solver.add(z3.Not(z3.And(conds)))
    raise RuntimeError('límite de 1024 plantillas')

def main():
    k=int(sys.argv[1]);i0=int(sys.argv[2]) if len(sys.argv)>2 else 0
    stride=int(sys.argv[3]) if len(sys.argv)>3 else 1
    target=here/('ordenes_%d.cert'%k)
    bad=[l.split()[0] for l in target.read_text().splitlines() if l.endswith(' 0')]
    with (here/('parches_%d_%d.cert'%(k,i0))).open('w') as out:
        total=0
        for i in range(i0,len(bad),stride):
            key=bad[i];jobs=solve([ord(c)-97 for c in key])
            print(key,len(jobs),file=out)
            for a in jobs:print(*a,file=out)
            out.flush();total+=len(jobs)
            if i%10<stride:print('índice',i,'pilas',len(jobs),'acumuladas',total,flush=True)
        print('TOTAL',len(bad[i0::stride]),'conos',total,'pilas',flush=True)
if __name__=='__main__':main()
