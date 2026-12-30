"""Control de Mezclas. Python 3 con aserciones."""
from itertools import product
from collections import Counter
from math import comb

p6="210210101010 321321212121 321032323232 102121033210 212102121021 323213232132"
p7="102102101010 213213212121 323210323232 210321210210 101102321321 212212102210 323323213321"
p0="000000000000 111100111000 222211222100 210022210210 021121021210 002221002210"
q6="210210 101101 211012 210110 101101 211012 210110 101101 211012 210110 101101 212212"
q7="1010210 2121101 1021012 2110110 1021101 2121012 1010110 2121101 1010212 2121210 1010101 2121212"

def columns(s):
    return tuple(map(''.join,zip(*s.split()[::-1])))
def counts(A):
    n=Counter(''.join(A))
    t,j,c,k=[n[str(i)] for i in range(4)]
    assert t+j+c+k==sum(map(len,A))
    return c,j-c,2*t-j,k,4*t+2*k-t-j-c-k

def check(A,mode):
    # Filas desde abajo. Siguiente arriba o a la derecha.
    W=len(A[0])
    for y,row in enumerate(A):
        assert len(row)==W
        for x,s in enumerate(row):
            if s!='0':
                assert int(s)==1+min(int(row[x+1]) if x+1<W else 9,
                                      int(A[y+1][x]) if y+1<len(A) else 9)
            if mode=="DD":
                assert not ((x*y==0 and s=='0') or ((x+1==W or y+1==len(A)) and s>'2'))
            if mode=="proteccion" and (x+1==W or y+1==len(A)):
                assert s<='1'
for source,goal in [(p6,14),(p7,16)]:
    a=columns(source)
    check(a,"DD")
    assert counts(a)[2:]==(0,goal,0)
a=columns(p0)
check(a,"proteccion")
assert counts(a)[:4]==(21,-1,42,0)
check(q6.split()[::-1],"DD")
check(q7.split()[::-1],"DD")

cases=cells=joins=0
for K in range(6,108):
    def full(w,n):
        return tuple(str(j)*w for j in reversed(range(n)))
    def pad(v,rem):
        x="0"*(K-rem)
        return tuple(x+s for s in v)
    def glue(A,B):
        return tuple(a+b for a,b in zip(A,B))
    def squares(w):
        return ("21"*(w//2),"10"*(w//2))*6
    high=pad(columns(p0),6)
    middle=glue(full(K-6,2)*6,q6.split()[::-1])+full(K,2)
    low=pad(["32","21","10"],2)
    floor=squares(K) if K%2==0 else glue(squares(K-7),q7.split()[::-1])
    assert counts(floor)==(3*K,3*K,0,0,0)
    assert counts(high)[:4]==(21,-1,24*K-102,0)
    assert counts(middle)[:4]==(15,7*K-13,7*K-36,0)
    assert counts(low)[:4]==(2,0,2*(3*K-6),1)
    options=[low,high,middle,full(K,1),full(K,2),full(K,3),pad(["21","10"],2)]
    for n in (2,3):
        for i in range(1,K):
            a=pad(full(i,n),i)
            check(a,"")
            assert counts(a)[:4]==(i*(n-2),i*(3-n),2*n*(K-i)+i,0)
            cases+=1
            cells+=n*K
    for a in options+[floor]:
        for b in options+[floor]:
            if a==floor and b not in [floor,full(K,2),full(K,3)]:continue
            if a!=floor and b==floor: continue
            check(a+b,"")
            joins+=1
            cells+=len(a+b)*K
    m=K%2+(K-7*(K%2))//6
    assert m>=1 and 12*K<=132*m
print("Plantillas 5, franjas parciales",cases,"juntas",joins,"celdas",cells)

# Certificados por diferencias hacia delante para K>=6.
def positive(fun):
    v=[fun(x) for x in range(6,13)]
    while len(v)>1:
        assert v[0]>=0
        v=[b-a for a,b in zip(v,v[1:])]
    assert v==[0]

W=lambda k:10**12*k**4
F=lambda k:7*10**6*k**3
margins=[
 lambda k:k*(W(k)-k-17)-132*10001*k**2-1,
 lambda k:6*10**6*k**2-132*10001*k**2-5*k*k-40*k-4,
 lambda k:50*k*k-40*k-12-108*k-5*k*k,
 lambda k:10000*k*k-50*k*k-16*51*k-1,
 lambda k:10000*k*k-16*15-4*(50*k*k+200*k+30),
 lambda k:F(k)-k*(k+1)-6*10**6*k**3,
 lambda k:4*(W(k)-k+5)-12*comb(k,2)-3*W(k),
 lambda k:W(k)-12*(10**6*k*k+k),
 lambda k:W(k)-12*(22*k),
 lambda k:W(k)-12*(2+F(k)+2*k+40*k*k),
 lambda k:W(k)-12*(2*k+10**8*k**3),
 lambda k:2*10**8*k**3-2-F(k)-2*k-16*k*k,
 lambda k:2*10**6*k**3-k*(10**6*k*k+k+comb(k,2)),
 lambda k:W(k)-12*15*10**7*k**3,
 lambda k:W(k)-12*(3*k+2*10**6*k**3+7*10**7*k**4),
 lambda k:8*10**7*k**3-2-F(k)-k-16*k*k,
]
for f in margins: positive(f)
print("Márgenes polinómicos",len(margins))
checked=0
for K,p,q,Q,X,s,L,V,D,tau,d in product([6,7,19,106],*[range(3)]*10):
    F0=3+2*Q
    F=X+s+L
    n3=s+V+d-21*p-15*q-Q
    n2=L+V+D-tau+p-(7*K-13)*q-Q
    n1_2=F-F0-(24*K-102)*p-(7*K-36)*q-n3-n2
    assert n1_2==X-F0+tau-d-D+2*(Q-V)+(122-24*K)*p+38*q
    checked+=1
print("Identidad del ajuste",checked)
