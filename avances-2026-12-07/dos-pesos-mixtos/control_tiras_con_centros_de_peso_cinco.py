"""Control de TCPC1 y TCPC2. Python 3.10 o posterior, sin -O."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    s=0
    for j,v in enumerate(rows[0]):
        if v:
            s+=(-1)**j*v*det([r[:j]+r[j+1:] for r in rows[1:]])
    return s


def certificado():
    archivo=Path(__file__).with_name('piezas_tiras_con_centros_de_peso_cinco.txt')
    vectores=defaultdict(list)
    celdas=0
    for linea in archivo.read_text(encoding='utf-8').splitlines():
        a,d,*filas=linea.split()
        g,b=int(a),int(d)
        W,H=g+b,len(filas)
        B=b+3
        assert H>0 and H%5==0
        inicial=[4+(g if x<=g else W)-x for x in range(1,W+1)]
        v=inicial+[B+1]
        q=Counter()
        for fila in reversed(filas):
            m=int(fila,16)
            assert 0<=m<1<<W and m&15==0
            for x in reversed(range(W)):
                v[x]=0 if m>>x&1 else 1+min(v[x],v[x+1])
                assert v[x]<=B
                q[v[x]]+=1
        assert v[:-1]==inicial
        for h in (g,b):
            for i in range(h):
                for j in range(5):
                    q[i+j]-=H//5
        assert not sum(q.values())
        assert all(q[j]==(j+1)*q[0] for j in range(5))
        vectores[g,b].append((q[0],)+tuple(q[j] for j in range(5,B)))
        celdas+=W*H
    assert set(vectores)=={(6,6),(6,7),(7,7)}
    for (g,b),U in sorted(vectores.items()):
        d=b-1
        assert gcd(*(det(T) for T in combinations(U,d)))==1
        for T in combinations(U,d-1):
            signos=[det(T+(r,)) for r in U if r not in T]
            assert not any(signos) or min(signos)<0<max(signos)
        print('par',g,b,'bandas',len(U),'dimension',d)
    print('celdas',celdas)


def deficit(c,p):
    P,Q,O,T=(c,c+p),(c+1,c),(c+p,c+1),(c+p,2*c+1)
    def distancia(x,y):
        return min(u+v-x-y for u,v in (P,Q,O,T) if u>=x and v>=y)
    q=Counter(distancia(x,y) for x in range(1,c+p+1) for y in range(1,2*c+2))
    assert max(q)<=2*c-1
    for j in range(c):
        assert (j+1)*q[0]-q[j]==3*max(0,j+1-p)-max(0,j-p)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    certificado()
    n=0
    for c in range(4,26):
        for p in range(2,c-1):
            deficit(c,p)
            n+=1
    print('pasos de deficit',n)
    print('Sin diferencias.')
