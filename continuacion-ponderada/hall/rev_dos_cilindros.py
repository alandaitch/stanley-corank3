"""Valida la unión, su intersección y la pérdida de colas de dos cilindros."""
from ast import literal_eval
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random
from pathlib import Path
import re

def board(g,p):
    W=sum(g);Z=[];rows=[{},{}];F=[set(),set()]
    for i,g0 in enumerate(g):
        f=sum(g[i+1:]);a=sum(p[i+1:]);u=len(Z);Z.extend([f]*g0)
        for h,axis in ((a,0),(f-a,1)):
            for z in range(u,u+g0):rows[axis][z]=h
            if h:F[axis].add((h-1,u+g0-1))
    return Z,rows,F

def check(g,p,choose,a):
    Z,rows,F=board(g,p);D=sum(g)+a-3;I=[set(),set()];di=Counter()
    for i,U in enumerate(choose):
        assert F[i]<=U
        for y,z in U:
            assert y<rows[i][z];high=D-y-z
            for b,c,h in product(range(y+1),range(z+1),range(high+1)):
                I[i].add((h,b,c) if i==0 else (b,h,c))
        for z,nrow in rows[i].items():
            for y in range(nrow):di[min(v-y+s-z for v,s in U if y<=v and z<=s)]+=1
    both={(x,y,z) for z,_ in enumerate(Z) for x in range(rows[1][z]) for y in range(rows[0][z])}
    assert I[0]&I[1]==both
    got=Counter(map(sum,I[0]|I[1]));base=Counter()
    for d in range(D+3):
        for z,v in enumerate(Z):
            if d>=z:base[d]+=min(v,d-z+1)
        assert got[d]==base[d]-sum(n for s,n in di.items() if D+1-s<=d)
    return got

def h_direct(w):
    m=len(w);W=sum(w);F=[{i,(i+1)%7,(i+3)%7} for i in range(7)];num=Counter()
    for mask in range(1<<m):
        S=[i for i in range(m) if mask>>i&1]
        if any(set(S)<=s for s in F):continue
        P=Counter({W-sum(w[i] for i in S):1})
        for i in S:
            old=list(P.items());P.subtract({k+w[i]:c for k,c in old})
        num.update(P)
    return [sum(c*comb(d-j+2,2) for j,c in num.items() if j<=d) for d in range(W-2)]

def main():
    r=Random(11761);stats=Counter()
    for _ in range(200):
        g=r.choices(range(1,7),k=r.randrange(2,7));p=[r.randrange(t+1) for t in g];Z,R,F=board(g,p)
        marks=[U|{(v,z) for z,s in R[i].items() for v in range(s) if r.randrange(4)==0} for i,U in enumerate(F)]
        for a in (1,r.randrange(2,8)):
            h=check(g,p,marks,a);stats['tableros']+=1;stats['monomios tableros']+=sum(h.values())
    log=Path(__file__).resolve().parent.parent/'raiz'/'dos_cilindros.log'
    for line in log.read_text().splitlines():
        if not line.startswith('pesos '):continue
        w,g,p,U=[literal_eval(s) for s in re.fullmatch(r'pesos (.*?) grupos (.*?) descomposición (.*?) marcas (.*?) monomios \d+',line).groups()]
        for a in (1,2,3,4,8,15):
            h=check(g,p,list(map(set,U)),a);w[0]=a;assert h_direct(w)==[h[i] for i in range(sum(w)-2)];stats['Fano']+=1;stats['monomios Fano']+=sum(h.values())
    print(dict(stats))
if __name__=='__main__':main()
