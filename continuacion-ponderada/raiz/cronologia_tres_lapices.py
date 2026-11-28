"""Ensayo de cotas cronológicas y prefijos completos para tres dobles."""
from relajacion_tres_lapices import setup,C,nested
from grados_sin_dobles import test
from coste_cronologico import ida_y_vuelta
from argparse import ArgumentParser
from pathlib import Path
import numpy as np

def prove(J,k,K,e,H,stats):
    if not H:return False
    for a in range(4):
        for col in range(2):
            if not any(test(J,k,K,e,H,a,b,i) for b in range(4) for i in (0,1)
                       if (b!=2 or not col) and (b!=3 or col)):continue
            block=setup(J,k,K,e,H,a,col)
            if not block:continue
            s,R,D=block
            if s.dual(np.zeros_like(R[0]))<0:continue
            hi=[s.dual(v) for v in R];lo=[-s.dual(-v) for v in R]
            for q in range(1,J+1):
                if hi[q-1]<k or (q<J and lo[q]>=k):continue
                need=max(0,e+col-C(J)+C(J-q))
                if not need:return False
                if need>k//2:continue
                high=sum(value>=k-J for value in hi[q:])
                prefix=1+int(K-q-1>=high+2)
                if not ida_y_vuelta(k,K,J,prefix+need,lo,hi):continue
                stats[(a,col,q)]=stats.get((a,col,q),0)+1
                return False
    return True
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('archivo',type=Path);p.add_argument('J',type=int);p.add_argument('--minv',type=int,default=0);arg=p.parse_args()
    states=0;rest=[];stats={}
    for line in arg.archivo.read_text().splitlines():
        tokens=line.split()
        if len(tokens)!=6 or tokens[0]!='r':continue
        J,k,K,e,H=map(int,tokens[1:])
        if J!=arg.J or k+K-6<arg.minv:continue
        states+=1
        if not prove(J,k,K,e,H,stats):
            print('r',J,k,K,e,H,flush=True);rest.append(k+K-6)
    print('alturas',states,'residuales',len(rest),'mayor V',max(rest,default=0),'tramos',stats)
