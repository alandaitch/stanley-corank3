"""Controles auxiliares de Mezclas en rectas largas. Python 3 con aserciones."""
from pathlib import Path
from collections import Counter
from itertools import product
from math import comb
from re import fullmatch

def valores(a):
    c=Counter(a.values())
    return c[4],c[3],2*c[0]-c[1],4*c[0]+2*c[3]-len(a)

def verificar(a):
    d={}
    for x,y in sorted(a,reverse=True):
        d[x,y]=0 if not a[x,y] else 1+min(d.get((x+1,y),10),d.get((x,y+1),10))
    assert d==a
    assert max(d.values())<=4

def plantillas():
    md=Path(__file__).with_name("MEZCLAS_EN_RECTAS_LARGAS.md").read_text()
    rows=md.split('~~~text\n',1)[1].split('~~~',1)[0].splitlines()
    piezas={}
    for j,row in enumerate(rows):
        n,*cols=row.split()
        w=int(n)
        a={(w-1-i,y):int(v) for i,c in enumerate(cols) for y,v in enumerate(c)}
        assert len(cols)==w and all(len(c)==12 for c in cols)
        verificar(a)
        if j<2:
            assert all(v>0 for (x,y),v in a.items() if not x*y)
            assert all(v<=2 for (x,y),v in a.items() if x==w-1 or y==11)
            assert valores(a)==(0,2*w+2,0,0)
            piezas[w,'densa']=a
        else:
            assert all(v<=1 for (x,y),v in a.items() if x==w-1 or y==11)
            assert Counter(a.values())=={0:31,1:20,2:21}
            piezas[6,'negativa']=a
    for name in ["DIAGONALES_CON_UNITARIOS","DOS_DIAGONALES_Y_EDAD_CUATRO"]:
        for row in Path(__file__).with_name(name+".md").read_text().splitlines():
            if fullmatch('12x[67]( [0-4]+)+',row):
                n,*r=row.split()
                w=int(n[-1])
                a={(x,y):int(v) for y,s in enumerate(reversed(r))for x,v in enumerate(s)}
                verificar(a)
                assert all(v>0 for (x,y),v in a.items() if not x*y)
                assert all(v<=2 for (x,y),v in a.items() if x==w-1 or y==11)
                piezas[w,valores(a)]=a
    assert len(piezas)==15
    print("Plantillas verificadas",len(piezas))
    return piezas

fig=plantillas()

def apilar(a,b,x,y):
    for (i,j),v in b.items():
        assert (x+i,y+j) not in a
        a[x+i,y+j]=v

def hileras(w,h,tipo):
    return {(x,y):(h-1-y)%tipo for x in range(w)for y in range(h)}

def cuadrados(w):
    a={}
    i=0
    if w%2:
        apilar(a,fig[7,(0,0,0,0)],0,0)
        i=7
    for x in range(i,w):
        for y in range(12):
            a[x,y]=(1-(x-i)%2)+(1-y%2)
    assert valores(a)==(0,0,0,0)
    return a

def extras(k):
    a=hileras(k-6,12,1)
    apilar(a,fig[6,'negativa'],k-6,0)
    b=hileras(k-6,12,2)
    apilar(b,fig[6,(0,0,0,4)],k-6,0)
    apilar(b,hileras(k,2,2),0,12)
    for x,c,e,f in [(a,21,-1,24*k-102),(b,15,7*k-13,7*k-36)]:
        verificar(x)
        cnt=Counter(x.values())
        assert cnt[2]==c and cnt[1]-cnt[2]==e and valores(x)[2]==f
    return a,b

def prueba_bandas():
    grupos=celdas=0
    for K in range(6,34):
        a,b=extras(K)
        barra=hileras(K-2,3,1)
        apilar(barra,{(x,y):3-x-y for x,y in product(range(2),range(3))},K-2,0)
        assert valores(barra)[1]==1
        for m,j in product(range(2,4),range(1,K)):
            r=hileras(K-j,m,1)
            apilar(r,hileras(j,m,m),K-j,0)
            bloque={}
            h=0
            for v in [cuadrados(K),hileras(K,m,m),r,a,b,barra,hileras(K,1,1)]:
                apilar(bloque,v,0,h)
                h+=len(v)//K
            verificar(bloque)
            grupos+=1
            celdas+=len(bloque)
    print('Pilas reducidas',grupos,'celdas',celdas)

def margenes():
    pol=[
        [-17,-1,-132*10001,0,10**12],
        [-4,-40,10**6*6-132*10001-5],
        [0,-16*51,10**4],
        [-360,-800,10**4-200],
        [0,0,0,10**6-10],
        [-13,-3,-4*10**6,0,10**12],
        [-12,-12,-12*10**6,0,10**12],
        [-1,-21,0,0,10**12//12],
        [-3,-2,-41,-7*10**6,10**12//12],
        [0,-2,0,-10**8,10**12//12],
        [-2,-2,-16,2*10**8-7*10**6],
        [0,0,0,-15*10**7,10**12//12],
        [0,-3,0,-2*10**6,10**12//12-7*10**7],
        [-2,-1,-16,8*10**7-7*10**6],
    ]
    for p in pol:
        q=[sum(a*comb(j,i)*6**(j-i) for j,a in enumerate(p) if j>=i) for i in range(len(p))]
        assert q[0]>0 and min(q)>=0
    print('Márgenes con coeficientes no negativos',len(pol))

def gastos():
    n=0
    for L,s,V,K,tau,p,q,Q in product(range(4),range(4),range(3),range(6,15),range(3),range(4),range(4),range(5)):
        X,delta,dp,f0=17,K//3,K//2,19
        n3=s+V+delta-21*p-15*q-Q
        n2=L+V+dp-tau+p-(7*K-13)*q-Q
        marks2=X+s+L-f0-(24*K-102)*p-(7*K-36)*q-n2-n3
        assert marks2==X-f0+tau-delta-dp+2*(Q-V)+(122-24*K)*p+38*q
        n+=1
    print('Sustituciones en (9)',n)

prueba_bandas()
margenes()
gastos()
