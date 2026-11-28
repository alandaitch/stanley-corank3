"""Histogramas posibles por el presupuesto de parejas, con una recta distinguida."""
from itertools import product
from math import comb
from sys import argv

def candidatos(n,d):
    s=n-d
    if not d or not s:return
    resultados=set()
    for A,B in [(3,1),(4,0)]:
        if A>d or B>s:continue
        K=2*A+B
        presupuesto=(comb(d,2)-comb(A,2),d*s-A*B,comb(s,2)-comb(B,2))
        tipos=[(a,b) for a,b in product(range(min(4,d)+1),range(min(4,s)+1))
               if 3<=a+b<=4 and 2*a+b<=K and
               max(0,a-(d-A))+max(0,b-(s-B))<=1]
        def rec(i,dd,du,uu,h):
            if i==len(tipos):
                v=h.copy();v[3]+=du;v[4]+=dd
                M=max([2]+[m for m in range(3,K+1) if v[m]])
                resultados.add((M-2,n+d-K,K,0,0,*v[3:M+1]))
                return
            a,b=tipos[i];x,y,z=comb(a,2),a*b,comb(b,2)
            for c in range(1+min(v//w for v,w in ((dd,x),(du,y),(uu,z)) if w)):
                h[2*a+b]+=c
                rec(i+1,dd-x*c,du-y*c,uu-z*c,h)
                h[2*a+b]-=c
        rec(0,*presupuesto,[0]*9)
    for row in sorted(resultados):yield row
if __name__=='__main__':
    for row in candidatos(*map(int,argv[1:])):print('f',*row)
