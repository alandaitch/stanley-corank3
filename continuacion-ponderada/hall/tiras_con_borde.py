"""Restaura los hasta tres cuádruples que pierden las franjas por redondeo."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from pathlib import Path
from tiras_cruzadas import core,layout
from impares_22 import level,neighborhood
from dos_pesos_mixtos import hgeo
from sonda_cuadruples_saturadas import genera

def protegido(m,C,F):
    D=m-3;v=C.get(4,0);t=C.get(3,0);T=level(D)
    # La coordenada normal es x para el núcleo liviano.
    centers=set([p for p in level(D-1) if p[0]>0 and p[0]%2==0 and p[1]%2==0][:v]);assert len(centers)==v
    must=F|{y for x in centers for y in neighborhood(x)};M={p for p in T if p[0]>0 and p[0]%2==0};R=must|set(sorted(M-must)[:t+3*v-len(must)]);assert len(R)==t+3*v and R&{p for p in T if p[0]<2}==F
    return {(x,x+y+1) for x,y,z in T if (x,y,z) not in R}

def test(h,l,X,Y,A,b,L=None):
    exp,F,G,remain=layout(h,l,X,Y,A,b);p=l%3;bands=[k for k in range(p,l,3) if (h-1,h-1+k+2) in exp];assert remain in (1,2,3) and len(bands)>=2*remain+1
    # Cortaciones requeridas para los 2b anteriores y los d nuevos.
    for j,c in enumerate(bands[-2*remain:]):
        assert c>0;col=h-1+c;assert (h-1,col) not in exp
        exp[h-1,col]=b if j%2==0 else 2*b
        if j%2:G.add((0,c-2,l-1-c))
    if L:
        H=set(range(h));S=[(len(v&H),len(v-H)) for v in L];I=core(h,Counter(x for x,y in S if x>=2),F);J=protegido(l,Counter(y for x,y in S if y>=2),G)
    else:
        I={(x,x+y+1) for x,y,z in level(h-3) if (x,y,z) not in F};J={(x,x+y+1) for x,y,z in level(l-3) if (x,y,z) not in G}
    w=[A]*h+[b]*l;W=sum(w);P=list(accumulate(w));ht={};n=Counter()
    for d in range(1,h+l-1):
        for i in range(h+l-1-d):
            j=i+d;keep=(i,j) in I if j<h-1 else (i-h,j-h) in J if i>=h else (i,j) not in exp
            y=0 if keep else min(w[i+1]+ht.get((i+1,j),0),w[j]+ht.get((i,j-1),0));ht[i,j]=y
            if i<h and j>=h-1:assert y==exp.get((i,j),0),(h,l,X,Y,remain,i,j,y,exp.get((i,j),0))
            if L:
                sides=(w[i],P[j]-P[i]-y,w[j+1]);off=(P[i-1] if i else 0)+W-P[j+1]
                for j0 in range(4):
                    for t in combinations(sides,j0):n[off+sum(t)]+=(-1)**j0
    if not L:return remain
    ref=hgeo(L,w);assert ref==[sum(v*comb(k-d+2,2) for d,v in n.items() if d<=k) for k in range(W-2)];return sum(ref)

def main():
    st=Counter()
    for l in (21,27,39,45):
        h=7;L=genera(l);X=7;Y=h*(l-3)//3
        for A,b in ((9,2),(2,5)):
            V=test(h,l,X,Y,A,b,L);st.update(geometrías_ponderadas=1,monomios=V)
    for h in range(18,43):
        for l in range(20,46):
            u,r=divmod(h,3);v,s=divmod(l,3)
            for X in range(1,3*u*v+1,max(1,u//2)):
                Y=h*l//3-X
                if not 0<Y<=h*v or X>l*u:continue
                cap=h*v-3*((max(0,X-s*u)+2)//3);d=Y-cap
                if not 1<=d<=3 or Y<=(2*d)*h+d:continue
                if (h+l+X)%17==0:st['perfiles corrigiendo '+str(test(h,l,X,Y,9,2))]+=1
    print(dict(st))
if __name__=='__main__':main()
