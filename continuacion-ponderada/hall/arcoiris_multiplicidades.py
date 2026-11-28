"""Audita el criterio de multiplicidades para triples con tres grupos transversales."""
from itertools import product
from collections import Counter
from random import Random
from rev_minimo_triple import audit

def main():
    r=Random(3233);counts=Counter()
    for case in range(180):
        A,B,C=[r.randint(2,9) for _ in range(3)];X=list(range(A));H=list(range(A,A+B));Y=list(range(A+B,A+B+C));b=r.randint(1,4)
        w=([b+3]*A if case%2==0 else r.choices(range(b+1,b+5),k=A))+[b]*B+r.choices(range(b+1,b+8),k=C)
        tri=[(x,H[h],y) for (i,x),(j,y) in product(enumerate(X),enumerate(Y)) if (h:=(i+j)%max(A,B,C))<B and r.randrange(3)]
        T=Counter((w[x],w[y]) for x,_,y in tri);ny=Counter(w[y] for y in Y);rows={a:max((T[a,d]+s-1)//s for d,s in ny.items()) for a in {w[x] for x in X}}
        if sum(rows.values())>B:assert case%2==1;counts['omitidos']=1+counts['omitidos'];continue
        selected=[x for a,k in rows.items() for x in [v for v in X if w[v]==a][:k]];order=[v for p in zip(selected,H) for v in p];order+=list(set(X+H)-set(order))+Y;loc={v:i for i,v in enumerate(order)};cells={}
        for (a,d),t in T.items():
            free=[(loc[x],loc[y]-1) for x,y in product(selected,Y) if (w[x],w[y])==(a,d)];cells.update(dict.fromkeys(r.sample(free,t),b))
        val=audit(w,tri,order,cells);counts.update(espacios=1,monomios=val,triples=len(tri))
    print(dict(counts))
if __name__=='__main__':main()
