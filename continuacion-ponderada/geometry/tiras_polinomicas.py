"""Paletas enteras de altura uniforme sobre espacios lineales cíclicos grandes."""
from collections import Counter
from itertools import combinations
from math import comb

def prueba(n,t):
    # Dos capas transversales completas. En cada otra capa, traslaciones de una base Sidon.
    widths=[t-1-j%(t-3) for j in range(t-2)];freq=Counter(widths)
    assert max(widths)<=t-1
    for l in freq:
        base=[1<<i for i in range(l)]
        diffs={(a-b)%n for a in base for b in base if a!=b}
        assert len(diffs)==l*(l-1)
    short={l:n*times for l,times in freq.items()}
    A=t*t*comb(n,2)-2*comb(n,2);e2=A-sum(comb(l,2)*count for l,count in short.items());assert e2>=0
    W=n*t;assert 2*(n-2)+sum((l-2)*num for l,num in short.items() if l>=4)>W-t-1
    assert 1+t*(n-2)>2*n-t+1 and 2*n-t+1+t<W-n
    m=2*t;batch=4*m**3;h=batch+m;b=comb(m,2)
    intervals=[]
    # Las dos máximas ocupan D_(n−2) y su translación por (n−1,0).
    for bottom in range(0,W,h):
        top=bottom+h-1;width=max(0,(n-1-top//t)*t)
        banned=[] if bottom>n-2 else [(0,n-1-bottom),(n-1,2*n-2-bottom)]
        start=0
        for left,right in banned:
            if start<min(left,width):intervals.append(min(left,width)-start)
            start=max(start,right)
        if start<width:intervals.append(width-start)
    caps=[];target=Counter();demand=Counter()
    for l,count in short.items():
        rect=comb(l,2)-1;full,res=divmod(count,batch);caps.extend([rect]*full)
        # Un residuo por recta se acomoda en espacios de anchura l−1 apilados.
        cap=h//(l-1)
        caps.extend([l-1]*((res+cap-1)//cap))
        assert 4*rect*h<=batch*(4*comb(l,2)-3)
        for v in range(1,l-1):
            target[v]+=count*comb(l-v,2)
            # Cada franja comprometida tiene techo y extremo derecho marcados.
            per=sum(max(0,j-v)*(batch+3*j-2*l+1-v) for j in range(2,l))
            demand[v]+=full*per+res*comb(l-v,2)
    assert demand==target
    keep=0
    for interval in intervals:
        remain=interval
        while keep<len(caps) and caps[keep]<=remain:
            remain-=caps[keep];keep+=1
    assert keep==len(caps)
    assert sum(caps)*h<=A
    print('t',t,'puntos',W+1,'rectas cortas no ordinarias',sum(short.values()),'intervalos',len(intervals),
          'rectángulos',len(caps),'área',A+2*comb(n,2))
if __name__=='__main__':
    for g,n in ((5,49999),(7,80021),(11,220009),(15,600011)):prueba(n,g)
