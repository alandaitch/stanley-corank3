"""Busca un núcleo alternativo por SAT. El certificado positivo se verifica sin el buscador."""
from itertools import accumulate,permutations,combinations
from math import comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).with_name('solver')))
import z3
w=(2,2,3,3,4,4);es=((4,7,7),(5,5,8),(6,6,6));n=sum(w)
W=[sorted(set(tuple(accumulate(p))[:-1] for p in permutations(e))) for e in es]
def row(d):return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
num=Counter({0:1})
for a,b in combinations(w,2):num[n-a-b]-=1
for a in w:num[n-a]+=len(w)-2
target=[sum(v*comb(d-k+2,2) for k,v in num.items() if k<=d) for d in range(n-2)]
def main():
 for a in W[0]:
  for b in W[1]:
   for c in W[2]:
    proj=[(0,1,a),(1,2,b),(0,2,c)];T=[]
    for u in row(n-3):
     if all(any(u[i]<s and u[j]<n-s for s in cuts) for i,j,cuts in proj):T.append(u)
    # Las orientaciones de cada composición ya incluyen su reversión.
    s=z3.Solver();s.set(timeout=15000)
    top=[z3.Bool('v'+str(i)) for i in range(len(T))]
    for d,h in enumerate(target):
     vs=[]
     for z in row(d):
      avail=[v for t,v in zip(T,top) if all(x<=y for x,y in zip(z,t))]
      if avail:vs.append(z3.Or(avail))
     if h>len(vs):break
     s.add(z3.PbEq([(v,1) for v in vs],h))
    else:
     st=s.check();print('cortes',proj,'apices elegibles',len(T),st,flush=True)
     if st==z3.sat:
      m=s.model();print('solución explícita', [t for t,v in zip(T,top) if z3.is_true(m.eval(v))],flush=True);return
if __name__=='__main__':main()
