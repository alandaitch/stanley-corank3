"""Cobertura numérica de las cámaras desplazadas que carecen de dominancia simple."""
from itertools import accumulate,permutations
from functools import cache
from pathlib import Path
from ast import literal_eval
from z3 import Int,Sum,And,Or,Not,Solver,sat,unsat
from fano_dos_anclas import dom,ventana

def solve(L,pat):
    w=[Int('v'+str(i)) for i in range(7)];s=Solver();s.add(w[0]>=2,*[x<=y for x,y in zip(w,w[1:])])
    @cache
    def forma(x):return Sum([w[i] for i in range(7) if x//4>>i&1]+[x%4])
    @cache
    def ramas(S,q):
        g=[sum(1<<v for v in l if S>>v&1) for l in L if q in l];g=[t for t in g if t]
        e=(pat>>q)&1
        return [tuple([e]+[4*x+e for x in accumulate(word)]) for word in permutations(g)]
    count=0
    while s.check()==sat:
        v=[s.model().eval(x).as_long() for x in w]
        @cache
        def val(x):return sum(a for i,a in enumerate(v) if x//4>>i&1)+x%4
        @cache
        def dfs(S,p,old,budget):
            if S==127:return ()
            for q in range(7):
                if S>>q&1:continue
                for g in ramas(S,q):
                    cost=0;ok=True
                    for c in old:
                        if ventana(c,4*(1<<p),g):continue
                        cost+=1
                        if cost>budget or not any(val(c)<=val(d)<=val(c)+v[p] for d in g):ok=False;break
                    if ok:
                        z=dfs(S|1<<q,q,g,budget-cost)
                        if z is not None:return ((q,g),)+z
            return None
        path=None
        for budget in (1,2,4,30):
            path=dfs(0,0,(),budget)
            if path is not None:break
        if path is None:print('HUECO',v,flush=True);return None
        cond=[];old=();p=0
        for q,g in path:
            for c in old:
                if ventana(c,4*(1<<p),g):continue
                cond.append(Or([And(forma(c)<=forma(d),forma(d)<=forma(c)+w[p]) for d in g]))
            old=g;p=q
        s.add(Not(And(cond)));count+=1
        print(' / '.join(str(q)+' '+' '.join(str(d//4) for d in g) for q,g in path),flush=True)
    assert s.check()==unsat
    return count

def main():
    path=Path(__file__).with_name('fano_dos_anclas.log');total=fail=0
    for row in path.read_text().splitlines():
        if not row.startswith('NO '):continue
        ll,pat=row[3:].rsplit(' ',1);L=literal_eval(ll);pat=int(pat)
        print('Firma',pat,*[sum(1<<i for i in l) for l in L],flush=True)
        n=solve(L,pat)
        if n is None:fail+=1
        else:total+=n
    print('Pilas',total,'huecos',fail,flush=True)
if __name__=='__main__':main()
