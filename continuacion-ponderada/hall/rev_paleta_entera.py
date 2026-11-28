"""Cuenta colas visibles y calcula espacio por recta en el mosaico entero."""
from math import comb
from fractions import Fraction

def main():
    examples=0;maxloss=0
    for t in range(4,101):
        N=4*t**3
        M=32*t**5
        for ell in range(3,t):
            widths=range(2,ell);heights=[N+3*j-2*ell+1 for j in widths]
            mass=comb(ell,2);W=sum(widths);H=N+t
            assert min(heights)>=ell and max(heights)<=H
            assert Fraction(W*H,N)<=mass-Fraction(3,4)
            for v in range(1,ell):
                assert sum((h-v)*max(0,w-v) for w,h in zip(widths,heights))==N*comb(ell-v,2)
            b=(M//W)*(M//H)*N
            assert Fraction(M*M,b)<=mass-Fraction(1,2)
            examples+=1
    print(examples,'paletas y empaque con M=32t^5.')
if __name__=='__main__':main()
