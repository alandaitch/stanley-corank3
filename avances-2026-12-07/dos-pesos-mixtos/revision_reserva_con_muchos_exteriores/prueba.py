"""Control independiente RMEX1. Recorte y comparación por celdas."""
from collections import Counter
from itertools import product

def productq(p,q):
    return Counter(i+j for i in range(p) for j in range(q))

def split(h,x):
    a,b=divmod(h,x)
    assert a>=b
    return (a-b)*[x]+b*[x+1]

def recorte(u,c):
    d=c-u; p=2*c-u; W=2*u+c
    b=4*u*u+2*c+13
    H=b+u
    top=4*u*u+2*c+7
    L=H+top
    marks={(u,u),(2*u,c),(W,u),(W,H),(u,H+c),(2*u,H+c),(W,H+u)}
    def fill(x,w,y,limit):
        t=w-u
        step=2*u-t if t else u
        for n in split(limit-y,step):
            if t:
                marks.add((x+u,y+u))
            y+=n
            marks.add((x+w,y))
        assert y==limit
    fill(0,2*u-d,c,H)
    fill(0,u,H+c,L);fill(u,u,H+c,L);fill(2*u,c,H+u,L)
    q=Counter(); R=Counter()
    allmarks=marks|{(x,y+L) for x,y in marks}
    INF=10**9
    row=[INF]*(W+2)
    for y in range(2*L,0,-1):
        for x in range(W,0,-1):
            row[x]=0 if (x,y) in allmarks else 1+min(row[x],row[x+1])
            age=row[x]
            if y>L:continue
            q[age]+=1
            if x>2*u-d and u<y<=H and (x>2*u or y>c):
                assert age==W+H-x-y
                R[age]+=1
            else:
                assert age<=c+u-2
    assert max(q)==c+b-2 and q[0]==len(marks)
    assert all(q[j]==(j+1)*q[0] for j in range(u))
    f=productq(c,b)
    correction=productq(d,d)
    sub=productq(u,b)
    for j in range(c+b):
        assert R[j]+correction[j-u]==2*f[j]-sub[j]
    return sum(q.values())

total=[recorte(u,c) for u in range(2,15) for c in range(u+1,2*u)]
print("Recortes",len(total),"celdas de la copia inferior",sum(total))
n=0
for c in range(2,18):
    for u in range(1,1+c//2):
        for b in (c+1,2*c,c*c+8):
            assert productq(c,b)+productq(c-u,u)==productq(u,b)+productq(c-u,b+u)
            n+=1
print("Productos sin recorte",n)
k=0
for a in range(1,18):
    for j in range(max(1,2*a-(a==1)),4*a+23):
        t=j-a+2
        copy=productq(a,t)
        assert max(copy)==j and copy[j]==1
        assert max(productq(a,a))<j
        if a>1:
            assert max(productq(a,a+1))<j
            assert sum(split(a*(a+t)-t,a))+t==a*(a+t)
        k+=1
print("Edades superiores",k)
