"""Comprueba las aperturas firmadas y los perfiles virtuales por incidencias."""
from bisect import bisect_left
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from dos_pesos_mixtos import lineas_completas
from disenos_y_caps import ranked

def tablero(g,R):
    k=sum(g)-R;z=[sum(max(0,n-i) for n in g)-max(R-i,0) for i in range(1,max(g))]
    z=list(filter(None,z));assert z==sorted(set(z),reverse=True) and all(0<t<k for t in z)
    return sorted([k]*R+[t for t in range(1,k) if t not in z]),z

def ronda(f,ds,k):
    h=len(ds)
    if h>=len(f):return None
    u=[min(k,f[-1-h]+h-j) for j in range(1,h+1)]
    p=next((j for j in range(h) if u[j]>ds[j]),h)
    vals=u[:p]+ds[p:];rem=[ds[j]-vals[j] for j in range(p)]
    if p:del f[-p-1:]
    for i in range(p,h):
        for _ in range(1+(i==0)):
            j=bisect_left(f,vals[i])
            if j>=len(f):return None
            f.pop(j)
    while rem and not rem[-1]:rem.pop()
    return vals,rem,p

def caso(L,p,a0,st):
    U=set().union(*L);W=len(U)-1;ext=[len(l) for l in L if p not in l];g=sorted((len(l)-1 for l in L if p in l),reverse=True)
    r,g2=g[:2];H=max(ext)
    D=[sum(max(l-i-1,0) for l in ext) for i in range(1,H-1)]
    for a in sorted({max(2,H-1),H+a0}):
        n=W+a
        for R,K in [(1,H),(r,r+a)]:
            if R==1 and K==r+a:continue
            masses=ext+[a+n for n in g];masses.remove(K);J=max(masses)-2
            Dsig=[sum(max(v-i-1,0) for v in masses)-(len(g)-1)*max(0,a-i-1) for i in range(1,J+1)]
            k=n-K;f=list(range(1,k))+[k]*K
            C,rem,pref=ronda(f,Dsig,k)
            assert pref==a-1 and rem==D and f==tablero(g,R)[0]
            st['aperturas']+=1
            st['apertura_rayo']+=K==r+a
    w={v:(a0 if v==p else 1) for v in U};Hreal=ranked(L,w,U);n=W+a0
    for R in sorted(set(range(1,g2+1))|{r}):
        f,holes=tablero(g,R);k=W-R;pending=D.copy();chains=[]
        while pending:
            v=ronda(f,pending,k)
            if v is None:break
            pay,pending,_=v
            assert all(x>y or x==y==k for x,y in zip(pay,pay[1:]))
            chains.append(pay)
        else:
            dif=Counter()
            for s in range(1,k+1):
                lengths=[a0+sum(t>=s for t in holes)]
                lengths += [1+sum(v>=s for v in chain) for chain in chains if chain[0]>=s]
                ones=n-s-sum(lengths);assert ones>=0
                lengths += [1]*ones
                total=n-s;prev=0
                for a in lengths[:-1]:
                    end=prev+a;h=total-end
                    for v in range(prev,end):
                        dif[s-1+v]+=1;dif[s-1+v+h]-=1
                    prev=end
            assert list(accumulate(dif[i] for i in range(n-2)))==Hreal
            st.update(tableros=1,virtuales=R not in g,monomios=sum(Hreal))
    st['geometrias']+=1

def main():
    r=Random(17283);st=Counter()
    for i in range(180):
        n=r.randint(9,38);p=0;long=[];used=set()
        for _ in range(n*3):
            size=r.randint(3,min(n-1,8))
            L=set(r.sample(range(n),size)) if r.randrange(3) else {0,*r.sample(range(1,n),size-1)}
            pr=set(combinations(sorted(L),2))
            if pr&used:continue
            used|=pr;long.append(L)
        caso(lineas_completas(n,long),p,r.randint(1,14),st)
    print(dict(st))
if __name__=='__main__':main()
