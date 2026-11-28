"""Construye y cuenta marcas para rectas exteriores largas, sin cotas individuales."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from random import Random


def crear(k, grupos, largas, rnd, triples):
    """Un par sólo puede estar en una recta. Los restantes se completan como ordinarios."""
    E=set(range(k));p=k
    G=[frozenset({p})|frozenset(g) for g in grupos]
    L=G+list(map(frozenset,largas));rest=set(map(frozenset,combinations(range(k+1),2)))
    for l in L:
        pares=set(map(frozenset,combinations(l,2)))
        assert pares<=rest;rest-=pares
    for _ in range(triples):
        tri=frozenset(rnd.sample(range(k),3));pares=set(map(frozenset,combinations(tri,2)))
        if pares<=rest:
            rest-=pares;L.append(tri)
    return L+list(rest)


def verificar(k,L,grupoorden,rnd):
    p=k;g=grupoorden;D=k-2;inv=[l for l in L if p not in l]
    largas=sorted([len(l)-2 for l in inv if len(l)>=4],reverse=True)
    if not largas or sum(largas)>k-max(g)-1:return None
    actual=Counter();t=sum(len(l)==3 for l in inv);e=sum(len(l)==2 for l in inv)
    cortes=tuple(accumulate(g))[:-1]
    E=set().union(*(set(product(range(k-c),range(c))) for c in cortes))
    cant=Counter()
    for l in inv:
        for j in range(len(l)-1):cant[j]+=len(l)-1-j
    huella=set();pos=set();s=0
    for m in largas:
        tri={(s+x,y) for x in range(m+1) for y in range(m-x+1)}
        assert tri<=E
        assert len(tri&huella)==int(s>0)
        huella|=tri;pos|={(x,y) for x,y in tri if x+y<s+m}
        s+=m
    fuera=E-huella
    assert len(fuera)==e+3*t+len(largas)-1
    cand=[(x,y) for x,y in fuera if x+y!=D]
    assert len(cand)>=2*t
    best=max(([v for v in cand if sum(v)%2==r] for r in (0,1)),key=len)
    rnd.shuffle(best);pos.update(best[:t]);dist={}
    for x,y in sorted(E,key=sum,reverse=True):
        dist[x,y]=(1+min(dist[k] for k in ((x+1,y),(x,y+1)) if k in E)) if (x,y) in pos else 0
    assert Counter(dist.values())==cant
    for a in (1,4,19):
        n=k+a;num=Counter({0:1});ww={v:1 for v in range(k)}|{p:a}
        for l in L:num[n-sum(ww[v] for v in l)]-=1
        for v in ww:num[n-ww[v]]+=sum(v in l for l in L)-1
        dif=Counter()
        for (x,y),d in dist.items():
            z=n-2-x-y-d
            assert z>=a
            dif[x+y]+=1;dif[x+y+z]-=1
        h=list(accumulate(dif[i] for i in range(n-2)))
        assert h==[sum(b*comb(i-j+2,2) for j,b in num.items() if j<=i) for i in range(n-2)]
        actual['monomios']+=sum(h)
    actual['casos']=1
    return actual


def main():
    rnd=Random(334721);tot=Counter()
    for r in range(1,11):
        for rep in range(13):
            bloques=[];usados=[];k=0
            for i in range(r):
                nuevos=rnd.randrange(3,8)
                B=set(range(k,k+nuevos));k+=nuevos
                if i and rep%3!=2:B.add(rnd.choice(usados))
                else:B.add(k);k+=1
                bloques.append(B);usados.extend(B)
            # Terminamos el espacio eligiendo grupos que cortan cada bloque a lo sumo una vez.
            k+=rnd.randrange(0,12);grp=[]
            for j in range(k):
                aptos=[g for g in grp if all(j not in l or not(g&l) for l in bloques)]
                if aptos and rnd.random()<.7:rnd.choice(aptos).add(j)
                else:grp.append({j})
            L=crear(k,grp,bloques,rnd,4*k);g=[len(v) for v in grp];rnd.shuffle(g)
            res=verificar(k,L,g,rnd);assert res
            tot.update(res);tot['máximo de rectas largas']=max(tot['máximo de rectas largas'],r)
    print(dict(tot))


if __name__=='__main__':main()
