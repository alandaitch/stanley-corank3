"""Controles auxiliares de exteriores dobles. Python 3 con aserciones."""
from collections import Counter
from itertools import combinations,product
from math import comb
from pathlib import Path
from random import Random
from re import fullmatch
from sys import argv

ruta=Path(argv[1]) if len(argv)>1 else Path(__file__).parent

def edades(a):
    d={}
    for x,y in sorted(a,reverse=True):
        d[x,y]=0 if a[x,y]==0 else 1+min(d.get((x+1,y),99),d.get((x,y+1),99))
    return d

def datos(a):
    c=Counter(a.values())
    assert not c or max(c)<=4
    return c[4],c[3],2*c[0]-c[1],2*c[1]+2*c[3]-len(a)

def traspuesta(a):
    return {(y,x):v for (x,y),v in a.items()}

def leer(rows):
    w,h=len(rows[0]),len(rows)
    a={(x,y):int(v) for y,r in enumerate(rows[::-1]) for x,v in enumerate(r)}
    assert w*h==len(a) and edades(a)==a
    for (x,y),v in a.items():
        if not x*y: assert v>0
        if x+1==w or y+1==h:assert v<=2
    return a

bases={(2,2):leer(['10','21']),(3,3):leer(['210','101','212'])}
barra=[leer(['100','211']),leer(['210','321'])]
assert [datos(a) for a in barra]==[(0,0,1,0),(0,1,0,0)]
bloques={}
for nombre in ('DIAGONALES_CON_UNITARIOS','DOS_DIAGONALES_Y_EDAD_CUATRO'):
    for row in (ruta/(nombre+'.md')).read_text().splitlines():
        if not fullmatch(r'[0-9]+x[0-9]+( [0-4]+)+',row):continue
        n,*r=row.split()
        h,w=map(int,n.split('x'))
        if h==12 and w!=6:continue
        a=leer(r)
        assert len(a)==w*h
        if h==12:
            bloques[datos(a)]=a
        else:
            assert datos(a)[:3]==(0,0,0)
            bases[w,h]=a
            bases[h,w]=traspuesta(a)
assert set(bloques)=={(0,0,0,-4),(0,0,0,4),(0,0,0,0),
                     (1,2,0,0),(0,1,0,2),(0,0,1,2)}
print('Bloques',len(bloques),'cuadrados y rectángulos',len(bases))

def adosar(a,b,x,y):
    for (i,j),v in b.items():
        assert (x+i,y+j) not in a
        a[x+i,y+j]=v

