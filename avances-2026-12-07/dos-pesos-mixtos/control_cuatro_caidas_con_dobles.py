"""Ejemplos de CUATRO_CAIDAS_CON_DOBLES.md. Python 3.10+ sin -O."""
from collections import Counter
from math import comb

PIECES = [
    '10 21', '210 101 212', '210 321', '100 211', '10',
    '210210 101101 211012 210110 101101 212212 210210 101101 212212 210210 101101 212212',
    '210210 101101 211012 210110 101101 211012 210110 101101 212212 210210 101101 212212',
    '210210 101101 211012 210110 101101 211012 210110 101101 211012 210110 101101 212212',
    '210210 101101 211012 210110 101101 211012 210110 101221 211032 210110 101101 212212',
    '210210 101101 211012 210110 101101 211012 210110 321101 432212 210210 101101 212212',
    '210210 101101 211012 210110 101101 211012 210110 101210 211021 210110 101101 212212',
    '10210 21101 21012 32110 43221',
    '210210 101101 211012 322110 432101 543212',
    '102101010 211012121 102110210 213221101 104321012 215432110 210543221 101101010 212212121',
]
tiles = [list(zip(*(tuple(map(int,row)) for row in reversed(p.split())))) for p in PIECES]


def inspect():
    for index,tab in enumerate(tiles):
        width, height = len(tab),len(tab[0])
        zeros = [(x,y) for x,row in enumerate(tab) for y,d in enumerate(row) if d==0]
        for x,row in enumerate(tab):
            for y,d in enumerate(row):
                assert d == min(a-x+b-y for a,b in zeros if a>=x and b>=y)
                if index!=4 and (x*y==0):
                    assert d>=1
                if x==width-1 or y==height-1:
                    assert d<=2
        h=Counter(v for c in tab for v in c)
        print("Pieza",index,"edades",tuple(h[j] for j in range(max(h)+1)),"déficit",2*h[0]-h[1])


def geometry(mode,d):
    """d dobles. Todas las parejas son líneas salvo las ternas indicadas."""
    if mode=='A':
        # Tres emparejamientos distintos de la factorización circular.
        used=set()
        for a in range(3):
            edges=[(a,d-1)]+[((a+x)%(d-1),(a-x)%(d-1)) for x in range(1,d//2)]
            assert len(set().union(*map(set,edges)))==d
            for edge in edges:
                assert tuple(sorted(edge)) not in used
                used.add(tuple(sorted(edge)))
        lines={4:comb(d,2)-len(used),6:3,7:len(used)}
        F={2:d*(d-2),3:3*(d//2+1)}
        n=2*d+9
    elif mode=='I':
        lines={4:comb(d,2),5:2*d,6:1,7:d,8:2}
        F={2:d*(d+1),3:2*(d+1),5:d+1}
        n=2*d+11
    else:
        # Dos unitarios y una recta con tres dobles.
        lines={4:comb(d,2)-3,6:3,7:d,3:2*d,2:1}
        F={2:d*(d+1)-3,5:d+1,1:2*(d+1)}
        n=2*d+7
    numer=[0]*(n+1)
    numer[0]=1
    for mass,num in lines.items():
        numer[n-mass]-=num
    for mass,num in F.items():
        numer[n-mass]+=num
    numer[n]=-sum(numer)
    h=numer[:]
    for _ in range(3):
        for j in range(1,n+1):
            h[j]+=h[j-1]
    assert not any(h[-3:])
    h=h[:-3]
    assert h[-6]<=h[-5]>h[-4]
    z=[h[-1]]+[h[-1-j]-h[-j] for j in range(1,5)]+[0]
    if mode=='A':
        z[5]=3*d//2
        z[4]+=3*d//2+2
        z[3]+=d+1
        z[2]+=d//2
    return h,z


def example(mode,d):
    h,z=geometry(mode,d)
    W=len(h)-4
    if mode=='A':
        heights=[W-4*(x//4) for x in range(2*d)]+[3]*3
    elif mode=='I':
        heights=[W-1-2*(x//2) for x in range(2*d)]+[3]*3
    else:
        heights=[W-1,W-1,W-2]+[W-4-2*(x//2) for x in range(2*d-2)]
    assert sum(heights)==sum(z)
    board=[bytearray([9])*height for height in heights]

    def fill(x,y,p,swap=False):
        tile=tiles[p]
        if swap:
            tile=list(zip(*tile))
        for i,row in enumerate(tile):
            board[x+i][y:y+len(row)]=bytes(row)

    def counts(check=False):
        freq=Counter()
        for x,col in enumerate(board):
            assert len(col)==heights[x]
            freq.update(col)
            if check:
                right=board[x+1] if x+1<len(board) else ()
                for y,v in enumerate(col):
                    if v:
                        a=right[y] if y<len(right) else 10
                        b=col[y+1] if y+1<len(col) else 10
                        assert v==1+min(a,b)
        assert not freq[9]
        return freq

    if mode=='A':
        for x in range(0,W,3):
            fill(x,0,1)
        for x in range(0,2*d,2):
            for y in range(3,heights[x],2):
                fill(x,y,0)
        left,bottom,a,b=0,3,d,d
    elif mode=='I':
        for x in range(0,2*d,2):
            for y in range(0,heights[x],2):
                fill(x,y,0)
        fill(2*d,0,1)
        left,bottom,a,b=0,0,d,d
    else:
        D=d-1
        for y in range(0,2*D,3):
            fill(0,y,1)
        for x in range(3):
            col=board[x]
            for y in range(2*D,len(col)):
                col[y]=0
            col[2*D-1]=min(1,col[2*D-1])
        for x in range(3,W-2,2):
            fill(x,0,3,True)
            for y in range(3,heights[x],2):
                fill(x,y,0)
        fill(W-2,0,4)
        left,bottom,a,b=3,3,D,D-12

    assert a%12==b%12==0
    slots=[]
    X=z[5]
    for x in range(left,left+a,12):
        for y in range(bottom,bottom+b,12):
            if X:
                assert X%2==0
                fill(x,y,13)
                for i in range(4):
                    fill(x+3*i,y+9,1)
                for i in range(3):
                    fill(x+9,y+3*i,1)
                X-=2
            else:
                for offset in (0,6):
                    fill(x+offset,y,6)
                    slots.append((x+offset,y))
    assert not X
    freq=counts()

    def replace(p,count):
        assert 0<=count<=len(slots),(p,count,len(slots))
        for _ in range(count):
            x,y=slots.pop()
            fill(x,y,p)
            for v in PIECES[p].replace(' ',''):
                freq[int(v)]+=1
            for v in PIECES[6].replace(' ',''):
                freq[int(v)]-=1

    replace(9,z[4]-freq[4])
    replace(8,z[3]-freq[3])
    replace(10,2*z[0]-z[1]-(2*freq[0]-freq[1]))
    replace(7 if freq[0]<z[0] else 5,abs(z[0]-freq[0]))
    assert counts(True)==Counter(dict(enumerate(z)))
    # Todas las alturas del ideal, por diferencias de extremos.
    r=len(h)-1
    delta=[0]*(r+2)
    for x,row in enumerate(board):
        for y,v in enumerate(row):
            assert x+y<=r-v
            delta[x+y]+=1
            delta[r+1-v]-=1
    for j in range(r+1):
        delta[j+1]+=delta[j]
    assert delta==h+[0]
    print(mode,d,"dobles, celdas",sum(z),"histograma",z,"grados",len(h))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    inspect()
    example('A',720)
    example('I',720)
    example('II',721)
