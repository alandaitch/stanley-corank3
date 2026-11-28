"""Prueba el recorte impar, incluyendo diseños cíclicos que saturan las incidencias."""
from itertools import combinations,accumulate
from math import comb
from random import Random
from collections import Counter
from pathlib import Path
from dos_pesos_mixtos import hgeo,lineas_completas

def level(d):return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def neighborhood(p):return [(p[0]+1,p[1],p[2]),(p[0],p[1]+1,p[2]),(p[0],p[1],p[2]+1)]
def inner(m,t,q):
    D=m-3;T=level(D)
    C=set([p for p in level(D-1) if p[0]%2==0 and p[2]%2][:q]);assert len(C)==q
    M={p for p in T if p[2]%2} | {s for c in C for s in neighborhood(c)}
    G={w for p in C for w in neighborhood(p)};R=G|set(sorted(M-G)[:t+3*q-len(G)])
    assert len(R)==t+3*q and not any(v[2]==0 for v in R)
    return {(x,x+y+1) for x,y,z in T if (x,y,z) not in R}

def pattern(h,l,S,T1,T2,A,b):
    g=h//2;q=l//2;e=S-g*q;assert 0<e<=min(g//2,q//2) and h%2 and l%2
    guard={2*i+1 for i in range(e,g)};exp={};j=h-1
    for i in range(2*g):
        if i not in guard:exp[i,j]=A;exp[i,j+1]=A+b
        else:exp[i,j+1]=b
    for i in range(0,2*g,2):
        for j in range(h+1,h+l-2,2):
            exp[i,j]=A;exp[i,j+1]=A+b;exp[i+1,j+1]=b
        if i//2<T2:exp[i,h+l-2]=A
    for k in range(T1+2*e):exp[h-1,h+2*k]=b
    return exp

def geo(n,modals,seed):
    # Para p=1 mod 4, r²=-1: las diferencias de cada bloque son ±v,±rv.
    r=next(i for i in range(1,n) if i*i%n==n-1);todo=set(range(1,n));qu=[];rg=Random(seed)
    while todo:
        u=min(todo);orb={(z*u)%n for z in (1,-1,r,-r)};assert len(orb)==4;todo-=orb
        for i in range(n):qu.append({i,(i+u*(1+r))%n,n+(i+u)%n,n+(i+r*u)%n})
    # Abrimos plazas para triples retirando algunos cuádruples.
    rg.shuffle(qu);qu=qu[modals:];E=set().union(*(set(combinations(sorted(s),2)) for s in qu));big=qu.copy()
    for size in (4,3):
        for H in (range(n),range(n,2*n)):
            for _ in range(n*4):
                s=sorted(rg.sample(H,size));ps=set(combinations(s,2))
                if E.isdisjoint(ps):big.append(set(s));E|=ps
    mixed=[s for s in combinations(range(2*n),3) if 0<sum(i<n for i in s)<3];rg.shuffle(mixed)
    for s in mixed:
        ps=set(combinations(s,2))
        if E.isdisjoint(ps):big.append(set(s));E|=ps
    return lineas_completas(2*n,big)

def validate(n,L,A,b):
    H=set(range(n));mt=Counter((len(s&H),len(s-H)) for s in L if len(s)>2);S=mt[2,2];T1,T2=mt[1,2],mt[2,1];ex=pattern(n,n,S,T1,T2,A,b)
    I=inner(n,mt[3,0],mt[4,0]);J=inner(n,mt[0,3],mt[0,4]);w=[A]*n+[b]*n;N=sum(w);P=list(accumulate(w));good=set();num=Counter();heights={}
    for diameter in range(1,len(w)-1):
        for i in range(len(w)-1-diameter):
            j=i+diameter;keep=(i,j) in I if j<n-1 else (i-n,j-n) in J if i>=n else (i,j) not in ex
            h=0 if keep else min(w[i+1]+heights.get((i+1,j),0),w[j]+heights.get((i,j-1),0));heights[i,j]=h
            if n-1<=j and i<n:assert h==ex.get((i,j),0)
            # La columna restante tiene altura P_j-P_i-h. Su polinomio directo comienza en xz desplazados.
            width=P[j]-P[i]-h
            if width:
                off=(P[i-1] if i else 0)+(N-P[j+1]);sides=(w[i],width,w[j+1]);num[off]+=1
                for a in sides:num[off+a]-=1
                for a,c in combinations(sides,2):num[off+a+c]+=1
                num[off+sum(sides)]-=1
    ref=hgeo(L,w);obs=[sum(v*comb(d-k+2,2) for k,v in num.items() if d>=k) for d in range(N-2)];assert obs==ref
    return sum(ref),S,T1,T2

def main():
    st=Counter()
    for n in (5,13,17,29):
        for cut in range((n-1)//4):
            L=geo(n,cut,794+cut);st['geometrías']+=1
            for A,b in ((3,2),(9,1),(11,8)):
                h,S,t1,t2=validate(n,L,A,b);st.update(ponderaciones=1,monomios=h,cuadruples=S,HLL=t1,HHL=t2)
    print(dict(st))
if __name__=='__main__':main()
