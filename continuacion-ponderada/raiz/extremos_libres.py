"""Prueba primero cilindros del núcleo y opcionalmente todos los ideales de tipo dos."""
from cubo_fano import P,LINEAS,BASES,perfil
from itertools import combinations,permutations,product
from math import prod
from collections import Counter
from random import Random

def opciones(B,w):
    Q=P-set(B);W=sum(w[i] for i in Q);g={};E=[]
    for i,p in enumerate(B):
        xs=sorted(set(range(3))-{i})
        grupos=[sum(w[q] for q in L&Q) for L in LINEAS if p in L and L&Q]
        for j in xs:g[i,j]=next(sum(w[q] for q in L&Q) for L in LINEAS if {p,B[j]}<=L)
        fac=[]
        for a,b,c in sorted(set(permutations(grupos))):
            extremos={xs[1]:a,xs[0]:c}
            if all(extremos[j]>=g[i,j] for j in xs):
                fac.append(((a,a+b),{j for j in xs if extremos[j]==g[i,j]}))
        E.append(fac)
    return W,E,g

def buscar(B,w,exhaustivo):
    Q=P-set(B);L=next(l for l in LINEAS if l<=Q);p,=Q-L
    W,E,g=opciones(B,w);e=w[p];a,b,c=[w[i] for i in sorted(L)]
    objetivo=perfil((e,a+b,c),(e,a,b+c));vol=e*(a*b+a*c+b*c)
    compatibles=[]
    for xyz in product(*E):
        if all(not g[i,j] or j in xyz[i][1] or i in xyz[j][1] for i,j in combinations(range(3),2)):
            compatibles.append([x[0] for x in xyz])
    def firma(v):
        mask=0
        for n,es in enumerate(compatibles):
            if all(any(v[h]<=c<=W-v[j] for c in es[k])
                   for k in range(3) for j,h in [sorted(set(range(3))-{k})]):mask|=1<<n
        return mask
    for a,b,c in set(permutations(w[i] for i in L)):
        u,v=(e,a+b,c),(e,a,b+c)
        for orden in permutations(range(3)):
            if firma(tuple(u[i] for i in orden))&firma(tuple(v[i] for i in orden)):return 'cilindro'
    if not exhaustivo:return 'sin cilindro'
    pts=[((i,j,W-i-j),firma((i,j,W-i-j))) for i in range(1,W-1) for j in range(1,W-i)]
    for (u,mu),(v,mv) in combinations([(u,mu) for u,mu in pts if mu],2):
        if mu&mv and prod(u)+prod(v)-prod(map(min,zip(u,v)))==vol and perfil(u,v)==objetivo:return 'otro ideal'
    return 'imposible'

def main():
    B=(0,1,2);w=[1,1,1,1,4,2,4]
    print('ejemplo de extremos fijados',buscar(B,w,True),flush=True)
    st=Counter()
    for v in product(range(1,6),repeat=4):
        if tuple(sorted(v[:3]))!=v[:3]:continue
        ans=buscar(B,[1,1,1,*v],True);st[ans]+=1
        if ans=='imposible' and st[ans]==1:print('fallo relajado',v,flush=True)
    print('perfiles',dict(st),flush=True)
if __name__=='__main__':main()
