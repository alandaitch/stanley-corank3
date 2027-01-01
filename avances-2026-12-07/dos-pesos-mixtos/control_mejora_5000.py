"""Control numérico a escala sin generar los tableros. Python 3.10+."""
from itertools import product
from math import comb
from collections import Counter
import platform

cnt=Counter()

def ceildiv(a,b):return -((-a)//b)

def geometria(u,v,t,bp,alpha,coinciden):
    # Una recta de u-v unitarios y la de los triples son iguales o disjuntas.
    # Solo las parejas incluidas en esas rectas dejan de ser ordinarias.
    b=bp+alpha;totales=(u,b,t)
    m=sum(totales);W=u+2*b+3*t-4
    P=(u-v if coinciden else 0,bp,t)
    A=P if coinciden else (u-v,0,0)
    largas=[P] if coinciden else [P,A]
    if min(m-sum(L)for L in largas)<8:return
    tipos=Counter(largas)
    for i in range(3):
        for j in range(i,3):
            pares=lambda Q:comb(Q[i],2) if i==j else Q[i]*Q[j]
            tipos[tuple(int(i==h)+int(j==h)for h in range(3))]+=pares(totales)-sum(pares(L)for L in largas)
    assert all(z>=0 for z in tipos.values())
    assert sum(comb(sum(L),2)*q for L,q in tipos.items())==comb(m,2)
    masa=lambda L:L[0]+2*L[1]+3*L[2]
    F=sum(q*L[0]for L,q in tipos.items())-u
    F3=sum(q*L[2]for L,q in tipos.items())-t
    T=1-m+sum(q*(sum(L)-1)for L,q in tipos.items())
    D=sum(q*max(0,masa(L)-3)for L,q in tipos.items())-W-1
    J=sum(q*(masa(L)-2)for L,q in tipos.items())-W-2-F3
    delta=W-sum(q*max(0,masa(L)-4)for L,q in tipos.items())
    assert delta>=0
    g=J-2*D
    Lambda=T-D
    R=sum(q for L,q in tipos.items()if L[2]==0 and masa(L)>=3)
    K=W+4-max(masa(L)for L in tipos if tipos[L])
    k=W+4-masa(A)
    assert J-D==R and F==2*T-J and 2*Lambda==F+g
    assert 3*Lambda>=2*v*(u-v)-8*u
    assert D>=(t-1)*(W+4-masa(P))
    assert W<=u+2*bp+3*v+28
    def mucha():
        assert K>=120 and Lambda>=34*W
        if g>=0:assert F>=4*W
        else:
            L=min(ceildiv(4*D,K),W//3)
            p=max(0,L-R)
            assert D>=24*p+max(0,R-L) and Lambda>=29*p+4*L+23*W
        cnt["mucha holgura"]+=1
    def lado():
        assert 8<=k<W
        if g>=0:
            assert F>=W+k and F+3*g>=2*(W+k)
            cnt["cuadrados"]+=1
        else:
            assert 3*ceildiv(-g,k)<=W-k and Lambda>=W+4*k
            cnt["franjas"]+=1
    if v>=1000:mucha()
    elif coinciden:lado()
    elif v>=120 or bp>=100:mucha()
    else:
        z=2*v+b
        if z>=3:lado()
        elif z:
            assert 2*(T-J)+min(D,R)>=2*(k*k+7*k)
            cnt["franjas y cuadrados"]+=1
        else:
            assert t>=8 and F==u*t and D==F-3 and J==F-2
            cnt["dos rectas disjuntas"]+=1

def margenes():
    # Casos reducidos con t>=3 y A distinta de P.
    for z in range(3,461):
        assert 5000*(z-2)>2*z*z+60*z+500
        assert 2500*z>3*z*z+60*z+400
        for v in range(min(119,z//2)+1):
            h=z-2*v
            if h>v+4+99:continue
            alpha=v+4
            j=v+10
            s=v+h+j;k=v+2*h+3*j;e=v+6
            assert 2*v*s+s*s+2*v*(v+1)+2*j*alpha+62*s+12*e<=2*(2*z*z+60*z+500)
            assert k*(v+7)+3*j*alpha+3*s<=3*z*z+60*z+400
            cnt["pares de parámetros z,v"]+=1
    for v in range(1000):
        for t in range(3,v+11):
            alpha=(v+4)//(t-2)
            assert 2*alpha+3*t<=3*v+32
            cnt["pares de parámetros v,t"]+=1

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    margenes()
    for u in (5000,5001,12000):
        for v in (0,1,2,4,8,16,117,118,119,120,121,999,1000,1001,u-2):
            for bp in (0,1,2,99,100,101,u,10**9):
                for t in sorted({3,4,8,v+9,v+10}):
                    for co in (True,False):
                        for al in sorted({0,(v if co else min(u,v+4))//(t-2)}):
                            geometria(u,v,t,bp,al,co)
    for k,n in sorted(cnt.items()):print(k,n)
