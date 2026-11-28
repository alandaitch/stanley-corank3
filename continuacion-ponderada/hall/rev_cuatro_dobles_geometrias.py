"""Cinco cotas y cobros de rondas en espacios de coordenadas racionales."""
from collections import Counter
from itertools import combinations
from math import comb,isqrt
from random import Random
from panales_genericos import lineas


def techo(n,q):return max(0,(n+q-1)//q)


def main():
    rng=Random(4001);st=Counter()
    for i in range(380):
        n=rng.randrange(12,76)
        pts=rng.sample([(x,y) for x in range(17) for y in range(8)],n)
        lins=lineas(pts)
        db=set(rng.sample(range(n),4));V=n-4
        m=lambda g:len(g)+len(g&db)
        lins.sort(key=m,reverse=True)
        A,B=lins[:2]; K=m(A);J=m(B)-2;k=V+8-K
        a=len(A&db);b=len(B&db);d=len(A&B&db);s=len((A&B)-db)
        e=sum(not l&db for l in lins)
        U=V-(K-2*a)
        if k-4+a<=4 or U<=0 or J<1 or k<=J:continue
        x=K-2*a-s;y=J+2-2*b-s;outside=4-a-b+d
        assert e>=x*y-outside*min(x,y)+(not a)+(not b)
        assert e>=techo(U*(K-4-a),J+1)+(not a)
        assert e>=K-4-a+(not a)
        assert e>=(K-2*a)*techo(U-(4-a)*(J-1),J+1)+(not a)
        assert e>=techo(U*(U-1-4*(J-1)),(J+1)*(J+2))
        assert K<=e+8
        if y:assert K<=2*a+s+outside+e//y
        D=[sum(m(g)>=j+2 for g in lins[1:]) for j in range(1,J+1)]
        R=[sum(D[j:]) for j in range(J)]
        u=sorted(list(range(1,k))+[k]*K,reverse=True)
        T=0
        while any(R):
            while not R[-1]:R.pop()
            p=len(R)
            if p>=len(u):break
            f=[min(k,u[p]+p-j) for j in range(p+1)]
            q=next((j for j in range(p) if R[j]<f[j+1]),p)
            if q:
                T+=int(f[0]>f[1]);del u[:q+1]
            for j in range(q,p):
                if not R[j]:continue
                for _ in range(1+(j==0)):
                    h=min(v for v in u if v>=R[j]);u.remove(h)
            R=[R[j]-f[j+1] for j in range(q)]
        assert 2*T<=k
        ds=[min(min(e,comb(V,2)//comb(j+2,2))+6+4*V//j,
                (K*k+comb(k,2)+4*(V+2))//comb(j+2,2)) for j in range(1,J+1)]
        assert all(z<=w for z,w in zip(D,ds))
        for l in range(3,min(J+2,12)+1):
            costo=k
            for j in range(1,l-1):
                h=(j-1+isqrt((j-1)**2+8*(j+1)*ds[j-1]))//(2*(j+1))
                costo+=(l-j-1)*(1+h)
            assert l*T<=costo
        st['geometrías racionales']+=1
        st['rondas cobradas']+=T
        st['enlaces de rectas principales']=st['enlaces de rectas principales']+(s+d>0)
    print(dict(st))


if __name__=='__main__':main()
