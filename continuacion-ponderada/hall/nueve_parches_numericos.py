"""Busca una cobertura exacta de los pesos en las firmas sin una única pila dominante."""
from collections import Counter
from functools import cache
from itertools import combinations,permutations,accumulate
from pathlib import Path
from z3 import Int,Sum,And,Or,Not,Solver,sat,unsat

@cache
def dom(a,b):
    ma,ca=divmod(a,16);mb,cb=divmod(b,16)
    return 2*(mb.bit_count()-ma.bit_count())+cb>=ca and all((ma>>i).bit_count()<=(mb>>i).bit_count() for i in range(9))

def firmas(lines,ind):
    miss=[(i,j) for i,j in combinations(range(9),2) if not any((1<<i|1<<j)&v==(1<<i|1<<j) for v in lines)]
    partners=[sum(1<<(y if x==i else x) for j,(x,y) in enumerate(miss) if ind>>j&1 and i in (x,y)) for i in range(9)]
    @cache
    def words(S,q):
        ds=[S&M for M in lines if M>>q&1 and S&M];rest=S^sum(ds)
        ds += [1<<i for i in range(9) if rest>>i&1]
        return [tuple(16*m+(m&partners[q]).bit_count() for m in accumulate(word)) for word in permutations(ds)]
    return words

def obligations(old,new):
    if not new:return ()
    ef=new[-1]%16
    if not old:return tuple(range(1,ef))
    return old[:-1]+tuple(x for x in range(old[-1],(old[-1]//16)*16+ef))

def solve(lines,mask):
    words=firmas(tuple(lines),mask);W=[Int('w'+str(i)) for i in range(9)]
    sy=Solver();sy.add(W[0]>=2,*[a<=b for a,b in zip(W,W[1:])])
    @cache
    def form(k):
        return Sum([w for i,w in enumerate(W) if (k//16)>>i&1]+[k%16])
    traces=[]
    while sy.check()==sat:
        model=sy.model();val=[model.eval(w).as_long() for w in W]
        @cache
        def vals(k):return k%16+sum(x for i,x in enumerate(val) if (k//16)>>i&1)
        @cache
        def dfs(S,last,old,budget):
            if S==511:return ()
            u=16*(1<<last)
            for q in range(9):
                if S>>q&1:continue
                for ns in words(S,q):
                    rem=budget;ok=True
                    for c in obligations(old,ns):
                        if any(dom(c,d) and dom(d,c+u) for d in ns):continue
                        if not rem or not any(vals(c)<=vals(d)<=vals(c)+val[last] for d in ns):
                            ok=False;break
                        rem-=1
                    if ok:
                        after=dfs(S|1<<q,q,ns,rem)
                        if after is not None:return ((q,ns),)+after
            return None
        path=None
        for budget in (1,2,3,5,1000):
            path=dfs(0,0,(),budget)
            if path is not None:break
        if path is None:
            raise ValueError((lines,mask,val))
        pos=0;old=();cond=[]
        for q,ns in path:
            u=16*(1<<pos)
            for c in obligations(old,ns):
                if any(dom(c,d) and dom(d,c+u) for d in ns):continue
                cond.append(Or([And(form(c)<=form(d),form(d)<=form(c+u)) for d in ns]))
            pos=q;old=ns
        sy.add(Not(And(cond)));traces.append(path)
        print(' / '.join(str(q)+' '+' '.join(map(str,ns)) for q,ns in path),flush=True)
    assert sy.check()==unsat
    return len(traces)

def main():
    import sys
    path=Path(__file__).with_name(sys.argv[1])
    for line in path.read_text().splitlines():
        if not line.startswith('NO '):continue
        hd,sg=line.split(':');mask=int(hd.split()[1]);ls=list(map(int,sg.split()))
        print('Firma',mask,*ls,flush=True);ans=solve(ls,mask);print('Pilas',ans,flush=True)
if __name__=='__main__':main()
