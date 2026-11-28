"""Comprueba perfiles por las parejas etiquetadas y por el numerador de las cadenas."""
from bisect import bisect_left
from collections import Counter
from math import comb, isqrt
from una_clase_triple import floors
from itertools import combinations
from random import Random

def algorithm(K,k,R):
    free=list(range(1,k))+[k]*K;pending=R[:];tails=Counter();z0=0;first=True
    count=0;single=0;chains=[]
    while any(pending):
        while pending[-1]==0:pending.pop()
        s=len(pending)
        if len(free)<=s:return None
        bottom=free[-s-1]
        hs=[min(k,bottom+s-i) for i in range(s+1)]
        for i in range(s):
            if pending[i]<hs[i+1]:q=i;break
        else:q=s
        if first:z0=s-q;first=False
        if q and hs[0]>hs[1]:count+=1;single+=(q==1)
        v=hs[1:q+1]+pending[q:]
        assert all(x>y or x==y==k for x,y in zip(v,v[1:]))
        chains.append(v)
        for j,h in enumerate(v,1):
            if h:tails[j]+=h
        if q:del free[-q-1:]
        for i in range(q,s):
            for _ in range(1+(i==0)):
                where=bisect_left(free,v[i])
                if len(free)==where:return None
                free.pop(where)
        pending=[a-b for a,b in zip(pending[:q],hs[1:])]
    assert all(tails[i]==v for i,v in enumerate(R,1))
    return count,single,z0,chains
def check(a,gs,ls,st):
    W=sum(gs);n=W+a;d=len(gs);ext=Counter(ls)
    assert max(ls)<=d and all(g>=1 for g in gs)
    # Las parejas aún sin línea forman las exteriores ordinarias, de manera única.
    rem=comb(W,2)-sum(comb(g,2) for g in gs)-sum(comb(l,2)*v for l,v in ext.items())
    assert rem>=0;ext[2]+=rem;e=ext.total()
    allL=ext.copy();allL.update(g+a for g in gs)
    K=max(allL);allL[K]-=1
    J=max(L for L,num in allL.items() if num)-2;k=n-K
    if J>=k:return
    R=[sum(max(0,L-j-1)*v for L,v in allL.items())-(d-1)*max(0,a-j-1) for j in range(1,J+1)]
    hard=0
    for i in range(2,min(J+1,a)):
        z=sum(v for L,v in ext.items() if L>=i+1)
        S=sum(max(0,L-i-1)*v for L,v in ext.items())
        assert R[i-2]-R[i-1]==z and R[i-1]==k+S
        hard+=int(S>z+(i+1)*comb(z,2))
    if not any(R):return
    result=algorithm(K,k,R)
    if result is None:
        assert W<256*a*a and a!=4
        return
    T,one,z0,chains=result
    D=sum(v for L,v in ext.items() if L>=3)
    assert 3*T<=k+1+isqrt(D) and one<=1+isqrt(D)
    # El numerador desde el ideal está determinado por las partes de longitudes >=2.
    # La comparación llega hasta grado n-3, suficiente para polinomios de ese grado.
    parts=Counter(); prior=0
    for j in range(J,0,-1):
        parts[j+1]=R[j-1]-prior;prior=R[j-1]
    numerator={0:1}
    for m in range(3,max(K,a)+1):
        degree=n-m
        coef=parts[m]-parts[m-1]-(m==K)
        actual=-allL[m]-(m==K)+(d-1)*(m==a)
        assert coef==actual
        if coef:numerator[degree]=numerator.get(degree,0)+coef
    if W<=100:
        poly=floors(n,k,chains);r=n-3;final=allL.copy();final[K]+=1
        f=[comb(n,j)-sum(num*comb(s,n-j) for s,num in final.items() if s>=n-j)
           +(d-1)*(comb(a,n-j) if a>=n-j else 0) for j in range(r+1)]
        direct=[sum((-1)**(i-j)*comb(r-j,i-j)*f[j] for j in range(i+1)) for i in range(r+1)]
        assert poly==direct
        st['polinomios_por_subconjuntos']+=1;st['monomios']+=sum(poly)
    st['espacios']+=1;st['grandes']+=(W>=256*a*a);st['vidas_viejas_excedidas']+=hard
    st['mas_clases']=max(st['mas_clases'],W+1);st['mayor_peso']=max(st['mayor_peso'],a)
def main():
    st=Counter()
    for a in [4,5,7,9]:
        for r in (3,4,6):
            H=(256*a*a+r-1)//r+7
            # r rectas exteriores disjuntas. Siete rayos de p cruzan todas, los otros son unitarios.
            for ext_principal in (False,True):
                more=0 if ext_principal else H
                gs=[r+more]+[r]*6+[1]*(r*(H-7))
                check(a,gs,[H]*r,st)
    rng=Random(217)
    for _ in range(300):
        a=4;r=rng.randint(3,10);H=rng.randint(5,25)
        blocks=rng.randint(1,H);more=rng.randint(0,2*H)
        gs=[r+more]+[r]*(blocks-1)+[1]*(r*(H-blocks))
        check(a,gs,[H]*r,st)
    print(dict(st))
if __name__=='__main__':main()
