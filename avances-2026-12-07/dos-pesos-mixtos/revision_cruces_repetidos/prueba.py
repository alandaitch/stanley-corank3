"""Control independiente de Cruces repetidos, §§2, 4–5."""
from collections import Counter
from itertools import product

def rect(d,x,y,w,h):
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in d
            d[x+i,y+j]=w+h-2-i-j

def ordinary(d,x,y,parts):
    for size in parts:
        rect(d,x,y,3,size)
        y+=size

def exposed(y,t,choice,Rkind,extra):
    # Se representan las seis columnas finales de cada H. La parte de
    # V de R situada arriba de ellas solo ocupa las tres últimas.
    d={}
    for q in range(t):
        rect(d,-6,3*q,3,3)
        if choice=="rows" and q:
            for b in range(3):
                rect(d,-3,3*q+b,3,1)
        else:
            rect(d,-3,3*q,3,3)
    # La V más próxima a la columna adicional es la última y empieza en x=0.
    for q in range(t):
        if not extra or y==1:
            order=[1]*y
        elif extra==1:
            order=[3]*(y//3)+[1]*(y%3)
        else:
            order=[2]*(y//2)+[1]*(y%2)
        ordinary(d,3*q,0,order)
    # Columna de 3t+1 y comprobación de su histograma.
    c=[3,2,1,0]+[2,1,0]*(t-1) if choice=="four" else [2,1,0]*t+[0]
    for i,z in enumerate(c):
        d[0,y+i]=z
    req=Counter([0,1,2]*t+[0])
    if choice=="four":
        req+=Counter([3])
        req.subtract([0])
    assert Counter(c)==req
    # Borde de R.
    Y=y+1
    if Rkind=="comp":
        if Y%3==1:
            ordinary(d,-3,3*t,[3]*(Y//3))
            rect(d,-3,3*t+Y-1,2,1)
            rect(d,-1,3*t+Y-1,1,1)
        else:
            assert Y%3==2
            for i in range(-3,0):
                rect(d,i,3*t,1,2)
            ordinary(d,-3,3*t+2,[3]*(Y//3))
    else:
        sh=int(choice=="rows")
        order=[1]*sh + [3]*((Y-sh)//3)+[1]*((Y-sh)%3)
        ordinary(d,-3,3*t,order)
    for (a,b),z in d.items():
        if z:
            assert z==1+min(d.get((a+1,b),99),d.get((a,b+1),99)),(y,t,choice,Rkind,extra,a,b,z)
    return len(d)

def attainable(a,b,c):
    w=(1<<(a+1))-1
    for _ in range(b):
        w|=w<<2
    for _ in range(c):
        w|=w<<3
    return w

checked=0
for G in range(86,123):
    n=G-1
    assert 2*(G//2-(G+5)//6)*2*(n-5)>=G*n
    for c in range(n//3+1):
        for b in range((n-3*c)//2+1):
            a=n-3*c-2*b
            d=b+3*c
            if d*2<n:
                assert a>3*c
                bits=attainable(a-1,b,c)
                assert all((bits>>z)&1 for z in range(0,n-1,2))
                checked+=1
            if b and d<=n-6:
                bits=attainable(a+1,b-1,c)
                assert all((bits>>z)&1 for z in range(0,n-1,2))
                checked+=1
print("Listas de cruce",checked)
cnt=Counter()
tot=0
for y,t,extra in product(range(1,48),range(2,11),range(3)):
    for choice in (("rows","four") if y%3==1 else ("normal",)):
        for kind in (("ordinary","comp") if (y+1)%3 and choice!="rows" else ("ordinary",)):
            tot+=exposed(y,t,choice,kind,extra)
            cnt[choice]+=1
print("Contactos",sorted(cnt.items()),"celdas",tot)
