"""Revisión de Bandas con edades hasta dos. Python 3, con aserciones."""
from collections import Counter
from itertools import product
from random import Random

def check(s):
    # Cada fila de izquierda a derecha, filas de arriba hacia abajo.
    w=len(s[0])
    rows=[]
    for row in s:
        assert len(row)==w
        r=[]
        for x,v in enumerate(row[::-1]):
            r.append(0 if v=="0" else 1+min(rows[-1][x] if rows else 99,r[-1] if x else 99))
        assert ''.join(map(str,r[::-1]))==row
        rows.append(r)
    assert max(s[0])<='1'
    c=Counter(''.join(s))
    assert c.keys()<={'0','1','2','3'}
    return c['2'],c['1'],c['3']

def glue(a,b):
    assert len(a)==len(b)
    return [x+y for x,y in zip(a,b)]
def stripe(n,w):
    return [str(i)*w for i in range(n)]

q=['1010210','2121101','1021012','2110110','1021101','2121012',
   '1010110','2121101','1010212','2121210','1010101','2121212']
count=changes=partial=0
for k in range(6,112):
    full=stripe(3,k)*2
    a=glue(stripe(3,k-5)*2,"00000 00111 11222 22210 21021 21002".split())
    b=glue(stripe(3,k-6)*2,"101000 212111 210222 021210 121021 221002".split())
    c=glue(stripe(3,k-2),["10"]*3)
    variants=[c+stripe(3,k),stripe(3,k)+c]
    band3=glue(["0"*(k-2)]*3,["10","21","32"])
    neg=glue(stripe(2,k-1)*2,["0","0","0","1"])
    pos=glue(stripe(2,k-3)*2,["100","011","110","101"])
    even=k if k%2==0 else k-7
    bottom=[x*(even//2) for x in ["10","21"]]*6
    if even!=k: bottom=glue(bottom,q)
    squares=stripe(2,k)+bottom
    assert check(squares)==(3*k,7*k,0)
    assert check(band3)==(2,2,1)
    assert check(pos)==(0,2*k+1,0) and check(neg)==(0,2*k-1,0)
    for r in variants:
        for v,x,y in [(b+a,1,0),(b+r+a*2,-1,0),(b*2+r+a*2,0,1),(a,0,-1)]:
            assert check(v)==(k*len(v)//3+x,k*len(v)//3+y,0)
            changes+=1
    for j in range(1,k):
        for n in [2,3]:
            p=glue(["0"*(k-j)]*n,stripe(n,j))
            assert check(p)==((n-2)*j,j,0)
            partial+=1
    pieces=[full,a,b,*variants,band3,squares,neg,pos,stripe(1,k),
            glue(["0"*(k-2)]*2,["10","21"])]
    for A,B in product(pieces,repeat=2):
        # Protección en el único borde compartido.
        for x,v in enumerate(B[0]):
            assert int(v)<=1+int(A[-1][x])
            count+=1
print("Cambios de una unidad",changes,"sobrantes",partial,"pares de celdas en uniones",count)

# Aritmética exacta de las reglas de redondeo con parámetros sintéticos.
rng=Random(20261229)
trials=[0,0,0]
def band_area(a):
    return a//(12*K)*(12*K)

for x in range(15000):
    K=rng.randint(6,10**6)
    d=rng.randint(0,K)
    t=rng.randint(0,K)
    dp=rng.randint(0,K+1)
    k=rng.randint(1,10**6*K*K-1)
    E=rng.randint(0,K*(K+1)//2)
    H=E+K*(10**12*K**4-K)
    s=L=V=0
    mode=x%3
    if mode==0:
        s=rng.randint(H//16+1,H//8)
        L=rng.randint(0,H//16)
        V=rng.randint(0,H//16)
    elif mode==1:
        s=rng.randint(0,H//16)
        L=rng.randint(H//16+1,H//8)
        V=rng.randint(0,H//16)
    else:
        V=rng.randint(0,K*K)
        s=rng.randint(0,H//16)
        L=rng.randint(K,H//16)
    C=2*k+s+V+d
    J=C+L+V+dp-t
    T=H-J-C-k
    X=2*T-J-s-L
    D=5*10**6*K**3
    assert X>=H//16+1 and H>16*200*K*D
    assert 2*H==12*k+X+4*L+6*s+8*V+5*d+3*(dp-t)
    left=H-E-3*k*K
    assert left%K==0
    a1,a2,a3,a4=[band_area(n) for n in [X//2,2*L,3*s,4*V]]
    if mode==0:
        h=(left-a1-a2-a4)//K-2
        h-=h%3
        dc=C-2*k-a4//4-h*K//3
        dj=J-2*k-a2//2-a4//2-K-h*K//3
        assert max(abs(dc),abs(dj))<=2*D
        assert 5*(abs(dc)+abs(dj))<=h//6
    elif mode==1:
        n=C-2*k-a3//3-a4//4
        assert 0<=n<=d+7*K
        h=(left-a1-a3-a4)//K-2-3*n
        h-=h%2
        dj=J-2*k-K-a3//3-a4//2-n-h*K//2
        assert abs(dj)<=2*D and abs(dj)<=h//4
    else:
        n=C-2*k-a3//3-V
        j=J-2*k-a3//3-n-2*V
        assert 0<=n<=d+4*K and j==L+dp-t and j>=0
        assert (left-a3)//K>=2*V+3*n+2*((j+K-1)//K)
    trials[mode]+=1
print("Repartos de áreas",trials)
