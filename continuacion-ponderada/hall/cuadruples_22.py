"""Prueba las alturas del recorte 2×2 y el h-vector de incidencias ponderadas."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo,restriccion

def altura_patron(h,l,T1,T2,S,A,b):
    g=h//2;s=[0]*g;d=[0]*g;r=S
    for p in range(g):s[p]=min(l//2,r);r-=s[p]
    assert r==0;r=T2
    for p in range(g):
        if r and 2*s[p]<l:d[p]=1;r-=1
    for p in range(g):
        t=min(l-2*s[p]-d[p],r);d[p]+=t;r-=t
    assert r==0;loss={};single=[]
    for p,(n,c) in enumerate(zip(s,d)):
        i=2*p;start=h-1
        for _ in range(n):
            j=start;loss[i,j]=A;loss[i,j+1]=A+b;loss[i+1,j+1]=b;start+=2
        for j in range(start,start+c):loss[i,j]=A
        start+=c
        if c:
            single.extend((i+int((j-start)%2==0),j) for j in range(start,h+l-1))
        else:
            for a in (i,i+1):single.extend((a,j) for j in range(start+1,h+l-1,2))
    if h%2:single.extend((h-1,j) for j in range(h,h+l-1,2))
    assert len(single)>=T1
    for t in single[:T1]:assert t not in loss;loss[t]=b
    return loss

def verifica(L,h,l,A,b):
    H=set(range(h));M=set(range(h,h+l));W=[A]*h+[b]*l;n=sum(W)
    mt=Counter((len(t&H),len(t&M)) for t in L if t&H and t&M and len(t)>2)
    T1,T2,S=mt[1,2],mt[2,1],mt[2,2];assert sum(mt.values())==T1+T2+S
    assert S<=h//2*(l//2)
    loss=altura_patron(h,l,T1,T2,S,A,b)
    return T1,T2,S,verifica_alturas(L,h,l,A,b,loss)

def verifica_alturas(L,h,l,A,b,loss):
    H=set(range(h));M=set(range(h,h+l));W=[A]*h+[b]*l;n=sum(W)
    g=restriccion(L,H);m=restriccion(L,M)
    P=list(accumulate(W))[:-1];K=set();tops=[]
    for i,j in combinations(range(h+l-1),2):
        keep=(i,j) in g if j<h-1 else (i-h,j-h) in m if i>=h else (i,j) not in loss
        if keep:K.add((i,j));tops.append((P[i]-1,P[j]-P[i]-1,n-P[j]-1))
    for (i,j),v in loss.items():assert P[j]-P[i]-max([0]+[P[d]-P[c] for c,d in K if i<=c<d<=j])==v
    I=set().union(*(set(product(*(range(c+1) for c in a))) for a in tops));poly=Counter(map(sum,I))
    assert [poly[j] for j in range(n-2)]==hgeo(L,W)
    return len(I)

def main():
    r=Random(564);stats=Counter()
    for _ in range(280):
        h=r.randint(2,7);l=r.randint(2,7);V=list(range(h+l));b,A=sorted(r.sample(range(1,7),2));big=[];used=set()
        candidates=list((a,b,c,d) for a,b in combinations(range(h),2) for c,d in combinations(range(h,h+l),2));r.shuffle(candidates)
        limit=r.randint(1,min(h,l))
        for t in candidates:
            if len(big)>=min(limit,(h//2)*(l//2)):break
            pairs=set(combinations(t,2))
            if pairs.isdisjoint(used):big.append(t);used|=pairs
        triples=list(combinations(V,3));r.shuffle(triples)
        for t in triples:
            p=set(combinations(t,2))
            if p.isdisjoint(used) and r.randrange(2):big.append(t);used|=p
        if [set(a) for a in big]==[set(V)]:continue
        t1,t2,s,v=verifica(lineas_completas(h+l,big),h,l,A,b)
        stats.update(espacios=1,cuadruples=s,HHL=t2,HLL=t1,monomios=v)
    print(dict(stats))
if __name__=='__main__':main()
