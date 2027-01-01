"""Control adicional del apartado de minorías."""
from control import Capacidades
from math import comb,isqrt


def ensayo(q,B):
    n=q*q+q+1
    T=11 if B<10*q else 102
    C=4 if B<10*q else 1
    F=Capacidades(n)
    deudas=[B*i for i in range(q-1,0,-1)] if B else []
    inicial=deudas[:]
    saldo=[0]*len(inicial)
    t=0
    reservas=[]
    if 0<B<q:
        for i,v in enumerate(deudas):
            F.consumir(v,v)
            reservas.append(v)
            saldo[i]+=v
        F.consumir(deudas[0]+1,deudas[0])
        reservas.append(deudas[0]+1)
        deudas=[]
        t=1
    while deudas:
        p=len(deudas)
        assert t<T and all(x-y==B-t for x,y in zip(deudas,deudas[1:]))
        assert F.libres>=n-1-t*q
        f=F.altas(p+1)
        V=[f[-1]+p-1-i for i in range(p)]
        assert V[-1]>=q*q-T*q
        k=0
        while k<p and deudas[k]>=V[k]:
            k+=1
        etiquetas=V[:k]+deudas[k:]
        assert all(x>y for x,y in zip(etiquetas,etiquetas[1:])) and etiquetas[-1]>0
        usados=F.libres
        if k:
            F.consumir(f[0],V[0])
            for i in range(k):
                F.consumir(f[i+1],V[i])
                assert f[i+1]-V[i]<=C*t
            assert f[0]-V[0]<=C*t+1
        for i in range(p-1,k-1,-1):
            v=etiquetas[i]
            for _ in range(2 if i==0 else 1):
                d=v
                while not F.contiene(d):
                    d+=1
                    assert d-v<=C*T+1
                F.consumir(d,v)
                reservas.append(d)
        for i,v in enumerate(etiquetas):
            saldo[i]+=v
        assert F.libres==usados-p-1
        deudas=[x-y for x,y in zip(deudas[:k],V)]
        if deudas and not deudas[-1]:deudas.pop()
        assert not deudas or deudas[-1]>0
        t+=1
    assert saldo==inicial and F.exceso<=5255*q and len(reservas)<=q
    assert F.usados<=set(reservas)
    F0=sorted(reservas)
    if B>=q:
        j=0
        for i,d in enumerate(F0):
            while F0[j]<d-2*q:j+=1
            assert i-j+1<=C*T+1
    h=2*q
    R=isqrt(2*(n-B)*(q-1))
    D=n-B-R-2*h
    P=1+isqrt(1+2304*h*h//D)
    margen=n-F.exceso-R-14*h-4*h*P-comb(P+1,2)
    assert D>=q*q//4 and P<=193 and margen>=0
    assert F.suma+F.exceso-n==(n-B)*(comb(q+1,2)-1)
    print('q',q,'B',B,'rondas',t,'reservas',len(reservas),'W0',F.exceso,'margen',margen)


if __name__=="__main__":
    assert __debug__
    for q in (8192,):
        for B in (0,21,q-2,q,q+1,6*q+34,10*q-1,10*q,45*q-18,100*q-1):
            ensayo(q,B)
