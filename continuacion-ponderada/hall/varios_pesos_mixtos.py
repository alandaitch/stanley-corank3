"""Comprueba la construcción por rectángulos para cualquier cantidad de pesos."""
from collections import Counter
from itertools import combinations,accumulate,product
from random import Random
from dos_pesos_mixtos import patron,restriccion,lineas_completas,hgeo
from rayos_portadores import lineas_afines


def verifica(L,grupos,weights):
    m=sum(map(len,grupos));w=[a for G,a in zip(grupos,weights) for v in G];n=sum(w)
    color={v:c for c,g in enumerate(grupos) for v in g}
    keep=set(combinations(range(m-1),2))
    for G in grupos:
        a=min(G)
        H=restriccion(L,set(G))
        for i,j in combinations(range(len(G)-1),2):
            if (i,j) not in H:keep.remove((a+i,a+j))
    demand=Counter()
    for line in L:
        colors=sorted(set(color[v] for v in line))
        if len(colors)==1 or len(line)==2:continue
        assert len(line)==3 and len(colors)==2
        a,b=colors;t=sum(color[x]==a for x in line)
        assert t==1 or b==a+1
        demand[a,b,t]+=1
    expected={}
    for a,b in combinations(range(len(grupos)),2):
        G,J=grupos[a],grupos[b];h,l=len(G),len(J)
        s=min(G);col=min(J)-1
        t1,t2=demand[a,b,1],demand[a,b,2]
        if b==a+1:
            deep,shallow=patron(h,l,t1,t2)
            cells=[(i+s,j-h+1+col,weights[a]) for i,j in deep]
            cells.extend((i+s,j-h+1+col,weights[b]) for i,j in shallow)
        else:
            cand=[(i,col+k,weights[b]) for i in G for k in range(1,l,2)]
            assert t2==0 and t1<=len(cand)
            cells=cand[:t1]
        for i,j,k in cells:
            keep.remove((i,j));expected[i,j]=k
    cuts=list(accumulate(w))[:-1]
    for (i,j),height in expected.items():
        available=[cuts[d]-cuts[c] for c,d in keep if i<=c<d<=j]
        assert cuts[j]-cuts[i]-max([0]+available)==height
    tops=[(cuts[i]-1,cuts[j]-cuts[i]-1,n-cuts[j]-1) for i,j in keep]
    I=set().union(*(set(product(*(range(v+1) for v in u))) for u in tops))
    h=Counter(map(sum,I));assert [h[j] for j in range(n-2)]==hgeo(L,w)
    return len(I),demand


def geometria():
    rng=Random(70895)
    specs=[(1,0,1),(2,2,3),(3,4,5),(3,0,7),(2,1,5),(1,1,3)]
    for attempt in range(100):
        pts=[(2,3),(457,13)];lab=[0,0]
        for k,i,j in specs:
            assert max(i,j)<len(pts)
            a,b=pts[i];c,d=pts[j];f=rng.randint(2,12)
            pts.append((a+f*(c-a),b+f*(d-b)));lab.append(k)
            if len(pts) in (3,5,7):
                pts.append((rng.randint(300,800),rng.randint(900,3200)));lab.append(k)
        # Agregamos una recta monocromática real con cuatro puntos del último bloque.
        for x in (100,253,1799,3424):pts.append((x,77*x+314159));lab.append(3)
        ordered=sorted(range(len(pts)),key=lab.__getitem__)
        P=[pts[j] for j in ordered];names=[lab[j] for j in ordered]
        G=[[j for j,c in enumerate(names) if c==b] for b in range(4)]
        L=lineas_afines(P)
        if any(len(l)>=3 and len(set(names[v] for v in l))>1 and
               (len(l)>3 or len(set(names[v] for v in l))!=2 or
                (max(names[v] for v in l)>min(names[v] for v in l)+1 and
                 sum(names[v]==min(names[z] for z in l) for v in l)==2)) for l in L):
            continue
        result=verifica(L,G,[9,5,2,1]);print('plano racional',P,'grupos',G,'monomios',result[0],'triples',sorted(result[1].items()))
        return
    raise AssertionError('sin ejemplo racional')


def main():
    geometria();rng=Random(727059);stats=Counter()
    for rep in range(90):
        s=rng.randint(3,6)
        weights=sorted(rng.sample(range(1,11),s),reverse=True)
        G=[];n=0;color={}
        for j in range(s):
            a=rng.randint(2,4);g=list(range(n,n+a));G.append(g);n+=a
            color.update({v:j for v in g})
        cand=list(combinations(range(n),3));rng.shuffle(cand);used=set();big=[]
        for t in cand:
            cs=sorted(set(color[i] for i in t))
            if len(cs)==3:continue
            if len(cs)==2 and cs[1]>cs[0]+1 and sum(color[i]==cs[0] for i in t)==2:continue
            p=set(combinations(t,2))
            if p.isdisjoint(used) and rng.randrange(3):
                big.append(t);used|=p
        L=lineas_completas(n,big)
        v,d=verifica(L,G,weights)
        stats.update(casos=1,monomios=v,triples_multicolores=sum(d.values()))
    print(dict(stats))


if __name__=='__main__':main()
