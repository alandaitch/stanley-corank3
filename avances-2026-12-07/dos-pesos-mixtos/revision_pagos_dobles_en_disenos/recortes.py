"""Recortes de planos. Solo primeras rondas, por color."""
from control import Capacidades
from math import comb,isqrt


def comprobar(q,d,pg):
    K=q+int(pg)
    n=q*q+(q+1)*int(pg)-d
    b=q*(q+1)+int(pg)-int(K-d<2)
    faltantes=q*d
    enteras=b-faltantes-int(K-d>=2)
    assert d>=2 and enteras>=1
    lista0={K:1,K-1:faltantes//2}
    if K-d>=2:lista0[K-d]=1
    lista1={K:enteras-1,K-1:faltantes-faltantes//2}
    h=2*q
    assert sum(comb(k,2)*z for L in (lista0,lista1) for k,z in L.items())==comb(n,2)
    assert n>=q*q-q and q*q<=b<=q*q+q+1
    R=0
    D=b
    cuenta=[]
    for L in (lista0,lista1):
        color=sum(L.values())
        assert color>=100*q
        r=[sum(max(k-i-1,0)*z for k,z in L.items()) for i in range(1,max(L)-1)]
        assert min(x-y for x,y in zip(r,r[1:]))>=color-1
        t=isqrt(2*r[0])
        R+=t
        D=min(D,color-1-t-2*h)
        F=Capacidades(n)
        cota=2*F.libres-18*h
        a=sum(z>cota for z in r)
        beta=int(r[-1]<12*h)
        p=len(r)
        assert 1<=a and a+beta<=p
        f=F.altas(a+1)
        for i in range(1,a+1):F.consumir(f[i],f[i])
        F.consumir(f[0],f[1])
        pagos=f[1:]
        dobles=[]
        for v in reversed(r[a:p-beta]):
            u=v//2+1
            while not (F.contiene(u) and F.contiene(v-u)):
                u+=1
                assert u-v//2<=5*h+1
            F.consumir(u,u)
            F.consumir(v-u,v-u)
            dobles.append((u,v-u))
        pagos.extend(x for x,y in reversed(dobles))
        cola=[y for x,y in reversed(dobles)]
        if beta:
            assert r[-1]<12*h<F.libres
            F.minimo(r[-1])
            pagos.append(r[-1])
        assert F.exceso<=1+2*h
        assert all(x>y for x,y in zip(pagos,pagos[1:]))
        assert all(x>y for x,y in zip(cola,cola[1:]))
        assert F.suma+F.exceso+sum(pagos)+sum(cola)+pagos[0]==comb(n,2)
        assert all(r[i]==pagos[i]+(cola[i-a] if i-a<len(cola) else 0) for i in range(a,p))
        cuenta.append((a,len(cola),beta))
    P=1+isqrt(1+2304*h*h//D)
    margen=b-R-18*h-4*h*P-comb(P+1,2)
    assert D>=80*q and margen>=0
    print('PG' if pg else 'AG','d',d,'D',D,'P',P,'margen',margen,'regulares/dobles/especiales',cuenta)


if __name__=='__main__':
    assert __debug__
    q=8192
    for pg in (0,1):
        for d in (200,q//2,q-6,q-1+pg):
            comprobar(q,d,pg)
