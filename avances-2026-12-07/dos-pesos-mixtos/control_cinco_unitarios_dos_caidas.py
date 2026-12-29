"""Verificaciones auxiliares del caso de cinco unitarios. Python 3.12."""
from collections import Counter
from itertools import combinations
from platform import python_version
from control_dos_caidas_unitarios import completar, perfil, sombra

TRIANGLE={(i,j) for i in range(12) for j in range(12-i)}
MARKS={(0,11),(1,1),(1,3),(1,6),(1,8),(1,10),(2,4),(2,9),(3,1),(3,6),
       (3,8),(4,2),(4,4),(4,7),(5,6),(6,1),(6,3),(6,5),(7,4),(8,1),(8,3),
       (9,2),(10,1),(11,0)}

def shift(points,x,y):
    return {(i+x,j+y) for i,j in points}

def four(d,z):
    # Cuatro unitarios en A, el quinto es 4. Emparejamientos cíclicos
    # sobre z exteriores, con comodín si la cantidad es par.
    ext=list(range(5,5+z))
    inside=list(range(5+z,5+d))
    lines=[list(range(4))+inside]
    cycle=z+int(z%2==0)
    for i in range(4):
        lines.append([i,4,ext[i]])
        for m in range(1,cycle//2+1):
            u,v=(i+m)%cycle,(i-m)%cycle
            if max(u,v)<z:lines.append([i,ext[u],ext[v]])
    for j in range(3 if z%2 else 5):
        lines.append([4,ext[4+j],inside[j]])
    return lines

def small(d,m,l):
    # m ternas de unitarios, cada recta por dos o más unitarios recibe
    # un doble. Formamos emparejamientos sucesivos sin repetir aristas.
    unit=[[0,1,2],[0,3,4]][:m]
    for a,b in combinations(range(5),2):
        if not any(a in L and b in L for L in unit):unit.append([a,b])
    lines=[L+[5+j] for j,L in enumerate(unit)]
    available=2*d+1-m-l
    used=set()
    for i in range(5):
        count=available//(5-i)
        available-=count
        points=set(range(5,d+5))-set().union(*(set(L) for L in lines if i in L))
        for k in range(count):
            e=next(pair for pair in combinations(sorted(points),2) if pair not in used)
            used.add(e)
            points.difference_update(e)
            lines.append([i,*e])
    return lines

def test(d,long):
    weights={i:1+int(i>=5) for i in range(d+5)}
    lines=completar(weights,long)
    assert max(map(len,lines))<=d-1
    h=perfil(weights,lines)
    W=2*d+1
    D=h[-3]-h[-2]
    F=3*h[-1]-h[-2]
    g=h[-2]-h[-1]-2*D
    cuts=[w-4 for L in lines if (w:=sum(weights[x] for x in L))>4]
    l=W-sum(cuts)
    assert l>=0 and D>=0 and h[-3]-h[-4]==l
    t=sum(c%2 for c in cuts)
    assert all(c==1 or c%2==0 for c in cuts)
    # Los ejemplos de a<=3 solo tienen unos. Con a=4 la zona par va primero.
    even=sorted(c for c in cuts if c%2==0)
    parts=even+[1]*(t-l)+[w for _ in range(l) for w in (0,1)]
    height=[]
    for c in parts: height.extend([W-len(height)-c]*max(c,1))
    E={(i,k)for i,y in enumerate(height) for k in range(y)}
    tiles=Counter((x//2,y//2) for x,y in E)
    q=sum(w==4 for w in tiles.values())
    f0=sum({1:2,2:1,3:3,4:0}[w] for w in tiles.values())
    delta=D-q
    H=(F-g-(t-l-1))//4
    num=(delta+3)//4
    assert 1<=num<=3 and num<=H
    assert 2*delta==3*H-(F-f0)
    original=E.copy()
    S=set()
    for i in range(num):
        x=sum(even)+12*i
        y=W-x-13
        region=shift(TRIANGLE,x,y)
        assert region<=E
        E-=region
        S.update(shift(MARKS,x,y))
    parts=Counter((x//2,y//2) for x,y in E)
    assert all(count==tiles[p] for p,count in parts.items())
    extra=H-num
    disarm=4*num-delta
    for (i,k),w in sorted(parts.items()):
        x,y=2*i,2*k
        if w==4:
            S.add((x+1,y+1))
            if disarm:
                S.add((x,y))
                disarm-=1
        elif w==3:
            S.update([(x+1,y),(x,y+1)])
            if extra:
                S.add((x,y))
                extra-=1
        elif w==2:
            S.add((x+1,y) if (x+1,y) in E else (x,y+1))
        else:S.add((x,y))
    assert disarm==extra==0
    assert len(S)==h[-1] and len(sombra(S))==h[-2] and sombra(sombra(S))==original
    level={(x,y,W+1-x-y) for x,y in S}
    for j in reversed(range(len(h))):
        assert len(level)==h[j]
        level={p[:i]+(p[i]-1,)+p[i+1:] for p in level for i in range(3) if p[i]}
    print('d',d,'máximo de unitarios',max(sum(x<5 for x in L) for L in lines),
          't',t,'l',l,'D-q',delta,'F-F0',F-f0,'triángulos',num,'maximales',len(S))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Se requieren aserciones')
    print('Python',python_version())
    assert len(MARKS)==24 and len(sombra(MARKS))==59 and sombra(sombra(MARKS))==TRIANGLE
    print('Primera sombra por columnas',[sum(x==i for x,y in sombra(MARKS)) for i in range(12)])
    for z in (7,10,19):test(32,four(32,z))
    for m in range(3):
        for l in range(2):
            test(32,small(32,m,l))
