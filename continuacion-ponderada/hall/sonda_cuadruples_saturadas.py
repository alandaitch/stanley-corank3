"""Ensaya incidencias genuinas con todos los pares mixtos sobre rectas tipo 1+3."""
from itertools import combinations
from random import Random
from math import comb
from collections import Counter
from dos_pesos_mixtos import lineas_completas
import z3,sys

def genera(l):
    h=7;H=[{i,(i+1)%7,(i+3)%7} for i in range(7)];rng=Random(836)
    for _ in range(800):
        lines=[S|{h+i} for i,S in enumerate(H)];used=set();ok=True
        for i in range(h):
            avail=set(range(l))-{j for j,S in enumerate(H) if i in S};L=[]
            def rec(V):
                if not V:return True
                c=max(V,key=lambda x:sum(tuple(sorted((x,y))) in used for y in V if y!=x))
                pairs=list(combinations(sorted(V-{c}),2));rng.shuffle(pairs)
                for x,y in pairs:
                    S=sorted((c,x,y));p=set(combinations(S,2))
                    if not (p&used) and rec(V-set(S)):L.append(S);return True
                return False
            if not rec(avail):ok=False;break
            for S in L:used.update(combinations(S,2));lines.append({i,*[h+x for x in S]})
        if ok:return lineas_completas(h+l,lines)
    raise RuntimeError('no se encontró incidencia')

def tabla(h,l,X,Y,ms):
    # Umbral numérico muy grande: distinguir 2A y múltiplos pequeños de b.
    A,b=100,1;n=h+l;weights=[A]*h+[b]*l;codes=(0,b,2*b,A,2*A);s=z3.Solver();s.set(timeout=ms);E={};groups=Counter();terms={}
    for d in range(1,n-1):
        for i in range(n-1-d):
            j=i+d;opts=(0,A) if j<h-1 else (0,b) if i>=h else codes;sector=0 if j<h-1 else 1 if i>=h else 2
            ev={v:z3.Bool(f'e{i}_{j}_{v}') for v in opts};s.add(z3.PbEq([(u,1) for u in ev.values()],1));E[i,j]=ev
            for v,p in ev.items():terms.setdefault((sector,v),[]).append((p,1))
            v1=E.get((i+1,j),{0:z3.BoolVal(True)});v2=E.get((i,j-1),{0:z3.BoolVal(True)})
            for a,b1 in v1.items():
                for c,b2 in v2.items():
                    val=min(a+weights[i+1],c+weights[j]);alts=[ev[0]]
                    if val in ev:
                        low=lambda v: 101*(v//100)+100*(v%100)
                        if min(low(a)+low(weights[i+1]),low(c)+low(weights[j]))==low(val):alts.append(ev[val])
                    s.add(z3.Implies(z3.And(b1,b2),z3.Or(alts)))
    for sector,need in [(0,{A:X}),(1,{b:Y}),(2,{A:X,2*A:X,b:Y,2*b:Y})]:
        for k,v in need.items():s.add(z3.PbEq(terms[sector,k],v))
    result=s.check();print('result',result,'h,l,X,Y',h,l,X,Y,flush=True)
    if result==z3.sat:
        model=s.model();K=[(i,j,next(v for v,ex in row.items() if z3.is_true(model.eval(ex)))) for (i,j),row in E.items()];print('pérdidas',[(i,j,v) for i,j,v in K if v],flush=True)

def main():
    l=int(sys.argv[1]);h=7;L=genera(l);X=sum(len(S)==4 and sum(x<h for x in S)==3 for S in L);Y=sum(len(S)==4 and sum(x<h for x in S)==1 for S in L);assert 3*(X+Y)==h*l
    print('rectas largas',list(sorted(tuple(sorted(S)) for S in L if len(S)==4)),flush=True);tabla(h,l,X,Y,int(sys.argv[2]))
if __name__=='__main__':main()
