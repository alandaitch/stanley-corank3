"""Segunda implementación mediante inversión triangular y extremos enteros por coordenada."""
from collections import Counter
from itertools import product,combinations
from random import Random
from subprocess import Popen,PIPE
from pathlib import Path
import sys
def projs(j,x):
    ms=list(range(3,3+len(x)));t=j+3
    return [x[j],sum(x[:j+1]),sum((m-2)*a for m,a in zip(ms[:j+1],x)),sum((m*(m-1)//2-1)*a for m,a in zip(ms[:j+1],x)),
            sum(x[j:]),sum((m-t+1)*a for m,a in zip(ms[j:],x[j:]))]
def hist(R):
    N=len(R);F=[0]*N
    for i in reversed(range(N)):F[i]=R[i]-sum((j-i+1)*F[j] for j in range(i+1,N))
    return F
def rows(J,bounds,area):
    obs={}
    for j in range(J):
        for h in range(6):
            # Evaluar cada unidad de R da la fila, sin calcular diferencias de segundo orden.
            coef=tuple(projs(j,hist([int(t==i) for t in range(J)]))[h] for i in range(J))
            l,r=bounds[j][2*h:2*h+2]
            a,b=obs.get(coef,(l,r))
            obs[coef]=max(a,l),min(b,r)
    key=tuple([0]*(J-1)+[1]);l,r=obs[key];obs[key]=max(1,l),r
    out=sorted((l,r,*key) for key,(l,r) in obs.items())
    return sorted(out+[(area,area,2,*([1]*(J-1)))])
def alternate(bounds,rows):
    b=[list(p) for p in bounds];n=len(b)
    while True:
        changed=False
        for lo,hi,*coeff in rows:
            for j in range(n):
                v=coeff[j]
                lower=sum(min(c*q[0],c*q[1]) for i,(c,q) in enumerate(zip(coeff,b)) if i!=j)
                upper=sum(max(c*q[0],c*q[1]) for i,(c,q) in enumerate(zip(coeff,b)) if i!=j)
                # Aritmética distinta: recorrer todos los valores propios restantes.
                good=[x for x in range(b[j][0],b[j][1]+1) if lower+v*x<=hi and upper+v*x>=lo]
                if not good:return None
                pair=[good[0],good[-1]]
                if pair!=b[j]:changed=True;b[j]=pair
        if not changed:return b
def geometry(rng):
    n=rng.randint(7,16);pts=list(range(n));w=[2]*3+[1]*(n-3)
    covered=set();lines=[]
    for _ in range(30*n):
        l=sorted(rng.sample(pts,rng.randint(3,min(6,n-1))))
        pairs=set(combinations(l,2))
        if not covered&pairs:lines.append(l);covered|=pairs
    lines.extend([list(g) for g in combinations(pts,2) if g not in covered])
    assert sum(len(l)*(len(l)-1)//2 for l in lines)==n*(n-1)//2
    masses=sorted((sum(w[i] for i in l) for l in lines),reverse=True)
    H,K=masses[1],masses[0];Y=[masses[1:].count(l) for l in range(3,H+1)]
    return Y,sum(w)-K,K

def main():
    rng=Random(71653)
    process=Popen([sys.argv[1]],text=True,stdin=PIPE,stdout=PIPE)
    st=Counter()
    for step in range(320):
        genuine=step%3==0
        if genuine:Y,k,K=geometry(rng);st['geometrias']+=1
        else:Y=[rng.randrange(4) for _ in range(rng.randrange(2,6))]+[rng.randrange(1,4)];k,K=21,10
        J=len(Y);R=[sum((j-i+1)*Y[j] for j in range(i,J)) for i in range(J)]
        area=R[0]+sum(R);col=0;e=k*K+k*(k-1)//2+1-col-area
        rowspec=[]
        for j in range(J):
            vals=[]
            for x in projs(j,Y):
                vals.extend((x-rng.randrange(5),x+rng.randrange(5)))
            rowspec.append(vals)
        if step%4==1:
            j=rng.randrange(J);h=rng.randrange(6)
            rowspec[j][2*h+1]=projs(j,Y)[h]-rng.randrange(1,3)
        B=[(max(0,x-rng.randrange(3)),x+rng.randrange(3)) for x in R]
        fields=[J,k,K,e,col,*[v for r in rowspec for v in r],*[v for q in B for v in q]]
        process.stdin.write(' '.join(map(str,fields))+'\n');process.stdin.flush()
        parts=[list(map(int,s.split())) for s in process.stdout.readline().split('/')]
        assert parts[0][0]==len(parts)-2
        actual=sorted(tuple(v) for v in parts[1:-1]);ref=rows(J,rowspec,area)
        assert actual==ref
        got=parts[-1];after=alternate(B,ref)
        assert bool(got[0])==(after is not None)
        if after is not None:
            assert list(zip(got[1::2],got[2::2]))==list(map(tuple,after))
        if J<=5:
            for u in product(*(range(x,y+1) for x,y in B)):
                st['puntos']+=1
                y=hist(u)
                if u[0]+sum(u)!=area or y[-1]<1:continue
                if any(not l<=v<=h for j,b in enumerate(rowspec) for l,v,h in zip(b[::2],projs(j,y),b[1::2])):continue
                assert after is not None and all(l<=x<=h for x,(l,h) in zip(u,after))
                st['admisibles_conservados']+=1
        st['cajas']+=1;st['proyecciones']+=6*J
    process.stdin.close();assert process.wait()==0
    print(dict(st))
if __name__=='__main__':main()
