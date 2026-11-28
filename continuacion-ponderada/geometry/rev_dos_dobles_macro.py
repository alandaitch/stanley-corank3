"""Enumeración independiente de parámetros del problema con dos puntos dobles."""
from functools import lru_cache
from itertools import product
from math import comb
import sys

def tri(x):return x*(x-1)//2
def arriba(x,y):return max(0,-(-x//y))
def vida(t,i):
    h=0
    while h+1+(i+1)*tri(h+1)<=t:h+=1
    return 1+h
@lru_cache(maxsize=200000)
def rondas(k,J,e,n):
    def d(i):return e+1+2*n//i
    v=k//2
    for m in range(3,J+3):
        v=min(v,(k+sum((m-i-1)*vida(d(i),i) for i in range(1,m-1)))//m)
    return v
@lru_cache(None)
def max_pares(n,h,maximo):
    if maximo<3 or n<h+4:return -10**6
    h=max(h,arriba(n,maximo))
    if n<h or n<h+4:return -10**6
    q,r=divmod(n-h,maximo-1)
    return q*tri(maximo)+tri(r+1)
def parametros():
    for J in range(1,17):
        for k in range(J+1,24*(J+2)**2):
            techo=k//2+tri(J)-1
            b0=max(0,k-4)
            if b0*(b0-1-2*J)>techo*(J+2)*(J+1):continue
            for K in range(J+2,techo+5):
                W=K+k-4
                posibles=[]
                for A,B in product(range(4),repeat=2):
                    a,b,z=A.bit_count(),B.bit_count(),(A&B).bit_count()
                    if z==2 or k-2+a<=4:continue
                    N=k+2*a-4
                    for c in range(2-z):
                        u,v=K-2*a-c,J+2-2*b-c
                        if min(u,v)<0 or u+v+c>W:continue
                        oblig=int(not A)
                        lim=max(u*v-(2-a-b+z)*min(u,v)+oblig+int(not B),
                                arriba(N*(K-a-2),J+1)+oblig, K-a-2+oblig,
                                (K-2*a)*arriba(N-(2-a)*(J-1),J+1)+oblig,
                                arriba(N*(N-1-2*J),(J+2)*(J+1)),0)
                        posibles.append(lim)
                if not posibles:continue
                limite=min(techo,rondas(k,J,techo,W)+tri(J)-1)
                for e in range(min(posibles),limite+1):
                    for f in range(min(K-4,W-6)+1):
                        n=W-f
                        T=rondas(k,J,e,n)
                        resid=T+tri(J)-e
                        if resid<=0:continue
                        b=next(i for i in range(1,J+1) if tri(J-i)<resid)
                        for H in range(2,K+1):
                            central=f+4
                            if min(H,central)>J+2:continue
                            mp=J if K>J+2 and K in (central,H) else K-2
                            hh=min(J+2,H)
                            cnt=max(2,H-int(f!=0))
                            p=max_pares(n,cnt,mp)
                            q=max_pares(n,cnt,J)
                            if min(p,q)<0:continue
                            if tri(W)>tri(f)+p+q+tri(H)+(e-1)*tri(hh):continue
                            if (H-2)*(W-H)>(e-1)*(hh-1):continue
                            yield J,k,K,e,f,H,mp,b

if __name__=='__main__':
    from collections import Counter
    st=Counter()
    with open(sys.argv[1],'w') as out:
        for t in parametros(): print(*t,file=out);st[t[0]]+=1
    print('Parámetros por J',sorted(st.items()),'total',sum(st.values()))
