"""Reconstruye diseños proyectivos y coteja los dos cambios de histogramas."""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction
from math import comb
from rev_cap_mosaico import tile,hist

def proj(q,dimension):
    pts=[p for p in product(range(q),repeat=dimension+1) if next((v for v in p if v),0)==1]
    ix={p:i for i,p in enumerate(pts)}
    def norm(p):
        inv=pow(next(v for v in p if v),-1,q)
        return tuple(v*inv%q for v in p)
    lines=set();used=set()
    for i,j in combinations(range(len(pts)),2):
        if (i,j) in used:continue
        a,b=pts[i],pts[j]
        l=tuple(sorted({i}|{ix[norm(tuple((t*x+y)%q for x,y in zip(a,b)))] for t in range(q)}))
        assert len(l)==q+1;lines.add(l);used.update(combinations(l,2))
    return pts,[set(l) for l in sorted(lines)]

def check(lines,E,L,q0,npoints,stats):
    k=len(L);c=k-2;d=k-1;n=(npoints-1)//d
    assert all(len(l & E)<=2 for l in lines if l!=L)
    m=len(E)-1;N=comb(n,2);A0=comb(k,2)
    lens=Counter(len(l-E) for l in lines if q0 not in l and len(l-E)>=2)
    exp=Counter()
    for l,qty in lens.items():
        exp.update({i:qty*(l-1-i) for i in range(l-1)})
    A=comb(m,2);B=m*(n-m);C=N-A-B
    bas=Counter()
    for w,h,t in [(c,c,A),(d,c,B),(d,d,C)]:
        bas.update({i:t*cnt for i,cnt in hist(w,h,tile(w,h,'D')).items()})
    lam=Fraction(N-A0,k);gam=Fraction(k,2)
    for j in range(d):
        delta1=2*j-(d-1);delta2=2*j-(c-1) if j<c else 0
        assert exp[j]==bas[j]+lam*delta1+gam*delta2
    assert (2*lam).denominator==1 and lam>=0
    stats['diseños_apuntados']+=1;stats['al_menos_dos_exteriores']+=len(E-L)>=2
    stats['medias_aperturas']+=lam.denominator==2 or gam.denominator==2
    stats['rectas_verificadas']+=sum(lens.values())

def main():
    st=Counter()
    for q,dim in [(3,2),(5,2),(7,2),(3,3),(5,3),(3,4)]:
        pts,lines=proj(q,dim)
        for l in lines[:3]:
            for start in (0,1):
                E=set(l);X=[]
                candidates=[i for i in range(len(pts)) if i not in l][start:]
                for x in candidates:
                    if any(len(line&E)>=2 for line in lines if x in line):continue
                    E.add(x);X.append(x)
                    check(lines,E,l,x,len(pts),st)
                    if len(X)==6:break
    print(dict(st))
if __name__=='__main__':main()
