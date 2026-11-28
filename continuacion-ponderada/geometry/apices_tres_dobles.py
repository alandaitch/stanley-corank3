"""Busca directamente los maximales, sin imponer filas, en los histogramas pequeños."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from sys import argv
import json, gzip
import z3
from math import comb

def mon(d):
    return [(x,y,d-x-y) for x in range(d+1) for y in range(d-x+1)]

def expected(n,h):
    return [comb(i+2,2)-sum(freq*comb(i-n+mass+2,2) for mass,freq in h.items()
           if i>=n-mass) for i in range(n-2)]

def realize(k,K,counts,ms):
    n=k+K;D=n-3
    hh=Counter({j+3:c for j,c in enumerate(counts)})
    hh[K]+=1
    hf=expected(n,hh);coords=[mon(d) for d in range(D+1)]
    if hf[-1]<=0:return None,'inviable'
    solver=z3.SolverFor('QF_FD'); solver.set('timeout',ms)
    flags=[{t:z3.Bool(f'p{x}_{y}_{z}') for t in coords[d] for x,y,z in [t]}
            for d in range(D+1)]
    for d in range(D+1):
        row=list(flags[d].values());need=hf[d]
        if not 0<=need<=len(row):return None,'inviable'
        if need==len(row):solver.add(*row)
        elif need==0:solver.add(*(z3.Not(z) for z in row))
        else:solver.add(z3.PbEq([(t,1) for t in row],need))
        if d==D:continue
        for (x,y,z),flag in flags[d].items():
            children=[flags[d+1][tt] for tt in [(x+1,y,z),(x,y+1,z),(x,y,z+1)]]
            solver.add(flag==z3.Or(*children))
    state=solver.check()
    if state!=z3.sat:return None,str(state)
    m=solver.model();tops=[t for t,f in flags[D].items() if z3.is_true(m.eval(f))]
    assert all(sum(t)==D for t in tops)
    for d,row in enumerate(coords):
        covered=sum(any(x<=X and y<=Y and z<=Z for X,Y,Z in tops) for x,y,z in row)
        assert covered==hf[d]
    return tops,'testigo'

def main():
    folder=Path(__file__).resolve().parent
    src=Path(argv[1]);lim=int(argv[2]);suffix=argv[3] if len(argv)>3 else '5'
    stats=Counter()
    with gzip.open(folder/f'apices_tres_dobles_{suffix}.jsonl.gz','wt') as f:
        for line in src.read_text().splitlines():
            if not line.startswith('f '):continue
            data=list(map(int,line.split()[1:]));j,k,K,e,col,*H=data
            witness,why=realize(k,K,H,lim)
            stats[why]+=1
            if witness:print(json.dumps([data,witness],separators=(',',':')),file=f)
            else:print(why,line,flush=True)
    print(dict(stats))
if __name__=='__main__':main()
