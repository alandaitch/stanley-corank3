"""Filtra tres puntos dobles contando incidencias y pares de rectas exteriores."""
from collections import Counter
from math import comb,isqrt
from pathlib import Path
import argparse

def max_pairs(V,H,cap):
    if H>V or cap<=0:return -1
    if cap==1:return 0
    count=max(H,(V+cap-1)//cap)
    full,r=divmod(V-count,cap-1)
    return full*comb(cap,2)+comb(r+1,2)

def test(J,k,K,e):
    V=k+K-6
    if e==0:
        yield 0
        return
    for H in range(2,min(V,K)+1):
        Imin=H+e-1+max(0,H-3)*(V-H)
        H2=min(H,J+2)
        if Imin>H+H2*(e-1):continue
        if Imin*(Imin-V)>V*e*(e-1):continue
        # Para I incidencias totales se maximiza la sombra con longitudes H,2 y una intermedia.
        Imax=min(H+H2*(e-1),(V+isqrt(V*V+4*V*e*(e-1)))//2)
        if Imax<2*e:continue
        extr=comb(H,2)
        if H2==2:extr+=e-1
        else:
            blocks,remain=divmod(Imax-H-2*(e-1),H2-2)
            if blocks<0:continue
            extr+=blocks*comb(H2,2)+(e-1-blocks)
            if remain:extr+=comb(2+remain,2)-1
        # Por cada lápiz hay al menos H grupos no vacíos.
        total=3*max_pairs(V,H,K-2)
        if K>J+2:
            AorB=[]
            for a in range(4):
                major=K-2*a
                if major<0 or major>V:continue
                if not a and H!=K:continue
                if a and H>J+2:continue
                g=max_pairs(V-major,max(0,H-1),J)
                if a and g<0:continue
                # Una misma pareja de la principal cuenta una sola vez en la cobertura.
                AorB.append((3-a)*max_pairs(V,H,J)+(a*g+comb(major,2) if a else 0))
            if not AorB:continue
            total=min(total,max(AorB))
        if extr+total<comb(V,2):continue
        yield H

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('entrada',type=Path)
    parser.add_argument('salida',type=Path)
    args=parser.parse_args()
    src=args.entrada;out=args.salida
    stats=Counter();bounds={}
    with out.open('w') as f:
        for line in src.open():
            if not line.startswith('s '):continue
            J,k,K,e=map(int,line.split()[1:]);vals=list(test(J,k,K,e))
            if vals:
                stats[J]+=1;bounds[J]=max(bounds.get(J,0),k+K-6)
                print(J,k,K,e,*vals,file=f)
    print('Cuádruplas',sorted(stats.items()),'máximo unitario por J',bounds)
