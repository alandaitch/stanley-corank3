"""Control auxiliar independiente. Python 3.10+ con aserciones activas."""
from collections import Counter

def area(a,l):
    b=2*(a-1)
    w=(1+(l-b)//a)*a
    h=l+2-a
    M={(x,y) for x in range(w) for y in range(h)
       if (x+1)%a==0 and (h-1-y)%a==0 and x+y>=l}
    used=set()
    for x,y in M:
        for dx in range(a):
            for dy in range(a-dx):
                p=(x-dx,y-dy)
                assert p not in used and min(p)>=0
                used.add(p)
    high=Counter()
    for i in range(w):
        for j in range(h):
            d=min(x+y-i-j for x,y in M if x>=i and y>=j)
            # Las dos primeras cotas admiten incluso todos los destinos
            # de las dos regiones extremas, con independencia mutua.
            right=w+a-1-i+max(0,a-1-j)
            top=h+a-1-j
            outer=min(h+l-i,h+l-j)
            assert d==min(d,right,top,outer)
            if d>b:
                high[d]+=1
    assert high==Counter({k:l+1-k for k in range(b+1,l+1)})
    return w*h,len(M),sum(high.values())

if __name__=='__main__':
    assert __debug__
    data=[area(a,l) for a in range(2,19) for l in range(2*a-1,8*a-1)]
    print("Casos",len(data))
    print("Celdas, marcas, celdas altas",tuple(map(sum,zip(*data))))
