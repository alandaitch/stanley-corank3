"""Control independiente de transferencias en cuadrados finitos."""
from collections import Counter


def blocks(a):
    points=[(a-1,a-1),(a-1,3*a-2),(a-1,4*a-2),(a,2*a-2),
            (2*a-1,3*a-1),(2*a,a-1),(2*a,2*a-1),(2*a,4*a-2)]
    q=Counter(min(i+j-x-y for i,j in points if i>=x and j>=y)
              for x in range(2*a+1) for y in range(4*a-1))
    assert max(q)<=2*a-2
    assert all(q[j]==8*(j+1) for j in range(a))
    m1=2*a*a-(a+1)*(2*a-1)
    m2=8*a*a-sum(q.values())
    assert m2-2*m1==-1


def profile(a,d,eps):
    u=a*(a+1)
    v=a*(a+d)
    h=2*a-d
    left=-u
    right=v+5*a
    marks=set()
    def line(first,after,y,r):
        for x in range(first+a-1,after,a+r):
            marks.add((x,y+a-1))
            if r:
                marks.add((x+r,y+2*a-r-1))
    line(-u,0,0,1)
    line(0,v,1-h-eps,d)
    for i in range(6):
        line(-u,0,-(i+1)*a,0)
        line(-u,0,2*a-1+i*a,0)
    for i in range(-6,6):
        line(v,right,1+i*a,0)
        line(0,v,(1+i*a if i*a>=-eps else 1-h+i*a),0)
    def interval(x):
        if x<0:
            return range(-6*a,8*a-1)
        if x<v:
            return range(1-h-6*a,1+6*a)
        return range(1-6*a,1+6*a)
    last={}
    hist=Counter()
    row={}
    for x in range(right-1,left-1,-1):
        best={}
        closest=999*a
        for y in reversed(interval(x)):
            if (x,y) in marks:
                closest=x+y
            best[y]=min(closest,last.get(y,999*a))
            j=best[y]-x-y
            assert 0<=j<=2*a-2
            hist[j]+=1
            if x<0 and 0<=y<2*a-1:
                row[x,y]=j
        last=best
    assert all(hist[j]==(j+1)*len(marks) for j in range(a))
    return hist,row


if __name__=='__main__':
    for a in range(2,61):
        blocks(a)
    count=cells=0
    for a in range(3,18):
        for d in range(1,a-1):
            p,x=profile(a,d,0)
            q,y=profile(a,d,a)
            assert p-q==Counter([a+d]) and q-p==Counter([a])
            assert {i for i in x if x[i]!=y[i]}=={(-1,0)}
            count+=1
            cells+=sum(p.values())+sum(q.values())
    print("Bloques de ocho marcas",59)
    print("Comparaciones",count,"celdas de ambas opciones",cells)
