"""Busca una palabra de diagonales. Verifica también la construcción de sombras."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys

base=Path(__file__).resolve()
sys.path.insert(0,str(base.parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines
from rev_marcado4 import staircase
import z3

def constraints(parts,sizes):
    W=sum(parts)
    E=staircase(parts); D=W-2
    levels=Counter(D-x-y for x,y in E)
    demand=[sum(max(0,l-1-j) for l in sizes) for j in range(max(sizes)-1)]
    assert sum(demand)==len(E)
    return E,[levels[i] for i in range(D+1)],demand

def color_word(cap,F,limit=2500):
    J=len(F)-1
    if J==0:
        return [0]*len(cap)
    s=z3.Solver()
    s.set(timeout=limit)
    c=[[z3.Bool(f'c{i}_{j}') for j in range(J+1)] for i in range(len(cap))]
    for i in range(len(cap)):
        s.add(z3.PbEq([(b,1) for b in c[i]],1))
        if i:
            for j in range(1,J+1):
                s.add(z3.Implies(c[i][j],c[i-1][j-1]))
        else:
            s.add(c[i][0])
    for j in range(1,J+1):
        s.add(z3.PbGe([(row[j],v) for row,v in zip(c,cap)],F[j]))
    status=s.check()
    if status!=z3.sat:return str(status)
    M=s.model()
    return [next(j for j,b in enumerate(row) if z3.is_true(M[b])) for row in c]

def check(E,F,word,rng):
    D=max(map(sum,E))
    J=len(F)-1
    C=[{v for v in E if word[D-sum(v)]==j} for j in range(J+1)]
    fixed=set()
    seen=set()
    for j in range(J,0,-1):
        assert len(fixed)<=F[j]<=len(C[j]) and fixed<=C[j]
        chosen=fixed|set(rng.sample(sorted(C[j]-fixed),F[j]-len(fixed)))
        seen.update(chosen)
        fixed={t for x,y in chosen for t in ((x+1,y),(x,y+1)) if t in E}
    marks=E-seen
    dist={}
    for u in sorted(E,key=sum,reverse=True):
        x,y=u
        dist[u]=0 if u in marks else 1+min(dist[t] for t in ((x+1,y),(x,y+1)) if t in E)
    assert [list(dist.values()).count(j) for j in range(J+1)]==F and max(dist.values())==J

def random_case(rng,W):
    n=rng.randrange(3,W+1)
    cuts=[0]+sorted(rng.sample(range(1,W),n-1))+[W]
    groups=[tuple(range(a,b)) for a,b in zip(cuts,cuts[1:])]
    extra=[]
    for _ in range(4*W):
        l=rng.randrange(3,min(n,9)+1)
        row={rng.choice(G) for G in rng.sample(groups,l)}
        if all(len(row&B)<=1 for B in extra):extra.append(row)
    L=lines(W+1,[set(G)|{W} for G in groups]+extra)
    return [len(G) for G in groups],[len(B) for B in L if W not in B]

def main():
    rng=Random(213011)
    status=Counter()
    def run(parts,L,default=False):
        E,cap,F=constraints(parts,L)
        word=color_word(cap,F)
        if isinstance(word,str):
            if default or word=='unsat':
                print(word,parts,Counter(L),cap,F,flush=True)
            status[word]+=1
            return
        check(E,F,word,rng)
        status['sat']+=1
        if default:print('sat',parts,Counter(L),cap,F,word,flush=True)
    for q in (2,3,5,7):
        # Design transversal TD(q,q): q classes, q^2 transversales de longueur q.
        run([q]*q,[q]*(q*q),True)
    for q in (5,7,11):
        p=[4]*q
        l=[q]+[3]*(q*(q-1))
        paires=sum(a*b for a,b in combinations(p,2))-sum(comb(k,2) for k in l)
        run(p,l+[2]*paires,True)
    for W in range(4,29):
        for _ in range(15):run(*random_case(rng,W))
    print(status,flush=True)
if __name__=='__main__':main()
