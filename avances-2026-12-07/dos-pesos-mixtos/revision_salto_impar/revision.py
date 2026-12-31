"""Control independiente de SIEX. Python 3.12 con aserciones."""
from collections import Counter
from itertools import accumulate


def pieza(c,A):
    if c==7:
        return [9,11],15,[(20,0),(17,7),(14,14),(10,11),(7,3)],0,[-4,-7],0,[6,7]
    if c==9:
        return [11,13],21,[(24,0),(23,9),(18,18),(10,17),(9,5)],0,[-4,-9],0,[6,9]
    if c==11:
        apoyo=[(41,0),(41,13),(30,14),(29,25),(18,7),(13,1),(13,18)]
        return [A,13,15],28,[(i+A-13,j) for i,j in apoyo],13,[-6,-6,-11],7,[11,3,4]
    a=next(j for j in range(7,c,2) if 4*j>=c+3)
    W=A+2*c+6
    s=c-a+2
    H=3*c-4
    m=[(W,0),(W,c+a-4),(W-a,2*c+a-4),(W-c+a-4,c),
       (A+c-a+4,2*c-4+s),(A+a,c-a+s),(A,2*c-a+s),(A,s)]
    return [A,c+2,c+4],H,m,0,[2-a,0,-c],s,[c,1,c-s]


def tabla(M,W,lo,hi):
    # Marcamos con una cota grande las celdas sin destino alcanzable.
    cota=10**9
    prev=[cota]*(W+2)
    for j in range(hi,lo-1,-1):
        prev[W+1]=cota
        for i in range(W,0,-1):
            prev[i]=0 if (i,j) in M else 1+min(prev[i],prev[i+1])
        yield j,prev


def ctrl(c,A):
    dims,H,m,u,base,v,final=pieza(c,A)
    W=sum(dims)
    U=list(accumulate(dims))
    B=max(dims)+c-2
    P=c+2
    J=Counter()
    hist=Counter()
    cortes=sorted({x for x,y in m})
    F=[Counter() for x in cortes]
    per={(x,y+t*H) for x,y in m for t in (0,1)}
    for j,row in tabla(per,W,0,2*H-1):
        if j>=H:
            continue
        hist.update(row[1:W+1])
        if c>=11:
            J[row[A]]+=1
        if c>=13:
            l=0
            for k,r in enumerate(cortes):
                F[k].update(row[l+1:r+1])
                l=r
    assert max(hist)<=B and hist[0]==len(m)
    if c>=11:
        assert max(J)<c and sum(J.values())==H
        for i in range(P,A):
            for j,vj in J.items():
                hist[i+j]-=vj
    assert min(hist.values())>=0 and max(+hist)<=2*c+2
    assert all(hist[k]==len(m)*(k+1) for k in range(c))
    dx=hist[c]-len(m)*c
    dy=hist[c+1]-len(m)*c
    e=sum((-1)**k*f for k,f in hist.items())-len(m)
    assert (dx,dy,e)=={7:(-3,-6,1),9:(-2,-4,1),11:(1,2,1)}.get(c,(0,0,1))
    assert c*len(m)+2*dx-len(dims)*H=={7:-1,9:-1,11:-5}.get(c,12-c)<0
    if A==P and c>=13:
        a=W-cortes[-2]
        t=c-a+4
        n=2*a-2
        d=t-a
        terms=[([0,0],[a,a]),([0,a,a],[c,c,d,t,t]),([0,d,t,t],[c,c,n]),
               ([0,n],[d]),([0,d],[a,t]),([0,0,a,t],[c,c,c,c])]
        for f,(pos,neg),sign in zip(F[::-1],terms,[1,1,0,3,1,3]):
            assert sum((-1)**i*j for i,j in f.items())==sign
            assert all(f[i]-2*f[i-1]+f[i-2]==pos.count(i)-neg.count(i) for i in range(c+2))
    top=5*H+v
    M={(x,y+t*H) for x,y in m for t in range(6) if u<=y+t*H<=top}
    M.update((x,u+d-c*k) for x,d in zip(U,base) for k in range(5))
    M.update((x,top+d+c*k) for x,d in zip(U,final) for k in range(6))
    # Distancia mínima hacia atrás de dos puntas a una celda común.
    for i,j in M:
        assert i>=c
        for x,y in M:
            if (i,j)<(x,y):
                assert max(i+j,x+y)-i-min(j,y)>=c
    celdas=0
    for j,row in tabla(M,W,u-3*c,top+7*c):
        if j>top+3*c:
            continue
        assert max(row[1:W+1])<=B
        if c>=11:
            assert row[1]<=A+c-2
        celdas+=W
    return celdas,(len(m),dx,dy,e),H


if __name__=='__main__':
    n=N=0
    for c in range(7,84,2):
        for A in ([c+2] if c<11 else [c+2,c+3,2*c+7]):
            val,coef,H=ctrl(c,A)
            n+=1
            N+=val
            if A==c+2 and c<=15:
                print('c, H, (marcas, x, y, e)',c,H,coef)
    print('Cilindros y montajes',n)
    print('Celdas en los montajes',N)
