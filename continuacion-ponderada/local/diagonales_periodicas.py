"""Control de dos familias reales de gran tamaño, mediante sus incidencias por simetría."""
from collections import Counter
from itertools import accumulate
from math import comb,isqrt

def capacities(groups,count,k):
    # f_0=s-1; f_j-f_(j-1)=s-1-(número de grupos con tamaño <=j).
    s=sum(groups.values())
    f=s-1;smalls=0
    for j in range(k):
        if j:
            smalls+=groups.get(j,0)
            f+=s-1-smalls
        yield f

def check(m,q,special):
    if m>q or any(q%d==0 for d in range(2,isqrt(q)+1)):raise ValueError(q)
    # En TD(m,q) los pares de grupos distintos tienen coordenadas lineales únicas.
    if special:
        # (m+1) filas de q abscisas. Son grupos las columnas. La fila 0 es L.
        # Las m filas restantes determinan q(q-1) transversales no verticales ni horizontales
        # usando y=ax+b, a!=0. Los pares restantes son ordinarios.
        K=q;k=m*q
        groups={m+1:q}
        B=comb(q,2)*(m+1)**2-comb(K,2)
        e={m:q*(q-1)}
        if m==2:raise ValueError(m)
        e[2]=B-comb(m,2)*e[m]
    else:
        # m filas de q puntos, con q^2 transversales x=ay+b. Las filas son grupos.
        # Distinguimos una transversal, sin alterar las restantes.
        K=m;k=m*(q-1)
        groups={q:m}
        e={m:q*q-1}
        B=e[m]*comb(m,2)
    N=4*m*comb(m,2)
    assert k>=6*N*N
    f=[sum(n*max(l-1-j,0) for l,n in e.items()) for j in range(m-1)]
    a=[(N*x+B-1)//B+1 for x in f[1:]]
    period=[]
    for h in range(1,a[0]+1):
        period.extend(range(1+sum(x>=h for x in a)))
    assert len(period)<=N
    period.extend([0]*(N-len(period)))
    assert period[0]==0 and all(y==0 or y==x+1 for x,y in zip(period,period[1:]))
    got=Counter()
    M=0
    for j,fj in enumerate(capacities(groups,e,k)):
        got[period[j%N]]+=fj
        M=max(M,fj)
    assert sum(got.values())==B and M*k<=2*B
    for j,target in enumerate(f[1:],1):
        assert got[j]>=target
        assert abs(got[j]*N-B*a[j-1])<=3*N*N*M
    return q,m,special,k,B,min(got[j]-target for j,target in enumerate(f[1:],1))

if __name__=='__main__':
    for m,q in [(3,20011),(4,65537),(5,100003),(6,200003),(7,300007)]:
        for e in [False,True]:print(check(m,q,e),flush=True)
