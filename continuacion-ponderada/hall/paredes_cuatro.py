"""Resuelve la extensión de paredes para un núcleo de rectas de tamaños tres y cuatro."""
from itertools import combinations,product
from math import comb
from functools import lru_cache
from collections import Counter,defaultdict
import sys,z3

def level(d):return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def boundary(m,sizes,offsets):
    D=m-3;F=set();raw=0
    for side,(s,g) in enumerate(zip(sizes,offsets)):
        for k in range(s):
            p=g+3*k
            v=((0,D-p,p),(D-p,0,p),(p,D-p,0))[side]
            assert min(v)>=0;F.add(v);raw+=1
    return F,raw

def successors(p):
    for j in range(3):yield tuple(v+int(j==i) for i,v in enumerate(p))

class Board:
    def __init__(self,m,q,t):
        self.top=level(m-3);self.sub=level(m-4);self.idx={v:i for i,v in enumerate(self.top)}
        self.x={v:z3.Bool('x_%d_%d'%v[:2]) for v in self.top};self.y={v:z3.Bool('y_%d_%d'%v[:2]) for v in self.sub};self.pool=[]
        self.S=z3.Solver();self.S.add(z3.PbEq([(v,1) for v in self.x.values()],t+3*q));self.S.add(z3.PbEq([(v,1) for v in self.y.values()],q) if self.y else q==0)
        for v,a in self.y.items():self.S.add(a==z3.And([self.x[w] for w in successors(v)]))
        for v in level(m-5):self.S.add(z3.Not(z3.And([self.y[w] for w in successors(v)])))
    def find(self,F):
        bits=sum(1<<self.idx[x] for x in F)
        if any(v&bits==bits for v in self.pool):return True
        r=self.S.check([self.x[v] for v in F]);assert r in [z3.sat,z3.unsat]
        if r==z3.unsat:return False
        model=self.S.model();R=sum(1<<i for i,v in enumerate(self.top) if z3.is_true(model.eval(self.x[v])));self.pool.append(R);return True

def cases(m,k,coords):
    fsets={}
    for sizes in product(range(m//3+1),repeat=k):
        for offsets in ([[0,0]] if k==2 else product(range(3),repeat=k)):
            if any(s and g+3*s>m for s,g in zip(sizes,offsets)):continue
            F,r=boundary(m,sizes,offsets);sig=frozenset(F);fsets[sig]=min(fsets.get(sig,10**8),r)
    return sorted(fsets.items(),key=lambda kv:-len(kv[0]))

def run(m,k,cert):
    stats=Counter();patterns=cases(m,k,None);mmax=m*(m-1)//6;bad=[]
    for q in range(m*((m-1)//3)//4+1):
        t=mmax-2*q;B=Board(m,q,t);tested=0
        for F,raw in patterns:
            if raw>t:continue
            # Cada triple de la restricción usado por una pared es una recta distinta.
            if not B.find(F):bad.append((q,t,sorted(F)))
            tested+=1
        stats['tareas']+=tested;stats['testigos']+=len(B.pool);stats['fallos']=len(bad)
        if cert:
            print(m,k,q,t,len(B.pool),*(format(v,'x') for v in B.pool),file=cert,flush=True)
    print('m',m,'k',k,dict(stats),'primer fallo',bad[0] if bad else None,flush=True)
    return bad

if __name__=='__main__':
    k,A,B=map(int,sys.argv[1:4]);f=open(sys.argv[4],'w') if len(sys.argv)>4 else None
    for m in range(A,B+1):run(m,k,f)
