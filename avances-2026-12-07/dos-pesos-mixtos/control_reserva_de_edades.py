"""Control auxiliar de RESERVA_DE_EDADES, Python 3, ejecutar sin -O."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from math import isqrt
import re

class Tablero:
    def __init__(self):
        self.a={}
        self.aparte=set()
    def poner(self,x,y,v,aparte=False):
        assert (x,y) not in self.a
        self.a[x,y]=v
        if aparte:
            self.aparte.add((x,y))
    def bloque(self,x,y,w,h,tipo,trans=False,aparte=False):
        b=plantilla(h,w,tipo) if trans else plantilla(w,h,tipo)
        for (i,j),v in b.items():
            if trans:
                self.poner(x+j,y+i,v,aparte)
            else:
                self.poner(x+i,y+j,v,aparte)
    def comprobar(self,modo):
        dist={}
        cambios=0
        for x,y in sorted(self.a,reverse=True):
            v=self.a[x,y]
            z=1+min(dist.get((x+1,y),9),dist.get((x,y+1),9)) if v else 0
            if z!=v:
                assert modo=='B' and v==2 and z==1
                assert (x+1,y) in self.aparte or (x,y+1) in self.aparte
                cambios+=1
            dist[x,y]=z
            assert not x or (x-1,y) in self.a
            assert not y or (x,y-1) in self.a
        assert cambios<=2*len(self.aparte)
        return cambios

def matriz(rows):
    return {(i,j):int(v) for j,r in enumerate(reversed(rows)) for i,v in enumerate(r)}

def hist(a):
    n=Counter(a.values())
    return n[4],n[3],2*n[0]-n[1],4*n[0]-len(a)+2*n[3]

def piezas():
    special=[
        '10101010 21212121 32210210 21021021 10110110 21221221 10101010 21212121',
        '0000000000 0011100000 0022210000 1121021000 2221002100 2102100210 2100211210 0210022210 0021121000 0002221000',
    ]
    s=Path(__file__).with_name("MUCHOS_UNITARIOS_CON_TRIPLES.md").read_text()
    special.append(re.findall(r"~~~text\n([0-3\n]+)~~~",s)[0])
    res={}
    for rows in special:
        b=matriz(rows.split())
        n=len(rows.split())
        res[n]=b
        T=Tablero()
        T.a=b
        T.comprobar("A")
        assert max(v for (x,y),v in b.items() if x+1==n or y+1==n)<=1
        if n==8:
            assert hist(b)[1]==1
        if n==10:
            assert Counter(b.values())=={0:53,1:23,2:24}
        if n==12:
            assert min(v for (x,y),v in b.items() if x*y==0)>0
            assert hist(b)==(0,26,0,0)
    for md in ("DOS_DIAGONALES_Y_EDAD_CUATRO","DIAGONALES_CON_UNITARIOS"):
        for line in Path(__file__).with_name(md+".md").read_text().splitlines():
            if not re.fullmatch(r"12x[67]( [0-4]+)+",line):
                continue
            a,*rows=line.split()
            w=int(a[-1])
            b=matriz(rows)
            T=Tablero()
            T.a=b
            T.comprobar("A")
            assert all(v>=1 for (x,y),v in b.items() if not x*y)
            assert all(v<=2 for (x,y),v in b.items() if x==w-1 or y==11)
            res[w,hist(b)]=b
    for p in [(0,0,0,0),(1,2,0,0),(0,1,0,2),(0,0,0,4),(0,0,0,-4),(0,0,1,4)]:
        assert (6,p) in res
    print('Plantillas de reserva y franjas',len(res))
    return res

fig=piezas()

def dos_tres(n):
    assert n>=2
    return [2]*((n-3*(n%2))//2)+[3]*(n%2)

def plantilla(w,h,tipo):
    if tipo<=3:
        assert h%tipo==0
        return {(x,y):(h-1-y)%tipo for y in range(h) for x in range(w)}
    a={}
    if tipo==4:
        assert h==12
        b=0
        if w%2:
            assert w>=7
            b=7
            a.update(fig[7,(0,0,0,0)])
        a.update({(x,y):1-x%2+1-y%2 if not b else (1-(x-b)%2)+(1-y%2)
                  for x in range(b,w) for y in range(h)})
        assert hist(a)==(0,0,0,0)
        return a
    x=0
    for m in dos_tres(w):
        parts=dos_tres(h) if tipo==6 else [6//m]*(h//(6//m))
        y=0
        for n in parts:
            for i in range(m):
                for j in range(n):
                    a[x+i,y+j]=m-1-i+n-1-j if m*n<9 else (2-i%2 if j==0 else (2-i if j==2 else 1-i%2))
            y+=n
        x+=m
    if tipo==5:
        assert hist(a)==(0,w*h//6,0,0)
    return a

def armar(rng,modo,unir,cortes,delta):
    W=sum(cortes)+delta
    if modo=='A':
        G=cortes.count(1)
        e=int(delta+G==1)
        q=(delta+G-e)%2
        p=(delta+G-e-3*q)//2
        lista=[(2,True)]*p+[(3,True)]*q+[(c,False) for c in cortes if c>=2]
    else:
        G=e=p=q=0
        lista=[(1,True)]*delta+[(c,False) for c in cortes]
    altura=W
    pos=0
    grupos=[]
    tmp=[]
    for i,(c,vacio) in enumerate(lista):
        w=c+(i==0)*e
        h=c+(i==1)*e
        altura-=h
        dato=(pos,altura,w,h,vacio)
        pos+=w
        if c>=24:
            if tmp:
                if grupos: grupos[-1]+=tmp
                else: grupos.append(tmp)
                tmp=[]
            grupos.append([dato])
        else:
            tmp.append(dato)
            if sum(a[2] for a in tmp)-(e if tmp[0][0]==0 else 0)>=24:
                grupos.append(tmp)
                tmp=[]
    if tmp:
        grupos[-1]+=tmp
    assert altura==0 and pos==W
    if unir and sum(z[2] for z in grupos[0])<6:
        grupos[0:2]=[grupos[0]+grupos[1]]
    R=24
    U=next(x for x in range(R,R+61,12) if not any(1<=abs(g[0][0]-x)<=5 for g in grupos))
    t=Tablero()
    fijos=6 if modo=='A' else 1
    bloques=[]
    def banda(x,y,w):
        if w<6:
            lista=[w]
        else:
            p=w%2
            a,b=divmod(w-7*p,6)
            lista=[7]*p+[6]*a+[2]*(b//2)
        for c in lista:
            bloques.append((x,y,c,12,False))
            x+=c
    for g in grupos:
        for i,(x,y,w,h,vacio) in enumerate(g):
            for _,y2,_,h2,_ in g[i+(not vacio):]:
                t.bloque(x,y2,w,h2,fijos,aparte=True)
        x=g[0][0]
        v=g[-1][1]
        w=sum(z[2] for z in g)
        if not v: continue
        y=0
        if x<U:
            y=R
            if x+w>U:
                for a in range(0,R,12):
                    banda(U,a,x+w-U)
        assert v-y>=24
        while v-y>=18:
            banda(x,y,w)
            y+=12
        while w>=12 and not (modo=='A' and w==13):
            bloques.append((x,y,12,v-y,True))
            w-=12
            x+=12
        if w:
            t.bloque(x,y,w,v-y,fijos,aparte=True)
    tipos=sorted(rng.randint(1,5 if modo=='A' else 4) for _ in bloques)
    if rng.randrange(3)==0:tipos=[3]*len(tipos)
    for a,(x,y,w,h,trans) in zip(tipos,bloques):
        if w in (1,3,5):a=min(3,a)
        t.bloque(x,y,w,h,a,trans)
    for x,y in product(range(0,U,12),range(0,R,12)):
        if modo=='A' and (x==U-12 or y==R-12):
            t.bloque(x,y,12,12,4)
        else:
            n=12 if modo=='A' else rng.choice([8,10])
            for i,j in product(range(12),repeat=2):
                t.poner(x+i,y+j,fig[n].get((i,j),0))
    H=W*(W+1)//2-sum(c*(c+1)//2 for c in cortes)
    assert len(t.a)==H+G+p+3*q
    return len(t.a),t.comprobar(modo)

def tableros():
    r=Random(20261229)
    for modo,unir in [('A',False),('A',True),('B',False)]:
        cnt=n=c=0
        for i in range(32):
            d=i%6
            cortes=[r.randrange(24,55) for j in range(5)]
            if i>=12:
                cortes+=[r.randrange(1,24) for j in range(i%7)]
            a,b=armar(r,modo,unir,sorted(cortes),d)
            cnt+=1
            n+=a
            c+=b
        print(modo,'unir',unir,'tableros',cnt,'celdas',n,'cambios',c)
tableros()

def identidades():
    total=0
    for d,g,k,s,V,L,X,Z,t in product(range(5),range(4),range(3),range(3),range(2),range(2),range(-1,3),range(2),range(2)):
        F=X+s+L
        C=2*k+s+V+d
        J=C+L+V+Z-t
        H2=F+J+2*(J+C+k)
        e=int(d+g==1)
        q=(d+g-e)%2
        p=(d+g-e-3*q)//2
        kp=k+p+2*q
        A2=H2+2*(g+p+3*q)
        assert A2==12*kp+X+4*L+6*s+8*V+3*(Z-t-g-q)+5*e
        assert 4*(F+J)-A2+4*kp==3*X+4*L+2*s+Z-t-g-q-e
        total+=1
    print('Identidades de área y xi',total)

def capacidad():
    total=0
    for D in [10**i+j for i in range(5,76) for j in [0,1,100,31415]]:
        N=isqrt(10**4*D-1)+1
        for u in range(N,N+6):
            a=(N-1)*(u-1)
            b=N*u
            assert 9000*D<=a<=20000*D
            assert 10000*D<=b<=20000*D
            assert 144*b<=3*10**6*D
            assert 144*(b-a)<=100*D
            assert 6*2*10**6*D-10*D-4 >= 144*b+D
            assert (D+1000+25)*104+4*(24*a+50*D)+26*(10*D+4050)<=104*a
            n=(b-D)//8
            assert n>=1200*D and 3*n-144*D>=3000*D and n>=1224+6*D
            total+=1
    print('Capacidades de reserva',total)

identidades()
capacidad()
