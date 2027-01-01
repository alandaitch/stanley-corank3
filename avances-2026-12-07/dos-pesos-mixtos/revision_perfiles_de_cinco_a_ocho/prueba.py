"""Revisión independiente del recorrido y de la tabla de perfiles. Python 3.12."""
from collections import Counter
from itertools import product
from pathlib import Path
from platform import python_version
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
TABLE=Path(argv[1]) if len(argv)>1 else HERE.parent/'tabla_perfiles_de_cinco_a_ocho.txt'

def run_check():
    with TemporaryDirectory() as tmp:
        binary=Path(tmp)/'verifica'
        run(['clang++','-std=c++17','-O3',str(HERE/'prueba.cpp'),'-o',str(binary)],check=True)
        output=run([str(binary),'31'],check=True,capture_output=True,text=True).stdout
    signatures=set()
    counts={}
    for line in output.splitlines():
        if line.startswith('H '):
            signatures.add(tuple(map(int,line[2:].split())))
            continue
        u,d,*data=map(int,line.split())
        assert (u,d) not in counts
        counts[u,d]=data
    assert set(counts)==set(product(range(5,9),range(3,32)))
    # Un segundo conteo por producto truncado de series geométricas.
    for (u,d),data in counts.items():
        W=u+2*d-4
        ways=[1]+[0]*W
        for c in range(1,W+1):
            if c+max(6,12-u+c%2)>W: continue
            for i in range(c,W+1):
                ways[i]+=ways[i-c]
        assert data[0]==sum(ways)-1
        assert data[-1]==data[-2]
    print('Por u: particiones, con R, con g y D positivo, pendientes del primer descarte, pendientes de cada uno de los cuatro criterios')
    for u in range(5,9):
        rows=[v[:-1] for (r,d),v in counts.items() if r==u]
        print(u,*map(sum,zip(*rows)))
    print('Particiones',sum(v[0] for v in counts.values()),'tuplas pendientes',sum(v[-1] for v in counts.values()),'h distintos',len(signatures))
    return signatures

def check_table(requested):
    seen=set()
    total=Counter()
    for line in TABLE.read_text().splitlines():
        poly,points=line.split('|')
        h=tuple(map(int,poly.split()))
        assert h not in seen
        seen.add(h)
        r=len(h)-1
        high=tuple(tuple(map(int,z.split(','))) for z in points.split())
        assert len(high)==len(set(high))==h[-1]
        # Unión de cajas, por alturas sobre cada par (i,j). Cada columna
        # contribuye una unidad a todos los grados de un intervalo.
        heights=[[-1]*(r+1) for _ in range(r+1)]
        for x,y in high:
            assert x>=0 and y>=0 and x+y<=r
            for i,j in product(range(x+1),range(y+1)):
                heights[i][j]=max(heights[i][j],r-x-y)
        changes=Counter()
        for i,row in enumerate(heights):
            for j,z in enumerate(row):
                if z<0:continue
                changes[i+j]+=1
                changes[i+j+z+1]-=1
        value=0
        for degree,expected in enumerate(h):
            value+=changes[degree]
            assert value==expected
        assert value+changes[r+1]==0
        total['coeficientes']+=len(h)
        total['maximales']+=len(high)
    assert seen==requested,(len(requested-seen),len(seen-requested))
    print('Tabla coincidente',len(seen),dict(total))

def shadow(M):
    return M|{(x-1,y) for x,y in M if x}|{(x,y-1) for x,y in M if y}

def shapes():
    for x,y,p in [(6,12,1),(8,8,1),(8,14,3),(8,20,5)]:
        E=set(product(range(x),range(y)))
        S={(i,j) for i,j in E if i and j and (i-j)%3==0}
        assert shadow(shadow(S))==E
        D=len(E)-len(shadow(S))
        assert D==x*y//4-3*p and len(shadow(S))==3*len(S)
        print('Rectángulo',x,y,'marcas',len(S),'edad dos',D)
    for side,points in [(10,[(0,8),(0,9),(1,1),(1,4),(1,8),(2,2),(2,5),(2,7),(3,6),(4,1),(4,3),(4,5),(5,4),(6,1),(6,3),(7,2),(8,1),(9,0)]),
                        (12,[(0,11),(1,1),(1,3),(1,6),(1,8),(1,10),(2,4),(2,9),(3,1),(3,6),(3,8),(4,2),(4,4),(4,7),(5,6),(6,1),(6,3),(6,5),(7,4),(8,1),(8,3),(9,2),(10,1),(11,0)])]:
        E={(i,j) for i in range(side) for j in range(side-i)}
        S=set(points)
        assert shadow(shadow(S))==E
        D=len(E)-len(shadow(S))
        F=3*len(S)-len(shadow(S))
        assert (D,F)=={10:(14,13),12:(19,13)}[side]
        print('Triángulo',side,'marcas',len(S),'edad dos',D,'coste',F)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Se requieren aserciones')
    print('Python',python_version())
    shapes()
    check_table(run_check())
