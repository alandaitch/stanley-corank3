"""Cobertura aritmética de los histogramas pendientes. Requiere z3-solver."""
from itertools import chain
from math import comb
from collections import Counter
from subprocess import check_output
import sys
from z3 import Real, Sum, SolverFor, sat, unsat


def pos(n): return max(0,n)
def C(n): return comb(pos(n),2)


def certify(states):
    S=Counter();pending=[]
    for state in states:
        J,e,k,K,A,B,g,H,s,t=state; W=k+K-5; Q=max(A,H)
        hh=min(H,J+2) if H==K and K>J+2 else H
        pack=(A,B,g)
        I=max(A*B+A*(W-A),(H-1)*(W-H)+e+s-1)
        def model():
            T=Real
            gg={j:T(f'g{j}') for j in range(1,g+1)}; ee={j:T(f'L{j}') for j in range(2,hh+1)}
            sol=SolverFor('QF_LRA')
            sol.add([u>=0 for u in chain(gg.values(),ee.values())]);G=gg.copy();E=ee.copy()
            for h in pack: G[h]=G.get(h,0)+1
            E[H]=E.get(H,0)+1
            def SG(f):return Sum([v*u for j,u in G.items() if (v:=f(j))])
            def SE(f):return Sum([v*u for j,u in E.items() if (v:=f(j))])
            sol.add(SG(lambda n:1)==s,SG(lambda n:n)==W,SE(lambda n:1)==e,SG(C)+SE(C)==C(W))
            sol.add(SE(lambda n:n)>=I)
            def Rq(x):return SE(lambda n:pos(n-x+1))+SG(lambda n:pos(n-x+1))-pos(Q-x+1)
            def Rs(i):return SE(lambda n:pos(n-i-1))+SG(lambda n:pos(n+4-i))-pos(K-i-1)-(s-1)*pos(4-i)
            sol.add(Rq(g)<=W-Q-1,Rs(t)>=k)
            for j in range(1,4):
                sol.add(SE(lambda n:C(n-j))+SG(C)-sum(C(x) for x in pack[:j])<=C(W-sum(pack[:j])))
            return sol,G,E,Rq,Rs,SG
        def failwall(val,G,Rq,SG):return [G[val]>=1,Rq(val)<=W-Q-1,Rq(val)<=SG(lambda n:(n if n>=val else 0))-A-val]
        # Todos los obstáculos expresan restricciones enteras, incluso en la relajación racional.
        sol,G,E,Rq,Rs,SG=model()
        if sol.check()==unsat: S['sin_modelo_base']+=1;continue
        for x in range(3,g+1):
            sol.push();sol.add(failwall(x,G,Rq,SG));decision=sol.check();sol.pop();assert decision in (sat,unsat)
            if decision==unsat:S['sin_modelo_pared']+=1;continue
            S['remanentes']+=1;pending.append((*state,x))
    print(dict(S),flush=True)
    return pending

if __name__=='__main__':
    raw=check_output([sys.argv[1],'estados'],text=True)
    states=[tuple(map(int,l.split()[1:])) for l in raw.splitlines() if l.startswith('s ')]
    print('parámetros enteros',len(states),flush=True)
    pending=certify(states)
    cases=''.join(' '.join(map(str,case))+'\n' for case in pending)
    print(cases,end='')
    print(check_output([sys.argv[2]],input=cases,text=True),end='')
