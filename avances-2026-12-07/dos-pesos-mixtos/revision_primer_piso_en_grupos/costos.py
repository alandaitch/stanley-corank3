"""Cotas enteras de las dos paredes, sin aproximaciones."""
from math import comb,isqrt
from itertools import product

def test():
    counts=[0]*4
    mins=[10**30]*4
    def check(i,d):
        assert d>=0
        counts[i]+=1
        mins[i]=min(mins[i],d)
    for J in [3,4,5]:
        for a in range(1,J-1):
            for l in range(1,a+1):
                for k in [0,1,2]:
                    F=[(J+2)**2+1,(J+2)*(J+1)+1,(J+1)**2+1][k]
                    H=3*J-k-a-2*l
                    budget=F-(2+isqrt(a*F-1))-l*H-comb(l,2)
                    check(0,6*(budget+1)-7*H-5*(J-l)-1)
    for J in range(4,256):
        E0=(J+1)**2+1
        for a in range(2,J-1):
            V=lambda l:list(range(l,J+1)) if J<6 else sorted({l,J})
            for s,u,t in product(V(a+1),V(a+2),V(0) if J<6 else [0,a,J]):
                z=max(a,t)
                G=(s-a)*(z+u-2)+z*u-3
                F3=(J+2)*(s+u-1)+s*u-s-u+4
                F4=J*(s+z+u-2)+s*z+s*u+z*u+6-max(0,5-s)
                if J>=6:
                    right=5*(G+12)+1+isqrt(1600*a*E0-1)//3
                    lhs=3*E0+2*F4 if t>=a else 2*E0+3*F3
                    check(1+(t>=a),lhs-right)
                    continue
                k=min(2,3*J-s-z-u)
                for E in range([(J+2)**2+1,(J+2)*(J+1)+1,E0][k],200):
                    d=(G+2+isqrt(a*E-1)-E+1)//2
                    if d<=0:continue
                    B=max(2*a+1,(F4-E+4)//5 if t>=a else (F3-E+1)//2)
                    check(3,B-5-isqrt(2*(a-1)*E//3)-d)
    print(counts,mins)
test()
