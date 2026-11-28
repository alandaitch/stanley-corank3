"""Conteo en dos rectas auténticas, incluyendo cada patrón posible de puntos dobles."""
from fractions import Fraction as F
from itertools import product
from math import comb

def main():
    ratios=(F(8,21),F(1,25),F(1,224),F(4,7),F(1,448))
    assert sum(ratios)<1
    stats=[0]*3;most=0;minratio=F(1)
    for t in range(1,33):
        for J in (16*t,16*t+1,20*t+2):
            for a,b in product(range(t+1),repeat=2):
                for common in range(3): # nada, un unitario, un doble
                    h=int(common==2);s=int(common==1)
                    if min(a,b)<h or a+b-h>t:continue
                    for gap in (0,3):
                        K=J+2+gap
                        A=set(range(K-a));B=set(range(len(A),len(A)+J+2-b-s-h))
                        if s+h:B.add(0)
                        marks={0} if h else set()
                        marks.update(sorted(A-{0})[:a-h])
                        marks.update(sorted(B-{0})[:b-h]);offset=len(A|B)
                        labels=A|B|set(range(offset,offset+t-len(marks)+4))
                        marks.update(range(offset,offset+t-len(marks)))
                        # Completar con ordinarias da una geometría auténtica.
                        assert len(marks)==t and len(marks&A)==a and len(marks&B)==b and len(A&B)==s+h
                        n=len(labels)+t;k=n-K;assert k>J
                        units=len(labels-marks)
                        e=comb(units,2)-sum(comb(len(l-marks),2)-int(not l&marks) for l in (A,B))
                        stubs=t*units+comb(t,2)
                        delta=stubs-sum(comb(len(L),2)-comb(len(L-marks),2) for L in (A,B))+1
                        Z=J+1;d=t-a-b+h;x=K-2*a-s;y=J+2-2*b-s
                        assert e>=x*y-d*min(x,y)>=Z*(Z-2*t)
                        assert e>=224*t*t and k<=2*t+F(8,7)*e and n<=4*t+F(15,7)*e
                        assert delta<=e+t*n and 625*delta<=9*e*e
                        assert F(k+1,3)+F(e,25)+comb(J,2)+comb(t,2)<e
                        stats[common]+=1;most=max(most,n);minratio=min(minratio,F(x*y-d*min(x,y),Z*(Z-2*t)))
    print('Geometrías por intersección vacía, unitaria, doble:',stats,'masa máxima',most)
    print('Suma de constantes',sum(ratios),'menor razón geométrica',minratio)
if __name__=='__main__':main()
