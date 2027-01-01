"""Comprobaciones auxiliares de Dos diagonales sin triples. Python 3, sin -O."""
from collections import Counter
import sys
from itertools import product
from pathlib import Path
from random import Random

def validate(words,compatible=True):
    a={(x,y):int(v) for y,row in enumerate(words[::-1]) for x,v in enumerate(row)}
    w,h=len(words[0]),len(words)
    assert len(a)==w*h
    for (x,y),v in a.items():
        if v:
            assert v==1+min(a.get((x+1,y),9),a.get((x,y+1),9))
        if compatible:
            if x*y==0: assert v
            if x+1==w or y+1==h: assert v<=2
    t,j,c,k,g=counts(a)
    return 2*t-j,2*j-len(a)+2*k,k,g

def counts(a):
    cnt=Counter(a.values())
    assert set(cnt)<=set(range(5))
    return tuple(cnt[i] for i in range(5))

def data():
    s=Path(__file__).with_name("DOS_DIAGONALES_SIN_TRIPLES.md").read_text()
    u=s.split("~~~text\n")[1].split("\n~~~")[0].splitlines()
    tab={}
    for line in u:
        v,*rows=line.split()
        assert validate(rows)==(0,int(v),0,0) and len(rows)==12
        tab[int(v),len(rows[0])]=rows
    assert len(tab)==4
    assert validate(["100","211"])==(1,0,0,0)
    assert validate(["210","321","432"])==(0,-1,2,1)
    dd_path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("DOS_DIAGONALES_Y_EDAD_CUATRO.md")
    dd=dd_path.read_text()
    for line in dd.splitlines():
        if not line or not all(v.isdigit() for v in line.split()[0].split("x")): continue
        key,*rows=line.split()
        if 'x' not in key: continue
        h,w=map(int,key.split("x"))
        f,psi,k,g=validate(rows)
        assert f==0
        tab[h,w,psi,k,g]=rows
    for a in range(6,12):
        n=max(i for i in range(1,a//3+1) if (a-3*i)%2==0)
        assert 12*a<=21*4*n and 4*n<=12
        assert 12*a<=21*(4 if a<8 else 8)
        for v in (-4,0,4):
            assert (12,6+a%2,v,0,0) in tab
        possible={0}
        for _ in range((a-3*(a%2))//2):
            possible={p+b for p in possible for b in [0,2,4]}
        if a%2: possible|={p+6 for p in possible}
        assert possible==set(range(0,2*a+1,2))
    costs=[144,196,136,174,276,270,204,258,280,276,272,310]
    for x in range(6,18):
        assert max(x*y+21*abs(corner_psi(x,y,tab)) for y in range(6,18))==costs[x-6]<=28*x
    print("Opciones y márgenes para 6 anchos, costes de 144 esquinas")
    return tab

def corner_psi(x,y,tab):
    if 12 in (x,y) or x%2==y%2==0: return 0
    coeff={k[:2]:k[2] for k in tab if len(k)==5 and max(k[:2])<=9}
    return sum(coeff[tuple(sorted((i,j)))] for i in split[x] for j in split[y] if i%2 or j%2)

split={n:([n] if n<10 else [(n-8 if n>=13 else 5),8 if n>=13 else n-5])
       for n in range(6,18)}
split[12]=[6,6]
tab=data()

def width(n):
    return [6]*(n//6-1)+[6+n%6]

def band(z,l):
    # Los grupos de seis van tras un grupo ordinario.
    fixed={}
    free={}
    triangles=set()
    height=z
    left=0
    def add(x,y,p,sealed):
        a=free if sealed else fixed
        for j,r in enumerate(p[::-1]):
            for i,v in enumerate(r):
                key=(x+i,y+j)
                assert key not in fixed and key not in free
                a[key]=int(v)
    def tile(x,y,w,h,seal=False):
        # Dividir las esquinas en piezas pequeñas. Los bloques libres usan cuatros.
        if seal:
            assert h==12 and 6<=w<=11
            b=6+w%2
            add(x,y,tab[12,b,0,2,1],True)
            if w>b: tile(x+b,y,w-b,h,False)
        elif w%2==h%2==0:
            add(x,y,["10"*(w//2),"21"*(w//2)]*(h//2),False)
        elif min(w,h)>=5 and max(w,h)<=9:
            a,b=sorted((w,h))
            p=next(v for k,v in tab.items() if len(k)==5 and k[:2]==(a,b))
            if a!=h:
                p=[''.join(c) for c in zip(*p[::-1])][::-1]
            add(x,y,p,False)
        else:
            x0=x
            for i in split[w]:
                y0=y
                for j in split[h]:
                    tile(x0,y0,i,j)
                    y0+=j
                x0+=i
    def triangle(x,y,r):
        if r<=1:return
        p=[]
        for t in range(r-1):
            for s in range(r-1-t):
                ismark=t+s==r-2 or r==6 and t==s==1 or r==5 and t==s==0
                triangles.add((x+s,y+t))
                fixed[x+s,y+t]=0 if ismark else None
    lengths=[l,6+z%6]+[6]*(z//6-1)
    for a in lengths:
        if left:
            height-=a
            r=a-6
            triangle(left,height+r,6)
            triangle(left+6,height,r)
            if r==1: add(left,height,["101010"],False)
            if r>=2:
                p=left
                if r%2:
                    add(p,height,["210210","101101","212212"],False)
                if r!=3:
                    tile(p,height+3*(r%2),6,r-3*(r%2))
        if height:
            y=0
            while height-y>=18:
                x=left
                for t in width(a):
                    tile(x,y,t,12,True)
                    x+=t
                y+=12
            x=left
            while left+a-x>=18:
                tile(x,y,12,height-y)
                x+=12
            tile(x,y,left+a-x,height-y)
        left+=a
    A={**free,**fixed}
    assert len(A)==l*z+z*(z-1)//2
    changed=0
    for x,y in sorted(A,reverse=True):
        if A[x,y]==0: continue
        n=1+min(A.get((x+1,y),9),A.get((x,y+1),9))
        if (x,y) not in triangles and n!=A[x,y]:
            assert (x,y) in fixed and n==1 and A[x,y]==2
            changed+=1
        A[x,y]=n
        if (x,y) in fixed: assert n<=2
    assert changed<=2*(z//6)+8
    return len(A),changed

cells=changes=tests=0
for z,l in product(range(6,52),[6,12,13,17,23,24,42]):
    n,t=band(z,l)
    cells+=n
    changes+=t
    tests+=1
print("Franjas de unos",tests,"celdas",cells,"cambios fuera de los triángulos",changes)

rng=Random(29)
count=0
for ix in range(100000):
    K=rng.randint(256,3000)
    W=K+rng.randint(0,3000)
    F=rng.randint((K+3)//4,W+K-1)
    g=rng.randint(0,K)
    d=rng.randint(0,K-g)
    k=rng.randint(1,K+F+1)
    if k<g-1-d or 4*F<3*(g+d)-6 or k+d>F+K+1: continue
    G=min(g,(2*k+d-1)//3)
    if g-G==1 and G>0:G-=1
    j=g-G
    eps=int(d+G==1)
    q=(d+G-eps)%2
    p=(d+G-eps-3*q)//2
    P=k+p+2*q-2*G
    assert P>=0 and 3*j<=g+d+8 and F>=j+31
    assert 21*G+6*(P+F)<=42*W+9
    assert 118*W+2015<=W*K//2
    count+=1
print("Ensayos aritméticos",count)
