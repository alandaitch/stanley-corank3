"""Comprobación independiente por sombras y cinco geometrías en rango tres."""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import re


def shadow(pts):
    return pts|{(x-1,y) for x,y in pts if x}|{(x,y-1) for x,y in pts if y}


def marks(rows):
    return {(x,y) for y,row in enumerate(reversed(rows)) for x,v in enumerate(row) if v=='0'}


def piece(w,h,A,rows=None):
    grid=set(product(range(w),range(h)))
    # Una segunda ejecución marca incluso toda la primera franja externa.
    external={(w,y) for y in range(h)}|{(x,h) for x in range(w)}
    S=A
    U=A|external
    cnt=[]
    done=0
    for j in range(4):
        assert S==U&grid
        if rows:
            assert S=={(x,y) for x,y in grid if int(rows[h-y-1][x])<=j}
        cnt.append(len(S)-done)
        done=len(S)
        S=shadow(S)
        U=shadow(U)
    assert done==w*h
    T,J,C,k=cnt
    F=2*T-J
    M=J-2*C+k
    return k,C,M,T-C-M,F


def pieces():
    file='TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md'
    parents=Path(__file__).resolve().parents
    text=next(p.read_text() for a in parents for p in [a/file,a/'capas29'/file] if p.exists())
    tiles=[]
    data={}
    for line in text.splitlines():
        if re.match(r'^\| \d+ \| \d+ \| -\d+ \|',line):
            _,a,f,m,r,_=line.split('|')
            rows=r.split()
            k,C,M,S,F=piece(8,8,marks(rows),rows)
            assert (k,C,M,F)==(int(a),19,int(m),int(f))
            tiles.append(marks(rows))
            data[k]=M,F
    assert sorted(data)==list(range(13))
    # Mínimo coste por convolución, sin suponer la fórmula ni su receta.
    dp=[0]
    n=0
    for p in range(1,151):
        dp=[min(dp[x-i]+f for i,(m,f) in data.items() if 0<=x-i<len(dp))
            for x in range(12*p+1)]
        assert dp==[max(k%3,k-9*p) for k in range(12*p+1)]
        n+=len(dp)
    small=['1010 2121 0210 1321','1010 2121 3210 0321',
           '1010 2121 3210 0321 1210 0321','0010 1121 2210 3321 3210 0321']
    for j,r in enumerate(small,1):
        rows=r.split()
        assert piece(4,len(rows),marks(rows),rows)==(j,len(rows),0,0,j)
    assert piece(3,3,marks(['100','210','321']))==(1,2,0,1,3)
    A={(x,y) for x,y in product(range(1,6),range(1,12)) if (x-y)%3==0}
    A|={(x,y) for x,y in product(range(1,8,2),range(1,14,2)) if x>5 or y>11}
    assert piece(8,14,A)==(0,25,8,-4,0)
    for j in list(range(2,161))+[221,402,1001,2000]:
        rows=['1230']+['0123']*(j-1)+['1212','0101']
        A={(a,3-b) for a,v in enumerate(rows) for b,s in enumerate(v) if s=='0'}
        assert piece(j+2,4,A)==(j,j+2,0,0,j)
    print('Piezas de 8 por 8',len(data),'mínimos verificados',n,'franjas',163)
    return tiles,[marks(x.split()) for x in small]


def tri(i):
    return i*(i+1)//2 if i>0 else 0


