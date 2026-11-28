from itertools import product
from math import comb,gcd,lcm
from pathlib import Path
import sys,z3
FASES=('012010123','012301201','010123012')

def sistema(W,cols):
    def triangular(s,j):
        a,b=0,0
        for i in range(W-1):
            yield a
            a,b=b,2*b-a+(int(s[i%9])==j)
        yield a;yield b
    gs=list(range(1,W-3));n=len(gs)
    filas=[
        ([1]*n+[0]*4,5),([0]*n+[0,0,0,1],1),
        ([0]*n+[0,-1,-3,-6],-comb(W-5,2)-6),
        ([-1]*n+[1]*4,0)]
    for s,j in zip(FASES,cols):
        T=list(triangular(s,j))
        assert len(T)==W+1
        filas.append(([T[g] for g in gs]+[max(0,q-1-j) for q in range(2,6)],T[W]+1))
    return filas+[(gs+[0]*4,W),([comb(g,2) for g in gs]+[1,3,6,10],comb(W,2))]

def dual(W,cols):
    F=sistema(W,cols);n=len(F)
    lam=z3.Reals(' '.join('a%d'%i for i in range(n)))
    sol=z3.SolverFor('QF_LRA')
    sol.add(*(l>=0 for l in lam[:-2]))
    for col in zip(*(r for r,b in F)):
        sol.add(sum(s*l for s,l in zip(col,lam) if s)<=0)
    sol.add(sum(b*l for (r,b),l in zip(F,lam))>=1)
    chk=sol.check()
    if chk!=z3.sat:return None
    v=[sol.model().eval(l,model_completion=True).as_fraction() for l in lam]
    d=lcm(*(x.denominator for x in v));iv=[int(d*x) for x in v]
    z=gcd(*iv);iv=[x//z for x in iv]
    assert cert(F,iv)
    return iv

def cert(F,a):
    return all(x>=0 for x in a[:-2]) and sum(b*x for (_,b),x in zip(F,a))>0 and all(sum(k*x for k,x in zip(col,a))<=0 for col in zip(*(r for r,b in F)))

def iniciar():
    L=list(map(int,sys.argv[1:])) or list(range(5,201))
    idx=int(__import__('os').environ.get('INDICE','0'))
    path=Path(__file__).resolve().with_name(f'fase_nueve_{idx}.cert')
    memo={};pend=[]
    with path.open('w') as out:
        for W in L:
            ok=0
            for j in product((1,2,3),repeat=3):
                F=sistema(W,j)
                v=next((a for a in memo.get(j,[]) if cert(F,a)),None)
                if v is None:
                    v=dual(W,j)
                    if v:memo.setdefault(j,[]).append(v)
                if v is None:pend.append((W,j));continue
                print(W,*j,*v,file=out);ok+=1
            print(W,ok,'pendientes',sum(u==W for u,j in pend),flush=True)
    print('pendientes',pend,flush=True)

if __name__=='__main__':iniciar()
