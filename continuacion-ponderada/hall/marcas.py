"""Distancias noreste en una escalera. SAT exacto, con límite informado."""
from itertools import permutations, product, combinations
from collections import Counter
from random import Random
import z3


def escal(w):
    n=sum(w);e=set();s=0
    for a in w[:-1]:
        s+=a;e.update(product(range(n-s),range(s)))
    return e


def perfil_recta(a):
    w=sum(a)
    return Counter(w-2-x-y for x,y in escal(a))


def objetivo(rectas,p,wt):
    c=Counter()
    for L in rectas:
        if p not in L:c.update(perfil_recta([wt[k] for k in sorted(L)]))
    return c


def solve(w,target,milis=3000):
    E=escal(w);vertices=sorted(E,key=sum,reverse=True)
    assert len(E)==sum(target.values())
    if not E:return 'sat',[]
    maxD=max(target); nb={v:[z for z in [(v[0]+1,v[1]),(v[0],v[1]+1)] if z in E] for v in E}
    s=z3.Solver();s.set(timeout=milis)
    mark={v:z3.Bool('m_%d_%d'%v) for v in E}
    dist={}
    for v in vertices:
        if not nb[v]:s.add(mark[v])
        for d in range(1,maxD+2):
            if not nb[v]:expr=False
            elif d==1:expr=z3.Not(mark[v])
            else:expr=z3.And(z3.Not(mark[v]),*(dist[u,d-1] for u in nb[v]))
            b=z3.Bool('b_%d_%d_%d'%(*v,d));dist[v,d]=b;s.add(b==expr)
    for d in range(1,maxD+2):
        h=sum(m for i,m in target.items() if i>=d)
        s.add(z3.PbEq([(dist[v,d],1) for v in E],h))
    ans=str(s.check())
    if ans!='sat':return ans,[]
    model=s.model();U=[v for v in E if z3.is_true(model.eval(mark[v]))]
    chk=Counter(min(b[0]-v[0]+b[1]-v[1] for b in U if b[0]>=v[0] and b[1]>=v[1]) for v in E)
    assert chk==target
    return ans,sorted(U)


def completo(m,big):
    big=list(map(frozenset,big));other=[]
    for x in combinations(range(m),2):
        if not any(set(x)<=L for L in big):other.append(frozenset(x))
    return big+other


def test(lines,p,w,timeout):
    rays=[sum(w[k] for k in l if k!=p) for l in lines if p in l]
    t=objetivo(lines,p,w); retorno={}
    for g in set(permutations(rays)):
        if len(g)>6:break
        v,U=solve(g,t,timeout)
        retorno[g]=v
        if v=='sat':return g,U,retorno
    return None,[],retorno


if __name__=='__main__':
    import sys,json
    fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    for w in ([1]*7,[1,1,1,1,1,1,2],[1,1,1,1,1,2,2],[1,1,2,2,2,2,2],[1,2,3,2,3,2,1]):
        g,U,r=test(fano,0,w,5000)
        print(json.dumps({'pesos':w,'composicion':g,'marcas':U,'conteos':dict(Counter(r.values()))}),flush=True)
