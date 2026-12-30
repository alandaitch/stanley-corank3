"""Control independiente de TPCIL1."""
from collections import Counter


def datos(c,u):
    w=3*c
    yield w,2*c,[(2*c,u),(2*c,2*c),(2*c+u,c),(w-u,2*c+u),(w,0),(w,c+u)]
    yield w-u,c,[(c,c),(2*c-u,2*c-u),(2*c,c-u),(w-u,c),(w,0)]
    yield w,w-u,[(c,c-u),(2*c-u,w-u),(2*c,2*c-u),(w-u,2*c),(w,c),(w,0)]


def prueba(c,H,f,P,total):
    W=3*c
    cilindro=Counter()
    for y in range(H):
        for x in range(1,W+1):
            z=min(i-x+(j-y)%H for i,j in P if i>=x)
            assert z<=W-2
            if y==f:
                assert z<=2*c-1
            cilindro[z]+=1
    def cierre(n):
        primera=f-n*H
        base=primera-c+1
        marcas=[(c,c),(2*c,c),(3*c,c)]
        for i,j in P:
            marcas.extend((i,y) for y in range(j,-n*H-1,-H) if primera<=y<=0)
        marcas.sort(reverse=True)
        hist=Counter()
        for y in range(base,c+1):
            a=10**9
            k=0
            for x in range(W,0,-1):
                while k<len(marcas) and marcas[k][0]>=x:
                    i,j=marcas[k]
                    if j>=y:
                        a=min(a,i+j)
                    k+=1
                t=a-x-y
                assert 0<=t<=W-2
                if y==c:
                    assert t<c
                if y==primera:
                    assert t<=2*c-1
                hist[t]+=1
        for j in range(c):
            assert hist[j]==(j+1)*len(marcas)
        total.update(bloques=1,celdas=sum(hist.values()),ajustes=hist[W-2])
        return hist
    assert cierre(3)+cilindro==cierre(4)
    total.update(periodos=1)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    total=Counter()
    for c in range(2,23):
        for u in range(1,c//2+1):
            for H,f,P in datos(c,u):
                prueba(c,H,f,P,total)
    for k in sorted(total):
        print(k,total[k])
    print('Sin diferencias.')
