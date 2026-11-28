"""Contraste entero de ventanas Fano con extremos trasladados, incluidos todos sus parches."""
from collections import defaultdict
from functools import cache
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).with_name('solver')))
import z3

base=Path(__file__).resolve().parent.parent/'hall'
delta=[z3.Int('incremento_'+str(i)) for i in range(7)]
nonnegative=[a>=0 for a in delta]
@cache
def linear(S,off):
    return (2*S.bit_count()+off,*[(S>>j).bit_count() for j in range(7)])
def subtract(a,b):
    return tuple(i-j for i,j in zip(a,b))
@cache
def positive(vector):
    c,*u=vector
    if c>0 and min(u)>=0:return z3.BoolVal(True)
    if c<=0 and max(u)<=0:return z3.BoolVal(False)
    return c+sum(a*b for a,b in zip(u,delta) if a)>0
def join(a,b):
    if z3.is_false(a) or z3.is_false(b):return None
    return z3.simplify(z3.And(a,b))
@cache
def gaps(old,p,alpha,new,beta):
    small=linear(old,alpha);big=linear(old|(1<<p),alpha)
    assert not(old>>(p)&1)
    A=[linear(d,beta) for d in new]
    possible=[positive(subtract(A[0],big)),positive(subtract(small,A[-1]))]
    for left,right in zip(A,A[1:]):
        # Si right-left<=w_p+1, una ventana de enteros no cabe en ese hueco.
        diff=subtract(subtract(right,left),linear(1<<p,1))
        if z3.is_false(positive(diff)):continue
        z=join(positive(subtract(small,left)),positive(subtract(right,big)))
        if z is not None:possible.append(z)
    return tuple(t for t in possible if not z3.is_false(t))
def fail_geometries(L,mask,raw):
    used=0;old=();last=None;errors=[]
    for row in raw:
        q,*cuts=map(int,row.split())
        assert not(used>>q&1) and cuts[0]==0 and cuts[-1]==used
        assert all(a&b==a for a,b in zip(cuts,cuts[1:]))
        want=sorted(Li&used for Li in L if Li&(1<<q) and Li&used)
        assert sorted(a^b for a,b in zip(cuts,cuts[1:]))==want
        if last is not None:
            for c in old:errors.extend(gaps(c,last,mask>>last&1,tuple(cuts),mask>>q&1))
        used|=1<<q;old=cuts;last=q
    assert used==127
    return z3.simplify(z3.Or(errors))
def main():
    fano={tuple(sorted((i,j,(i+1^j+1)-1))) for i in range(7) for j in range(i+1,7)}
    assert len(fano)==7
    spaces={tuple(sorted(sum(1<<perm[i] for i in line) for line in fano)) for perm in permutations(range(7))}
    allrows=defaultdict(list)
    for ln in (base/'fano_dos_anclas.cert').read_text().splitlines():
        header,*rows=ln.split(' / ');s,pat=header.split(' : ');key=(tuple(sorted(map(int,s.split()))),int(pat))
        assert key not in allrows;allrows[key].append(rows)
    initial=len(allrows);extra=0
    for ln in (base/'fano_dos_anclas_parches.cert').read_text().splitlines():
        if ln.startswith('Pilas'):continue
        if ln.startswith('Firma'):
            t=ln.split();key=(tuple(sorted(map(int,t[2:]))),int(t[1]));assert key not in allrows
        else:
            allrows[key].append(ln.split(' / '));extra+=1
    assert set(allrows)=={(L,m) for L in spaces for m in range(128)}
    smt=0
    for (L,pat),paths in allrows.items():
        fail=z3.simplify(z3.And([fail_geometries(L,pat,rows) for rows in paths]))
        if z3.is_false(fail):continue
        sol=z3.SolverFor('QF_LIA');sol.add(*nonnegative,fail);assert sol.check()==z3.unsat,(L,pat,sol.model())
        smt+=1
    print('Fanos',len(spaces),'firmas',len(allrows),'firmas sin parche',initial,'pilas de parche',extra,'consultas enteras finales',smt,'fallas',0)
if __name__=='__main__':main()
