"""Certificado de TIRAS_CON_SEIS_EXTERIORES.md. Python 3.10+, sin -O."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path


def det(matrix):
    if not matrix:
        return 1
    return sum((-1)**i * x * det(tuple(row[:i]+row[i+1:]
                                       for row in matrix[1:]))
               for i,x in enumerate(matrix[0]) if x)


def lattice(vectors):
    d=len(vectors[0])
    assert all(len(row)==d for row in vectors)
    # Índice por divisores determinantales.
    minors=gcd(*(det(L) for L in combinations(vectors,d)))
    assert minors==1
    # Si el cono fuese propio tendría una cara de dimensión d-1.
    for L in combinations(vectors,d-1):
        values=[det(L+(v,)) for v in vectors]
        assert not any(values) or min(values)<0<max(values)
    return d


def period(c,U,g,rows):
    width=sum(U)
    h=len(rows)
    a=min(c,*U)
    B=c+max(U)-2
    assert 2<=c<=5 and 1<=a<=2 and B<=4
    assert 1<=min(U) and a<=g<=max(U)
    assert h>0 and h%c==0
    offset=[i for k in U for i in reversed(range(k))]
    start=[x+c-1 for x in offset]
    count=Counter()
    row=start
    for y in reversed(range(h)):
        assert 0<=rows[y]<(1<<width)
        right=g-1+c-1-y%c
        below=[right]*width
        for x in reversed(range(width)):
            value=0 if rows[y]>>x&1 else 1+min(row[x],right)
            assert value<=B
            right=below[x]=value
            count[value]+=1
        row=below
    assert row==start
    v=[count[i] for i in range(B+1)]
    for x in offset:
        for j in range(c):
            v[x+j]-=h//c
    assert sum(v)==0
    assert all(v[j]==(j+1)*v[0] for j in range(a))
    return (v[0],*v[a:B])


def negative(rows):
    assert len(rows)==84
    ages={}
    for y in reversed(range(84)):
        assert 0<=rows[y]<2**18
        for x in reversed(range(18)):
            z=0 if rows[y]>>x&1 else 1+min(
                ages.get((x+1,y),99),ages.get((x,y+1),99))
            assert z<=4
            if x==0 or y==0:
                assert z>=2
            if x==17 or y==83:
                assert z<=3
            ages[x,y]=z
    q=Counter(ages.values())
    assert q[1]==2*q[0] and q[2]==3*q[0]
    m=18*84//9
    assert q[0]==m-1 and q[3]==2*m-2
    print("Pieza X",tuple(q[i] for i in range(5)))


def profiles(keys):
    covered=Counter()
    for c in range(2,6):
        for b in combinations_with_replacement(range(1,7-c),6):
            if min(c,*b)==3:
                assert (c,b)==(3,(3,)*6)
                continue
            assert any(r==c and min(c,*u)==min(c,*b) and max(u)==max(b)
                       and Counter(u+(g,))<=Counter(b)
                       for r,u,g in keys)
            covered[c]+=1
    print("Perfiles por peso de centro",sorted(covered.items()))
    print("Total de perfiles",sum(covered.values()))


def main():
    if not __debug__:
        raise RuntimeError("Se requieren aserciones activas.")
    book=defaultdict(list)
    path=Path(__file__).with_name("piezas_tiras_con_seis_exteriores.txt")
    lines=path.read_text().splitlines()
    mark,*hexes=lines[0].split()
    assert mark=='X'
    negative([int(x,16) for x in hexes])
    cells=0
    for line in lines[1:]:
        c,U,g,*hexes=line.split()
        key=(int(c),tuple(map(int,U)),int(g))
        rows=[int(x,16) for x in hexes]
        book[key].append(period(*key,rows))
        cells+=sum(key[1])*len(rows)
    print("Listas",len(book),"períodos",len(lines)-1,"celdas",cells)
    print("Listas por dimensión",sorted(Counter(lattice(v)
                                                 for v in book.values()).items()))
    profiles(book)


if __name__=='__main__':
    main()
