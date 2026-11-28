"""Certificado reproducible del fallo de todas las bandas en PG(2,3)."""
from bandas_dp import bandas_dp
from disenos import proyectivo
from testigo_bandas import pila,escal
from collections import Counter


def datos():
    rect=proyectivo(3)
    P=sorted(set.union(*map(set,rect)))
    L=[frozenset(P.index(z) for z in l) for l in rect]
    return P,L


def falla(L,w):
    states=[]
    for p in range(len(w)):
        G=tuple(l-{p} for l in L if p in l)
        res,k=bandas_dp(G,L,p,w,1000000)
        if res:return False,[p]
        states.append(k)
    return True,states


def main():
    P,L=datos()
    w=[7,7,12,7,10,10,7,6,11,8,12,12,6]
    assert falla(L,w)[0]
    for k in range(1,min(w)):
        w2=[z-k for z in w]
        r,s=falla(L,w2)
        print('traslación',k,r,s)
    print('puntos',P)
    print('pesos',w)
    print('estados',falla(L,w)[1])
    Pila=pila(L,w,0);assert Pila
    I=set();z=0;prev=None
    for v,g in Pila:
        E=escal(g)
        assert prev is None or E<=prev
        I.update((x,y,h) for x,y in E for h in range(z,z+w[v]))
        z+=w[v];prev=E
    d=sum(w)-3;n=sum(w);hh=Counter(map(sum,I))
    maxima={v for v in I if all((v[0]+u,v[1]+v1,v[2]+v2) not in I for u,v1,v2 in ((1,0,0),(0,1,0),(0,0,1)))}
    assert all(sum(t)==d for t in maxima)
    num=Counter({0:1})
    for l in L:num[n-sum(w[v] for v in l)]-=1
    for p,a in enumerate(w):num[n-a]+=sum(p in l for l in L)-1
    assert all(hh[j]-3*hh[j-1]+3*hh[j-2]-hh[j-3]==num[j] for j in range(d+1))
    print('pila',Pila,'monomios',len(I),'maximales',len(maxima))


if __name__=='__main__':main()
