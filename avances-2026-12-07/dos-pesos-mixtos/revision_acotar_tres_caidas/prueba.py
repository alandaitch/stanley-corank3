"""Revisión independiente. Clases paralelas y elección descendente de una base."""
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb

def sistemas(m):
    P=range(m)
    L=[set(t) for k in range(3,m) for t in combinations(P,k)]
    vistos=set()
    def aumentar(lista,j):
        if lista:
            clave=min(tuple(sorted(tuple(sorted(v[i] for i in l)) for l in lista))
                      for v in permutations(P))
        else:clave=()
        if clave not in vistos:
            vistos.add(clave)
            yield lista
        for h in range(j,len(L)):
            if all(len(l&L[h])<2 for l in lista):yield from aumentar(lista+[L[h]],h+1)
    yield from aumentar([],0)

@lru_cache(None)
def coef(a,b,c):
    out=[0]*(a+b+c-2)
    for i in range(a):
        for j in range(b):
            for k in range(c):
                out[i+j+k]+=1
    return out

def verificar(m,L,limite):
    puntos=range(m)
    L=L+[set(t) for t in combinations(puntos,2) if not any(set(t)<=l for l in L)]
    assert all(sum(i in l and j in l for l in L)==1 for i,j in combinations(puntos,2))
    bases=[]
    for i,j,k in combinations(puntos,3):
        recta=next(l for l in L if j in l and k in l)
        if i in recta:continue
        fuera=[z for z in range(i+1,m) if z not in (j,k) and (z>j or z not in recta)]
        bases.append((i,j,k,fuera))
    res=[0]*6
    for a in product(range(1,limite+1),repeat=m):
        n=sum(a);r=n-3;h=[0]*(r+4)
        for i,j,k,fuera in bases:
            d=sum(a[x] for x in fuera)
            for l,c in enumerate(coef(a[i],a[j],a[k])):h[d+l]+=c
        assert h[0]==1 and h[1]<=3 and h[r]>0 and h[r+1:]==[0]*3
        sig=[h[i]-h[i-1] for i in range(r+1)]
        caidas=sum(z<0 for z in sig)
        assert all(z<0 for z in sig[r+1-caidas:])
        delta=h[r-3]-h[r-4] if r>=1 else 0
        k=h[r-3]-h[r-2]
        assert (caidas<=3)==(delta>=0) and (caidas<=2)==(k<=0)
        res[0]+=1
        res[1]+=caidas==3
        res[2]+=caidas>3
        w=[sum(a[x] for x in l) for l in L]
        if max(a)>=5:
            for x,v in enumerate(a):
                if v>=5:
                    z=sum(max(0,sum(min(5,a[y]) for y in l)-5) for l in L if x not in l)
                    assert delta==-z
                    assert (delta>=0)==all(t<=5 for t,l in zip(w,L) if x not in l)
                    res[3]+=1
            continue
        if r<3:continue
        W=r-2
        c=[max(t-5,0) for t in w]
        B=max(c);K=W-B
        H=h[r-3]
        assert delta==W-sum(c)
        assert H==comb(W+1,2)-sum(comb(t+1,2) for t in c)
        assert k==sum(t>=5 for t in w)-1-delta
        assert 3*h[r]-h[r-1]==sum(sum(a[x]==1 for x in l) for l in L)-a.count(1)
        if delta>=0:assert 2*H>=W*K
        if B:assert K==n-max(w)
        res[4]+=1
        res[5]+=caidas==3 and B>0
    return res

def contar():
    total=[0]*6;comun=[0]*6
    for m in range(3,8):
        e=[0]*6;cuenta=0
        if m<7:
            fam=sistemas(m)
        else:
            fano=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
            fam=[fano,fano[:-1]]
        for L in fam:
            cuenta+=1
            v=verificar(m,L,6 if m<6 else 4 if m==6 else 3)
            if m<=6 and sorted(map(len,L))=={3:[],4:[],5:[3,3],6:[3,4]}[m]:
                comun=[x+y for x,y in zip(comun,v)]
            e=[x+y for x,y in zip(e,v)]
        print(m,cuenta,*e)
        total=[x+y for x,y in zip(total,e)]
    print('Totales',*total)
    print('Submuestra común',*comun)
    assert comun[:2]==[13384,2361]

def umbrales():
    cuenta=0
    for K in (1,5,6,11,12,255,256,10**5,22*10**8-1,22*10**8,50*10**12,10**40-1,10**40,10**40+1):
        W0=10**12*K**4
        W1=10**25*K**4
        for W in (K,K+1,W0-1,W0,W0+1,W1-1,W1,W1+1,10**185-1,10**185):
            if W<K:continue
            a=K>=10**40 or W>=W1
            b=K>=22*10**8 or W>=W0
            assert W<10**185 or a
            if not a:continue
            assert b
            if K<6:assert W>K
            elif W>=W1:assert W>K
            else:
                assert K>=50*10**12 and K>=10**5
                assert 34*10**12*K<=72*W*K//100
            cuenta+=1
    print('Pares de frontera bajo (2)',cuenta)

if __name__=='__main__':
    contar()
    umbrales()