def partir(n):
    assert n>=5
    return [5]*(n//5-1)+[5+n%5]

def cubrir(a,x,y,w,h,T):
    if (w,h) in bases:
        adosar(a,bases[w,h],x,y)
    elif w%2==h%2==0:
        for i,j in product(range(0,w,2),range(0,h,2)):
            adosar(a,bases[2,2],x+i,y+j)
    elif w==h==1:
        assert not T
        adosar(a,{(0,0):0},x,y)
    elif w==3:
        while h%3:
            adosar(a,barra[T],x,y)
            y+=2;h-=2
        while h:
            adosar(a,bases[3,3],x,y)
            y+=3;h-=3
    elif (w,h)==(4,7):
        for i in [0,2]:adosar(a,traspuesta(barra[T]),x+i,y)
        cubrir(a,x,y+3,w,4,T)
    else:
        for i in partir(w):
            u=y
            for j in partir(h):
                cubrir(a,x,u,i,j,T)
                u+=j
            x+=i

def superior(K,R,c,j,p,d,T):
    a={}
    cubrir(a,0,0,K,R-6,T)
    h=[(2,True)]*p+[(v,False) for v in c if v%2==0]
    o=[1]*j+sorted(v for v in c if v%2 and v>1)
    assert sum(w for w,b in h)+sum(o)+d==K
    x=0
    for w,b in h:
        altura=K-x-w+w*b
        cubrir(a,x,R-6,w,6+altura,T)
        x+=w
    for i in range(0,len(o),2):
        w=o[i]
        if i+1<len(o):
            v=o[i+1]
            base=K-x-w-v+6
            cubrir(a,x,R-6,w+v,base,T)
            cubrir(a,x,R-6+base,w,v,T)
        else:
            assert d and w>=3
            v=d
            cubrir(a,x,R-6,w+d,6+d,T)
        x+=w+v
    assert x==K
    alturas=[]
    for w,b in h+[(v,False) for v in o]+[(d,True)]:
        alturas.extend([R+K-len(alturas)-(0 if b else w)]*w)
    assert len(a)==sum(alturas)
    assert all(0<=x<K and 0<=y<alturas[x] for x,y in a)
    ar=edades(a)
    for q,b in ar.items():
        if a[q]!=b:assert not T and b==1 and a[q]==2
    return ar

rng=Random(1326)
def geometria(z,u,t,b):
    # El punto que se agrega a cada conjunto exterior, si lo hay,
    # es distinto de todos los usados en otros conjuntos.
    libres={1:u,2:b,3:t}
    pares=set(combinations(range(z),2))
    m=Counter({3:u*z,4:b*z+len(pares),5:t*z})
    F=u*z;F3=t*z
    for _ in range(4*z):
        if not pares:break
        ar=rng.choice(sorted(pares))
        s=set(ar)
        for i in rng.sample(range(z),z):
            if len(s)>=4 or rng.random()<0.48:continue
            if all(tuple(sorted((i,j))) in pares for j in s):s.add(i)
        e=len(s)
        opciones=[w for w in libres if libres[w] and rng.random()<(1 if w==2 else .35)]
        if e>=3 and rng.random()<.4:opciones.append(0)
        w=rng.choice(opciones)
        v=w+2*e
        if v-5>2*z-sum(n*(h-5) for h,n in m.items() if h>5):continue
        if w:
            libres[w]-=1
            m[w+2]-=e
            if w==1:F-=e-1
            if w==3:F3-=e-1
        m[4]-=comb(e,2)
        m[v]+=1
        for par in combinations(sorted(s),2):
            pares.remove(par)
        if rng.random()<.07:break
    assert min(m.values())>=0
    return m,F,F3

def probar(z,u,t,b):
    m,F,F3=geometria(z,u,t,b)
    K=2*z
    B=2*b+u+3*t-5
    W=K+B
    c=[w-5 for w,n in m.items() if w>5 for _ in range(n)]
    d=K-sum(c)
    g=c.count(1)
    H=comb(W+1,2)-comb(B+1,2)-sum(comb(i+1,2) for i in c)
    k=m[5]+len(c)-d
    V=m[4]
    C=2*k+V+d
    J=2*C+m[3]-F3-k
    T=H-k-C-J
    assert F==2*T-J and d>=0
    if k<=0:return
    assert 16*V>=H
    G=g if t else max(i for i in range(g,-1,-2) if 3*i<=2*k+d)
    j=g-G
    e=int(d+G==1)
    q=(d+G-e)%2
    p=(d+G-3*q-e)//2
    k1=k+p+2*q
    P=k1-2*G
    assert P>=0 and not j%2
    if t and any(v>1 and v%2 for v in c):assert P>=2
    if not t:assert F>=j+2
    A=H+G+p+3*q
    psi=2*J-A+2*k1
    assert abs(psi)<=2*K and 4*(A-2*F+12*K)>=H
    R=B%12+12
    a=superior(K,R,c,j,p,3*q+e,int(t>0))
    assert len(a)+(B-R)*K==A
    g0,k0,f0,psi0=datos(a)
    assert g0==0 and k0<=P and 0<=f0<=F and abs(psi0)<=3*len(a)
    l,f=divmod(F-f0,6*K)
    M=(B-R-12*l)//12*(K//6)
    faltan=psi-psi0-2*(P-k0+f)
    assert faltan%4==0
    usos=Counter({(1,2,0,0):G,(0,1,0,2):P-k0,(0,0,1,2):f,
                  (0,0,0,4 if faltan>=0 else -4):abs(faltan)//4})
    assert sum(usos.values())<10**7*K*K<M
    usos[0,0,0,0]=M-sum(usos.values())
    hist=Counter(a.values())
    for clave,n in usos.items():
        for v in bloques[clave].values():hist[v]+=n
    hist[0]+=6*l*K;hist[1]+=6*l*K
    pares=(A-sum(hist.values()))//4
    for i in (0,1,1,2):hist[i]+=pares
    assert tuple(hist[i] for i in range(5))==(T,J,C+q,k1,G)
    return int(t>0),3*q+e,int(j>0),int(l>0),k0,len(a)

res=Counter()
for z,t in product(range(6,16),[0,1,3]):
    for _ in range(65):
        u=rng.choice([3,5,19,32] if not t else [0,1,3,5,19,32])
        p=probar(z,u,t,10**12*(2*z)**4+rng.randrange(6))
        if p is None:continue
        t1,h,j,l,k,n=p
        res['t',t1]+=1;res['h',h]+=1;res['j']+=j;res['l']+=l
        res['n']+=n;res['k',k]+=1
print('Sin triples',res['t',0],'con triples',res['t',1],'celdas superiores',res['n'])
print('Hueco impar 0,1,3',*[res['h',h] for h in (0,1,3)])
print('Omisión parcial',res['j'],'con dominós',res['l'])
print('Treses superiores 0,1,2',*[res['k',k] for k in range(3)])
