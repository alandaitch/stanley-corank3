"""Comprobación independiente de los diagramas en L. Python 3.10+."""
from collections import Counter
from itertools import product


def block(a,u,h):
    w=a+u
    marks={(w-1,h-1)}
    if u:
        marks.add((a-1,a-1))
    d=Counter(min(i+j-x-y for i,j in marks if i>=x and j>=y)
              for x in range(w) for y in range(h))
    assert max(d)<=2*a-1
    assert all(d[j]==len(marks)*(j+1) for j in range(a))


def ceiling(t,b):
    return -((-t)//b)


def test(p,r,u,v,n):
    q=u+v
    s,t=p+v,r+u
    alpha,beta=p-u,r-v
    origins=[(i*p-j*alpha,j*r-i*beta) for i,j in product(range(n),repeat=2)]
    xmin,ymin=map(min,zip(*origins))
    parts={}
    for x,y in origins:
        for j in range(r):
            parts.setdefault(y+j,[]).append((x,x+(p if j<v else u)))
    # Barrido por ordenadas con las esquinas incorporadas a sus vecinos.
    P=n*(p+r)+29
    L,R=xmin-11,xmin-11+P
    for y in range(ymin-11,ymin-11+P):
        pieces=parts.get(y,[])[:]
        if y<0:
            pieces.append((L,p*min(n,ceiling(-y,beta))))
        elif y<n*r:
            pieces.append((L,-alpha*(y//r)))
        else:
            pieces.append((L,n*u))
        if y<n*v:
            pieces.append((n*p-alpha*max(0,1+(y-v-ymin)//r),R))
        else:
            pieces.append((n*u,R))
        k=ceiling(n*r-y,beta)
        if 1<=k<n:
            pieces.append((xmin+u+p*(k-1),n*u))
        x=L
        for first,after in sorted(pieces):
            assert x==first<after
            x=after
        assert x==R
    local=Counter(x+y for x in range(p) for y in range(r) if x<u or y<v)
    numerator=Counter([0,s,t])
    numerator.subtract([p,q,r])
    assert all(local[z]-2*local[z-1]+local[z-2]==numerator[z]
               for z in range(max(s,t)+1))
    # Basta comparar los posibles atajos en las dos esquinas máximas.
    for i,j in product(range(1-n,n),repeat=2):
        x,y=i*p-j*alpha,j*r-i*beta
        if x+y>0:
            assert (x>=p or y>=v) and (x>=u or y>=r)
    return n*n*sum(local.values())


if __name__=='__main__':
    blocks=0
    for a in range(2,25):
        for u in range(a):
            h=2*a-u if u else a
            block(a,u,h)
            block(a,u,h+1)
            blocks+=2
    print("Bloques de altura consecutiva",blocks)
    data=[test(p,r,u,v,n) for p,r in product(range(2,11),repeat=2)
          for u in range(1,p) for v in range(1,r) if p<r+u and r<p+v for n in (1,2,3,6)]
    print("Cuadrados",len(data),"celdas de diagramas",sum(data))
