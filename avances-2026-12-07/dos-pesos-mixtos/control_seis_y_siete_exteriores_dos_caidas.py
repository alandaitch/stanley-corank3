"""Ejemplos locales de seis y siete exteriores. Python 3.10+."""
from pathlib import Path
import platform
from control_triples_colineales_dos_caidas import (
    tablero,verificar,dos_rectas,ejercicio,sombra,estadistica
)

def pieza():
    B={(x,y)for x in range(8)for y in range(24)}
    H={(x,y)for x in range(6)for y in range(22)if(8-x-7*y)%16 in(3,4,5,9,12,15)}
    S=B-H-{(i+1,j)for i,j in H}-{(i,j+1)for i,j in H}
    U=sombra(S)
    assert U==B-H and sombra(U)==B
    assert (len(B)-len(U),len(U)-len(S))==(50,49)
    tabla="\n".join("".join("0"if(i,j)in S else "1"if(i,j)in U else "2"
                           for i in range(8))for j in range(23,-1,-1))
    assert tabla in Path(__file__).with_name("SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md").read_text()
    return S

def borde(u,s,j):
    # A contiene u-(s-1) unitarios y j triples. Fuera hay un triple y s-1 unitarios.
    w=[1]*(u-s+1)+[3]*j+[1]*(s-1)+[3]
    A=list(range(len(w)-s))
    h,B,k,W=tablero(w,A,[])
    T=h[-1];J=h[-2]-T;D=h[-3]-h[-2]
    p=max(0,D-J)
    assert p==j-1 and k==s+2
    q=D-50*p;l=J-D+p
    assert q>=0 and l>=0 and T-J>=(24*k-148)*p+5*k+k*k
    S=set(B);P=pieza()
    y=0
    for _ in range(p):
        S.difference_update((i,z+y)for i in range(8)for z in range(24))
        S.update((i,z+y) for i,z in P)
        y+=24
    while q:
        a=min(q,k)
        S.difference_update((i,z) for z in [y,y+1]for i in range(k-a,k))
        y+=3;q-=a
    while l:
        a=min(l,k)
        S.difference_update((i,y)for i in range(a))
        y+=2;l-=a
    assert y<=W-k
    verificar(S,h,B,"criterio 3 con "+str(p)+" piezas")

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    for s in (6,7):
        for j in (1,2,3,4):borde(130,s,j)
        for z in range(4):dos_rectas(13,s,z)
        for t in (1,2,4):ejercicio(80,8,t,s,0,0,3)
    for k,v in sorted(estadistica.items()):print(k,v)
