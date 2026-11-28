"""Comprueba por desigualdades exactas la cota uniforme de los panales."""
from math import comb

def verify(t,K):
    q=32*K*K
    r=2**20*(t+1)*(t+K*K)*K**3
    f=t-1
    groups=125*(f+q-1)+42*q
    assert r-t*K>=K*K*groups
    totalfaces=t*(f+q-1)
    C=43*K*totalfaces+6*K*(comb(t,2)+q*t+3)
    X=(r+q-1)//q+(22*t+51)*K
    assert C<=r-K and (C+X+2*K+4)*K*(K-1)<=r-1
    # Al aumentar r, la anchura requerida crece a tasa 1/q.
    assert K*(K-1)<q

def main():
    cases=0
    for t in [*range(3,220),10**3,10**9,10**32]:
        for K in [*range(3,140),10**3,10**9,10**32]:
            verify(t,K);cases+=1
    print('parametros enteros incluidos extremos grandes',cases)
if __name__=='__main__':main()
