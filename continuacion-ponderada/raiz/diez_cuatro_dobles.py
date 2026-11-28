"""Sobreconteo de líneas cortas en diez clases, cuatro dobles y seis simples."""
from itertools import product
from math import comb
from pathlib import Path

def inventario():
    # Recta principal de tipo (3,1). Quedan tres parejas dobles,
    # veintiuna mixtas, y las quince parejas unitarias.
    tipos=[(a,b) for a,b in product(range(3),range(5))
           if 3<=a+b<=4 and a+b>=3]
    estados=set()
    def rec(i,dd,du,uu,rectas):
        if i==len(tipos):
            hist=[0]*7
            hist[4]=dd
            hist[3]=du
            hist[2]=uu
            for (a,b),c in zip(tipos,rectas):hist[2*a+b]+=c
            if hist[6]:estados.add(tuple(hist[3:]))
            return
        a,b=tipos[i];x,y,z=comb(a,2),a*b,comb(b,2)
        for c in range(min(v//w for v,w in [(dd,x),(du,y),(uu,z)] if w)+1):
            rec(i+1,dd-c*x,du-c*y,uu-c*z,rectas+[c])
    rec(0,3,21,15,[])
    return estados
if __name__=='__main__':
    for row in sorted(inventario()):print('f',4,7,7,0,0,*row)
