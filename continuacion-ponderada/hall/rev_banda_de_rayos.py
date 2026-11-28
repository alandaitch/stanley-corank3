"""Control de presupuestos residuales directamente desde las incidencias."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from pesos_firmados import verificar_cadenas

def main():
    rng=Random(73285);stats=Counter()
    for case in range(170):
        n=rng.randint(2,8);groups=[];pt=0
        for _ in range(n):
            h=rng.randint(1,7);groups.append(tuple(range(pt,pt+h)));pt+=h
        k=pt;S=max(map(len,groups))-1
        maxL=rng.randint(2,min(n+1,6));G=max(S+1,1) if case%3==0 else rng.randint(max(S+1,2),(maxL-1)*(S+maxL)+2)
        groups.append(tuple(range(pt,pt+G)));pt+=G
        inner={e for L in groups for e in combinations(L,2)};used=set(inner);Ls=[]
        for _ in range(3*pt):
            size=rng.randint(2,maxL)
            if size<=2:continue
            t=tuple(sorted(rng.choice(g) for g in rng.sample(groups,size)))
            pairs=set(combinations(t,2))
            if pairs.isdisjoint(used):used|=pairs;Ls.append(t)
        Ls.extend(t for t in combinations(range(pt),2) if t not in used)
        ell=max(map(len,Ls));J=ell-2;sizes=[len(L) for L in Ls]
        balance=len(Ls)+sum(comb(len(L),2) for L in groups[:-1])-k*S
        B=[balance]+[sum(t>=i+2 for t in sizes) for i in range(1,J+1)]
        R=[sum(B[j:]) for j in range(J+1)];A=(G-S)*k+comb(k,2)
        assert A==balance+sum(R[1:])+(R[1] if J else 0)
        for i in range(2,J+1):
            d=B[i-1];assert R[i]-k<=comb(d,2)-i*d
        cor=2*G>=(ell-1)*(2*S+ell)
        sufficient=balance>=k//2+comb(J,2)+J-1
        assert not cor or sufficient
        stats.update(espacios=1,corolario=int(cor))
        if sufficient:
            chains=verificar_cadenas((G-S,k,J,B,R))
            stats.update(presupuestos_certificados=1,cadenas=len(chains),sin_residuo=int(not J),Kprima_uno_y_J_positivo=int(G-S==1 and J>0))
    print(dict(stats))
if __name__=='__main__':main()
