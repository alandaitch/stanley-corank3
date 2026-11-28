"""Parte los anchos de una escalera en dos cilindros y certifica todo peso central."""
from collections import Counter
from itertools import product,accumulate,permutations
from math import comb
from pathlib import Path
import sys
import z3
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hall'))
from marcas import objetivo,completo

def dominios(g,partes):
    assert len(g)==len(partes) and all(0<=b<=a for a,b in zip(g,partes))
    W=sum(g);cap=[sum(partes),W-sum(partes)];E=[set(),set()];U=[set(),set()];z=0
    for a,b in zip(g,partes):
        cap[0]-=b;cap[1]-=a-b
        for k,h in enumerate(cap):
            E[k].update(product(range(h),range(z,z+a)))
            if h:U[k].add((h-1,z+a-1))
        z+=a
    return E,U

def resolver(E,forzadas,F,ms=1000):
    s=z3.Solver();s.set(timeout=ms)
    mets={};dist={};vars=[[] for _ in range(max(F)+2)]
    for k,D in enumerate(E):
        for x,z in sorted(D,key=sum,reverse=True):
            b=z3.Bool(f'm_{k}_{x}_{z}');mets[k,x,z]=b
            if (x,z) in forzadas[k]:s.add(b)
            suc=[t for t in [(x+1,z),(x,z+1)] if t in D]
            if not suc:s.add(b)
            for r in range(1,len(vars)):
                expr=z3.And(z3.Not(b),*[dist[k,*t,r-1] for t in suc]) if r>1 else z3.Not(b)
                v=z3.Bool(f'd_{k}_{x}_{z}_{r}');s.add(v==expr);dist[k,x,z,r]=v;vars[r].append((v,1))
    for j,l in enumerate(vars[1:],1):s.add(z3.PbEq(l,sum(v for h,v in F.items() if h>=j)))
    estado=s.check()
    if estado!=z3.sat:return str(estado),[]
    mo=s.model();U=[set() for k in E]
    for (k,x,z),b in mets.items():
        if z3.is_true(mo[b]):U[k].add((x,z))
    return str(estado),U

def histograma(L,p,w,U,a):
    W=sum(w)-w[p];top=[]
    for k,V in enumerate(U):
        for b,z in V:
            lados=[a+W-2-b-z,b+1,z+1]
            if k:lados[0],lados[1]=lados[1],lados[0]
            top.append(lados)
    box=set()
    for m in top:
        assert sum(m)==W+a and min(m)>0
        box.update(product(*map(range,m)))
    count=Counter(map(sum,box));peso=w.copy();peso[p]=a;n=W+a;num=Counter({0:1})
    for l in L:num[n-sum(peso[i] for i in l)]-=1
    for i,v in enumerate(peso):num[n-v]+=sum(i in l for l in L)-1
    assert all(count[d]==sum(c*comb(d-j+2,2) for j,c in num.items() if j<=d) for d in range(n-2))
    return len(box)

def main():
    st=Counter();fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    for w in ([1]*7,[1,1,1,1,2,2,1],[1,2,1,3,2,1,1],[1,3,2,1,2,3,1]):
        p=0;F=objetivo(fano,p,w);g=tuple(sum(w[i] for i in l-{p}) for l in fano if p in l)
        hecho=False
        for split in product(*(range(a+1) for a in g)):
            if not (0<sum(split[1:])<sum(g[1:])):continue
            E,V=dominios(g,split);r,U=resolver(E,V,F,300);st[r]+=1
            if r!='sat':continue
            assert all(V[k]<=U[k] for k in range(2))
            observed=Counter(min(b-x+v-z for b,v in U[k] if b>=x and v>=z)
                             for k,D in enumerate(E) for x,z in D)
            assert observed==F
            nmon=sum(histograma(fano,p,w,U,a) for a in (1,2,5,13))
            print('pesos',w,'grupos',g,'descomposición',split,'marcas',[sorted(i) for i in U],'monomios',nmon,flush=True)
            hecho=True;break
        assert hecho
    print(dict(st))
if __name__=='__main__':main()
