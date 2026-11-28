"""Perfil de franjas alternadas y corrección entera por longitud."""
from math import comb
from fractions import Fraction
from collections import Counter
def control(l,m,real):
    n=8*m;ws=list(range(l-2,0,-2));U=lambda v:sum(max(0,w-v) for w in ws);B=lambda v:sum(w>=v for w in ws)
    c=lambda v:v*U(v)+(v//2)*B(v)
    cols=[(n+3*j-2*l+1+c(j-1)-2*c(j)+c(j+1),j) for j in range(2,l)]
    assert min(h-j for h,j in cols)>=0 and max(h for h,j in cols)<=16*m
    assert 2*c(1)-c(2)==B(2)
    area=sum(2*n*w for w in ws)+sum(h*w for h,w in cols)
    assert comb(l,2)-Fraction(area,2*n)>=Fraction(l-1,4)
    for v in range(1,l):
        Q=comb(l-v,2)
        semi=sum((2*n-v)*(w-v) + n-v//2 for w in ws if w>=v)
        assert Q==2*U(v)+B(v) and semi==n*Q-c(v)
        assert sum((h-v)*max(0,w-v) for h,w in cols)==n*Q+c(v)
    if not real:return 0
    # La derecha vecina se considera enteramente marcada para forzar el atajo máximo.
    st=Counter()
    for w in ws:
        for x in range(w):
            for y in range(2*n):
                distances=[2*n-1-y,w-x,w-1-x+int(y%2==0)]
                st[min(distances)]+=1
    for v in range(1,l):
        assert sum(k for j,k in st.items() if j>=v)==n*comb(l-v,2)-c(v)
    return sum(st.values())
def main():
    tot=sites=0
    for m in range(6,99,2):
        for l in range(3,m):
            sites+=control(l,m,m<=20);tot+=1
    print(tot,'paletas exactas y',sites,'casillas semimarcadas explícitas.')
if __name__=='__main__':main()
