"""Distancias directas al prolongar la tira y combinaciones enteras para cada vector de base."""
from collections import Counter,defaultdict
from itertools import accumulate,combinations_with_replacement
from pathlib import Path
import sys
import z3


def marcas(bits,w):
    m=set()
    for y,b in enumerate(bits):
        f=int(b,16)
        assert 0<=f<(1<<w)
        m.update((i,y) for i in range(w) if f>>i&1)
    return m


def distancias(w,h,m):
    return {(x,y):min(u-x+v-y for u,v in m if u>=x and v>=y)
            for x in range(w) for y in range(h)}


def inicial(datos):
    w,h=18,84
    assert datos[0]=='X' and len(datos)==h+1
    e=distancias(w,h,marcas(datos[1:],w))
    assert all(v>=2 for (x,y),v in e.items() if min(x,y)==0)
    assert all(v<=3 for (x,y),v in e.items() if x==w-1 or y==h-1)
    perfil=Counter(e.values())
    assert perfil==Counter(dict(enumerate((167,334,501,334,176))))
    return (perfil[0]-w*h//9,perfil[3]-2*w*h//9)


def periodo(datos):
    c,s,g,*bits=datos
    c,g=int(c),int(g)
    U=tuple(map(int,s))
    w,h=sum(U),len(bits)
    assert h%c==0
    a=min(c,min(U))
    B=c+max(U)-2
    assert a<=2 and B<=4
    extremos=[i-1 for i in accumulate(U)]
    t={(x,y) for x in extremos for y in range(c-1,h,c)}
    r={(x,h+c-1) for x in extremos}|{(w+g-1,y) for y in range(c-1,h+c,c)}
    original=distancias(w,h,t|r)
    cambio=distancias(w,h,marcas(bits,w)|r)
    assert all(cambio[x,0]==original[x,0] for x in range(w))
    assert max(cambio.values())<=B
    v=Counter(cambio.values())
    v.subtract(original.values())
    assert sum(v.values())==0 and all(v[i]==(i+1)*v[0] for i in range(1,a))
    return (c,U,g),tuple(v[i] for i in (0,*range(a,B))),w*h


def semigrupo(lista):
    dim=len(lista[0])
    x=[z3.Int(f'x{k}') for k in range(len(lista))]
    for j in range(dim):
        for signo in (-1,1):
            s=z3.Solver()
            s.add(*(t>=0 for t in x))
            for k in range(dim):
                s.add(sum(t*v[k] for v,t in zip(lista,x))==signo*(j==k))
            assert s.check()==z3.sat
            modelo=[s.model().eval(t).as_long() for t in x]
            assert min(modelo)>=0
            for k in range(dim):
                assert sum(t*v[k] for v,t in zip(lista,modelo))==signo*(j==k)
    return 2*dim


def revisar(path):
    lineas=path.read_text().splitlines()
    iniciales=semigrupo([(1,0),(0,1),inicial(lineas[0].split())])
    piezas=defaultdict(list)
    area=18*84
    for linea in lineas[1:]:
        clave,v,n=periodo(linea.split())
        area+=n
        piezas[clave].append(v)
    assert len(lineas)==207 and len(piezas)==31
    print('Listas',len(piezas),'períodos',len(lineas)-1,'área con X',area)
    print('Direcciones enteras con ambos signos contados por separado',
          iniciales+sum(semigrupo(x) for x in piezas.values()))
    total=0
    for c in range(2,6):
        for seis in combinations_with_replacement(range(1,7-c),6):
            a=min(c,min(seis))
            if a>2:
                continue
            total+=1
            assert any((c==d and max(U)==max(seis) and min(d,min(U))==a and
                        Counter(U+(g,))<=Counter(seis)) for d,U,g in piezas)
    print('Multiconjuntos con valor de c',total)
    assert total==119


if __name__=='__main__':
    assert __debug__
    revisar(Path(sys.argv[1]))
