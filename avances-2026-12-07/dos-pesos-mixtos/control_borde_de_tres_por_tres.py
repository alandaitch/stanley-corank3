"""Certificado finito para BORDE_DE_TRES_POR_TRES.md. Python 3.10+ sin -O."""
from pathlib import Path
from collections import Counter


def verify(name,w,h,rows,cut=None):
    assert len(rows)==h
    ages={}
    for y in reversed(range(h)):
        width=w if cut is None else w-cut*(y//cut)
        assert 0<=rows[y]<2**width
        for x in reversed(range(width)):
            d=0 if rows[y]>>x&1 else 1+min(
                ages.get((x+1,y),999),ages.get((x,y+1),999))
            assert d<=6
            if not x or not y:
                assert d>=2
            if cut is None and (x==w-1 or y==h-1):
                assert d<=3
            ages[x,y]=d
    H=Counter(ages.values())
    a=H[0]
    A=2*a-H[1]
    B=3*a-H[2]
    quantities=(A,B,H[5],H[6])
    defects={'P5':(0,0,1,0),'P6':(0,0,2,1),'D1':(1,2,0,0),
             'D2':(0,1,0,0),'D4':(4,7,0,0)}
    changes={'M0':(1,0),'M3':(0,1),'A':(517,-1244),'B':(-242,532)}
    assert quantities==defects.get(name,(0,0,0,0))
    if name in changes:
        assert w*h%9==0
        neutral=w*h//9
        assert (a-neutral,H[3]-2*neutral)==changes[name]
    if name in changes or name in defects:
        print(name,'histograma',tuple(H[i] for i in range(7)))
    return len(ages),a


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    periods={(4,3),(5,5),(7,3),(8,3),(10,3),(11,2)}
    catalog={f'R{w}x{h}':(w,h,None) for w in range(12,24) for h in range(12,w+1)}
    for c,k in periods:
        catalog[f'T{c}x{k}']=(c*(k-1),c*(k-1),c)
    for n,side in [('D1',13),('D2',13),('D4',14),('P5',13),('P6',13),
                   ('M0',18),('M3',15),('A',144),('B',144)]:
        catalog[n]=(side,side,None)
    path=Path(__file__).with_name('piezas_borde_de_tres_por_tres.txt')
    count,cells,marks=0,0,0
    for line in path.read_text().splitlines():
        key,w,h,*data=line.split()
        w0,h0,cut=catalog.pop(key)
        assert (int(w),int(h))==(w0,h0)
        size,m=verify(key,w0,h0,[int(row,16) for row in data],cut)
        count+=1
        cells+=size
        marks+=m
    assert not catalog
    print('Piezas',count,'celdas',cells,'marcas',marks)


if __name__=='__main__':
    main()