def geom(u,b,groups,heights):
    # groups enumera las rectas de cardinal >=3 como (unitarios,dobles,multiplicidad).
    lines=Counter({(2,0):comb(u,2),(1,1):u*b,(0,2):comb(b,2)})
    for a,l,t in groups:
        lines[a,l]+=t
        lines[2,0]-=t*comb(a,2)
        lines[1,1]-=t*a*l
        lines[0,2]-=t*comb(l,2)
    assert min(lines.values())>=0
    n=u+2*b
    r=n-3
    F=sum(i*t for (i,l),t in lines.items())-u
    G=sum(l*t for (i,l),t in lines.items())-b

    def h(j):
        return tri(j+1)-sum(t*tri(j+1-n+i+2*l) for (i,l),t in lines.items())+F*tri(j+2-n)+G*tri(j+3-n)

    H,Y,Z,T=map(h,range(r-3,r+1))
    k,C,J=H-Y,Y-Z,Z-T
    M=J-2*C+k
    S=T-C-M
    assert h(r-4)<=H and k>0
    assert M==sum(t for (a,l),t in lines.items() if a+2*l==3)
    assert F==M+2*S+k and C>=2*k
    W=r-2
    K=len(heights)
    D=W+K
    assert H==sum(heights)
    q=sum(v//2 for v in heights[1::2])
    L=H-4*q
    assert L<=D and 8*(q-C)==F-k+3*M-2*L
    print('u,b,K',u,b,K,'H',H,'k,C,M,S',k,C,M,S)
    if u>=2*K+16:
        assert F-k+3*M>=2*D+32 and q>=C+4
        assert S>=(K+2)//2+6
        h0=(W-K)//2*2
        assert h0>=K+10 and K//4*(h0-2)>=k
        spentQ=spentC=0
        left=k
        while left:
            j=min(left,h0-2)
            spentC+=4 if j==1 else j+2
            spentQ+=4 if j==1 else j+2+j%2
            left-=j
        assert spentC<=C and C-spentC<=q-spentQ
        print('Sección 5, ocupación',spentQ)
        return
    if F<D:
        assert K>=104 and u>=224 and C>20*K*K
        # Elegimos una distribución de k en p piezas de capacidad nueve.
        p=(k+8)//9
        rest=k-9*(p-1)
        M0=sum(piece(8,8,x)[2] for x in [tiles[9],tiles[rest]])
        M0+=(p-2)*piece(8,8,tiles[9])[2]
        F0=rest%3
        M1,F1=M-M0,F-F0
        a=0
        for x in range(0,K,2):
            lo=heights[x+1] if x+1<K else 0
            hi=heights[x]
            a+=int(hi!=lo)*(hi%2+lo%2)
        assert 2*a<=K+2
        j=max(0,M1-F1+2*a+7)//8
        assert F1>=2*a+8 and 4*F1>=2*L+6*a+24
        assert 8*j<=M1 and (F1-M1)//2+4*j>=a
        assert 0<=C-19*p-25*j<=q-16*p-28*j
        assert p+j<=K*K//20<=K//8*((W-K)//14)
        print('Sección 6, p,j',p,j)
        return
    assert K>=104
    p=max((k+11)//12,(C-q+2)//3,(k-F+D+6)//9)
    E={(i,j) for i,v in enumerate(heights) for j in range(v)}
    used=set()
    A=set()

    def add(x,y,w,h,local):
        cell=set(product(range(x,x+w),range(y,y+h)))
        assert cell<=E and cell.isdisjoint(used)
        used.update(cell)
        A.update((x+i,y+j) for i,j in local)

    if C<19*p:
        left=k
        x=0
        spent=0
        while left:
            j=min(left,4)
            width=6 if j>=3 else 4
            add(x,0,width,4,{(b,a) for a,b in small[j-1]})
            x+=width
            spent+=width
            left-=j
    else:
        spent=19*p
        val=[min(9,max(k-9*i,0)) for i in range(p)]
        z=k-sum(val)
        for i in range(p):
            val[i]+=min(z,3)
            z=max(0,z-3)
        for v,(x,y) in zip(val,sorted((x,y) for x,y in E if x%8==7 and y%8==7)):
            add(x-7,y-7,8,8,tiles[v])
    for x,y in sorted((x,y) for x,y in E if x%2 and y%2 and (x,y) not in used)[:C-spent]:
        add(x-1,y-1,2,2,{(1,1)})
    assert shadow(used)==used
    free=E-used
    options=[]
    for j in range(3):
        color={(x,y) for x,y in free if (x+2*y)%3==j}
        options.append(color|(free-shadow(color)))
    A|=min(options,key=len)
    assert len(A)<=T<=len(A)+len(free-A)
    A.update(sorted(free-A)[:T-len(A)])
    for target in (T,Z,Y,H):
        assert len(A)==target
        if target!=H:
            A=shadow(A)
    assert A==E
    bydeg=Counter(map(sum,E))
    assert all(bydeg[j]==h(j)-h(j-1) for j in range(W))
    print('Sección 4, rama',('chica' if C<19*p else 'grande'),'marcas',T,'grados',r+1)


tiles,small=pieces()
# Cinco planos afines de orden cinco. Los cruces entre bloques son ordinarios.
geom(125,0,[(5,0,150)],list(range(120,0,-1)))
# Nueve rectas de veinte puntos, con todas las intersecciones distintas.
heights=[139-i*15 for i in range(1,9) for j in range(15)]+[19,18,17,16]
geom(144,0,[(20,0,9)],heights)
# Recta principal y único exterior unitario. Por cada pareja exterior de dobles
# se toma el unitario de índice suma de índices módulo z en la principal.
for i,l,z in [(80,4,8),(223,20000,52)]:
    B=i+2*l-5
    K=1+2*z
    geom(i+1,l+z,[(i,l,1),(1,2,comb(z,2))],list(range(B+K,B,-1)))
# Recta principal y 50 planos afines de orden tres en los dobles exteriores.
# 600 cortes de longitud uno y 301 libres antes de la principal.
i,l,z=223,200000,450
K=901
B=i+2*l-5
heights=[B+K-j-int(j%2==0 or j>=602) for j in range(K)]
geom(i+1,l+z,[(i,l,1),(0,3,600)],heights)
