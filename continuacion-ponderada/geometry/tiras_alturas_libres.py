"""Barrido polinómico de franjas individuales en diseños cíclicos con dos transversales."""
from collections import Counter,defaultdict
from math import comb

def revisar(n,t):
    m=2*t;N=4*m
    geom=Counter(t-1-j%(t-3) for j in range(t-2))
    items=defaultdict(Counter)
    total=n*t;area=t*t*comb(n,2)-2*comb(n,2)
    demanded=Counter();actual=Counter()
    for l,nlayers in geom.items():
        # Cada capa realiza las n traslaciones con diferencias dirigidas distintas.
        p=[1<<j for j in range(l)]
        assert len({(a-b)%n for a in p for b in p if a!=b})==l*(l-1)
        multiplicity=n*nlayers;full,ex=divmod(multiplicity,N)
        for j in range(2,l):
            h=N+3*j-2*l+1;items[j][h]+=full
            for v in range(1,j):actual[v]+=full*(j-v)*(h-v)
        items[l-1][l-1]+=ex
        for v in range(1,l-1):
            demanded[v]+=multiplicity*comb(l-v,2);actual[v]+=ex*comb(l-v,2)
    assert actual==demanded
    use_area=sum(w*h*number for w,by_h in items.items() for h,number in by_h.items())
    assert use_area<=area
    x=0;stripes=0;rects=0
    for width,stock in sorted(items.items()):
        heights=[(h,num) for h,num in sorted(stock.items()) if num]
        index=0
        while index<len(heights):
            # Sólo cuentan las filas totalmente presentes en esta franja de anchura width.
            ceiling=t*(n-1-(x+width-1)//t)
            bottom=0
            for loc in (0,n-1):
                left=max(x,loc)
                if left<x+width and left<loc+n-1:bottom=max(bottom,n-1-(left-loc))
            assert ceiling>0
            y=bottom
            while index<len(heights):
                h,num=heights[index];place=min(num,max(0,ceiling-y)//h)
                y+=h*place;rects+=place;num-=place
                if num:heights[index]=(h,num);break
                index+=1
            x+=width;stripes+=1
            assert x<=total
    print('t',t,'puntos',total+1,'rectángulos',rects,'franjas',stripes,'área cubierta por franjas',use_area)
if __name__=='__main__':
    for g,n in ((5,49999),(7,80021),(11,220009),(15,600011)):revisar(n,g)
