"""Comprobaciones auxiliares de Tres caídas con unitarios y dobles."""
from pathlib import Path
from math import comb
from collections import Counter
from random import Random

def hist(filas):
    h, w = len(filas), len(filas[0])
    assert all(len(f) == w for f in filas)
    # Se marcan además ambos bordes externos para probar la protección.
    p = [[0] * (w + 1) for _ in range(h + 1)]
    for x in range(w-1,-1,-1):
        for y in range(h):
            if filas[y][x] != '0':
                p[y][x] = 1 + min(p[y-1][x],p[y][x+1])
            assert int(filas[y][x]) == p[y][x] <= 3
            if y==0 or x==w-1:
                assert p[y][x] <= 1
    a = Counter(''.join(filas))
    T,J,C,k = map(a.__getitem__,'0123')
    M = J - 2*C + k
    return (k,C,2*T-J,M,T-C-M)

P = []
for linea in Path(__file__).with_name('TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md').read_text().splitlines():
    if linea.startswith('| ') and linea[2].isdigit():
        k,f,m,s = linea.strip('|').split('|')
        k,f,m = map(int,(k,f,m))
        r = hist(s.split())
        assert r[:4] == (k,19,f,m) and -8<=m<=-5 and k==len(P)
        P.append(r)
assert len(P)==13
n = 0
for p in range(101):
    for k in range(12*p+1):
        a,b = divmod(min(k,9*p),9)
        seq = [9]*a+[b]*(a<p)+[0]*max(0,p-a-1)
        if k>9*p:
            for i in range(p):
                seq[i]+=min(3,max(0,k-9*p-3*i))
        u,C,F,M,S = map(sum,zip(*[P[i] for i in seq])) if p else (0,)*5
        assert (u,C,F)==(k,19*p,max(k%3,k-9*p)) and -8*p<=M<=-5*p
        n+=1
print('Ocho por ocho',len(P),'repartos',n)

for j in range(2,401):
    columnas = ['0101','1212']+['0123']*(j-1)+['1230']
    f = [''.join(a) for a in zip(*reversed(columnas))]
    assert hist(f)==(j,j+2,j,0,0)
assert hist(['100','210','321'])==(1,2,3,0,1)
for j,f in enumerate((
    '1010 2121 0210 1321','1010 2121 3210 0321',
    '1010 2121 3210 0321 1210 0321','0010 1121 2210 3321 3210 0321'),1):
    assert hist(f.split())==(j,4 if j<=2 else 6,j,0,0)

def as14():
    g = {}
    for x in reversed(range(8)):
        for y in reversed(range(14)):
            marca = (x%2==y%2==1) if (x>=6 or y>=12) else (x>0 and y>0 and (x-y)%3==0)
            g[x,y] = 0 if marca else 1+min(g.get((x+1,y),9),g.get((x,y+1),9))
    return [''.join(str(g[x,y]) for x in range(8)) for y in reversed(range(14))]
assert hist(as14())==(0,25,0,8,-4)
print('Franjas',399,'otras piezas',6)

def sube(x,y):
    return -(-x//y)

rng=Random(73296)
tot=Counter()
for _ in range(100000):
    K=rng.randrange(6,401)
    v=rng.randrange(1+((K-1)%2),K+1,2)
    z=(K-v)//2
    d=z+v
    if d<6:
        continue
    i=2*K+16-v
    f=max(i*d-comb(d,2),sube((i-1)*K,4))+v*(i-1)
    k=min(comb(d,2),K*(K-1)//4)
    D=i+2*K-5
    assert f-k-2*D>=32
    assert (K//4)*(K+8)>=k
    tot['§5']+=1

    if K<104:
        continue
    W=rng.randrange(K,8*K+1)
    D=W+K
    H=rng.randrange(sube(W*K,2),comb(W+1,2)+1)
    q=(H-D)//4
    k=rng.randrange(1,2*H//15+1)
    C=rng.randrange(2*k,(2*H+k)//8+1)
    F=max(D,sube(2*H-8*C+k,4),k-K)
    if 2*H-8*C+k<F:
        continue
    p=max(sube(k,12),sube(C-q,3),sube(k-F+D-2,9))
    assert H-7*D>=64*p
    if C>=19*p:
        assert C-3*p<=q and F-max(k%3,k-9*p)>=D-2
    else:
        assert k<=41 and C<=75 and F>=D+k+3 and q>C
    tot['§4']+=1

    if K%2==0:
        continue
    i=rng.randrange(223,800)
    l=(i-9)*K//4+5
    B=i+2*l-5
    D=B+2*K
    d=(K+1)//2
    k=rng.randrange(1,comb(d,2)+1)
    C=l*(d-1)-comb(d,2)
    F=sube((i-1)*K,4)+i+l-1
    M=rng.choice((F,l-d+1))
    a=(K+2)//2
    p=sube(k,9)
    j=sube(max(0,M+8*p-F+2+2*a),8)
    assert 25*j+19*p<=C and j+p<=(K//8)*(B//14)
    assert 8*j<=M+8*p
    assert 24*j<=F-2+3*(M+8*p)-2*D
    tot['§6']+=1
print('Cotas de enteros',sorted(tot.items()))
