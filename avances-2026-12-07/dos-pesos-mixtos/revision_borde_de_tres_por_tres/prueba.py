"""Control de Borde de tres por tres por uniones de traslaciones."""
from pathlib import Path
from collections import Counter
from itertools import product
import sys


def reconstruir(datos):
    nombre, sw, sh, *mascaras = datos.split()
    w,h = int(sw),int(sh)
    assert len(mascaras)==h
    filas=[w]*h
    if nombre.startswith('R'):
        assert (w,h)==tuple(map(int,nombre[1:].split('x')))
    elif not nombre.startswith('T'):
        assert w==h
    if nombre.startswith('T'):
        c,k=map(int,nombre[1:].split('x'))
        assert w==h==(k-1)*c
        filas=[w-c*(y//c) for y in range(h)]
    celdas=set()
    marcas=set()
    for y,(s,ancho) in enumerate(zip(mascaras,filas)):
        bits=int(s,16)
        assert 0<=bits<2**ancho
        for x in range(ancho):
            celdas.add((x,y))
            if bits>>x & 1:
                marcas.add((x,y))
    libres=celdas.copy()
    cuenta=[]
    for edad in range(w+h):
        alcanzadas=libres & {(x-u,y-edad+u) for u in range(edad+1) for x,y in marcas}
        libres-=alcanzadas
        cuenta.append(len(alcanzadas))
        if edad<2:
            assert all(x and y for x,y in alcanzadas)
        if edad>3 and not nombre.startswith('T'):
            assert all(x+1<w and y+1<h for x,y in alcanzadas)
        if not libres:
            break
    assert not libres and sum(cuenta)==len(celdas)
    if nombre[0] in 'RT':
        assert len(cuenta)<=5 and cuenta[1:3]==[2*cuenta[0],3*cuenta[0]]
    return nombre,cuenta


def certificados(path):
    resultados={}
    for linea in path.read_text().splitlines():
        nombre,q=reconstruir(linea)
        assert nombre not in resultados
        resultados[nombre]=q
    esperados={f'R{i}x{j}' for i in range(12,24) for j in range(12,i+1)}
    T={'T4x3','T5x5','T7x3','T8x3','T10x3','T11x2'}
    assert {s for s in resultados if s[0] in 'RT'}==esperados|T
    assert len(resultados)==93 and sum(map(sum,resultados.values()))==67910
    tabla=dict(D1=(13,1,2,0,0),D2=(13,0,1,0,0),D4=(14,4,7,0,0),
               P5=(13,0,0,1,0),P6=(13,0,0,2,1))
    cambios=dict(M0=(18,1,0),M3=(15,0,1),A=(144,517,-1244),B=(144,-242,532))
    for nombre,(s,d1,d2,v5,v6) in tabla.items():
        q=resultados[nombre]
        assert len(q)<=7 and sum(q)==s*s
        assert (2*q[0]-q[1],3*q[0]-q[2])==(d1,d2)
        assert (q+[0]*7)[5:7]==[v5,v6]
    for nombre,(s,x,y) in cambios.items():
        q=resultados[nombre]
        assert len(q)<=5 and q[1:3]==[2*q[0],3*q[0]]
        assert sum(q)==s*s and 9*q[0]==s*s+9*x and 9*q[3]==2*s*s+9*y
    for negativo in ((-1,0),(0,-1)):
        r=(109,188,4,9) if negativo[0] else (110,187,4,9)
        assert sum(r)==310
        assert tuple(sum(s[j]*n for s,n in zip(cambios.values(),r)) for j in (1,2))==negativo
    print(f'Rectángulos {len(esperados)}. Escaleras {len(T)}. Total {len(resultados)}.')
    print('Área total',sum(map(sum,resultados.values())))
    for nombre,q in resultados.items():
        if nombre[0] not in 'RT':
            print(nombre,*q,'def',2*q[0]-q[1],3*q[0]-q[2])
    return resultados


def diagonales(bloques):
    valores=Counter()
    x=0
    y=sum(b for a,b,c in bloques)
    for a,b,c in bloques:
        y-=b
        valores.update(x+i+j for i in range(a) for j in range(y+b*c))
        x+=a
    return valores


def geometria():
    total=hueco=0
    for a,b,g1,g2,d in product(range(3,8),range(3,8),range(5),range(5),range(7)):
        W=a+b+g1+2*g2+d
        previo=[(a,a,0),(b,b,0)]+[(1,1,0)]*g1+[(2,2,0)]*g2+[(1,1,1)]*d
        h=W-a-b
        if h==1:
            s=t=0
            actual=[(a+1,a,0),(b,b+1,0)]
            hueco+=1
        else:
            s=(-h)%3
            t=(h-2*s)//3
            actual=previo[:2]+[(2,2,1)]*s+[(3,3,1)]*t
        adiciones=Counter({W-2:g2,W-1:g1+2*g2,W:s+2*t,W+1:t})
        assert diagonales(previo)+adiciones==diagonales(actual)
        total+=1
    print('Comparaciones de diagonales',total,'con hueco aislado',hueco)


if __name__ == '__main__':
    assert __debug__
    lista=certificados(Path(sys.argv[1]))
    geometria()
