"""Control de franjas y contactos por columnas, Python 3."""
from collections import Counter
from itertools import product
from random import Random

def piezas():
    a='00000 00111 11222 22210 21021 21002'.split()[::-1]
    b='101000 212111 210222 021210 121021 221002'.split()[::-1]
    for n in range(6,12):
        base=[str(2-i%3)*n for i in range(6)]
        piezas=[base,[s[:-5]+t for s,t in zip(base,a)],[s[:-6]+t for s,t in zip(base,b)]]
        for j in [0,3]:
            piezas.append([s[:-2]+'10' if j<=i<j+3 else s for i,s in enumerate(base)])
        for rows,(d,u) in zip(piezas,[(0,0),(0,-1),(1,1),(-2,1),(-2,1)]):
            c=Counter(''.join(rows))
            assert c['1']==2*n+u and c['2']==2*n+d
            assert all(s[0]!='0' or i%3 for i,s in enumerate(rows))
            assert all(s[-1]!='2' or i%3==0 for i,s in enumerate(rows))
            assert '2' not in rows[-1]
            yield rows

def unir():
    paneles=list(piezas())
    celdas=0
    for l,r in product(paneles,repeat=2):
        rows=[a+b for a,b in zip(l,r)]*2
        tab={(i,j):int(c) for j,s in enumerate(rows) for i,c in enumerate(s)}
        for (i,j),v in tab.items():
            if v:assert v==1+min(tab.get((i+1,j),8),tab.get((i,j+1),8))
        celdas+=len(tab)
    print('Ajustes de BA en pares repetidos',len(paneles)**2,'celdas',celdas)

def ensayo(W,c,A):
    K=W-max(c,default=0)
    assert K>=1000
    c=sorted(x for x in c if x>int(A))
    huecos=W-sum(c)
    e=int(A and huecos==1)
    if A:
        q=(huecos-e)%2
        v=[2]*((huecos-e-3*q)//2)+[3]*q
    else:v=[1]*huecos
    orden=[(x,True) for x in v]+[(x,False) for x in c]
    alturas=[]
    for i,(w,z) in enumerate(orden):
        h=W-len(alturas)
        alturas.extend([h if z else h-w]*w)
        if i==0 and e:alturas.append(h-w)
    assert len(alturas)==W
    grupos=[]
    suma=0
    espera=[]
    for i,(w,z) in enumerate(orden):
        if w>=6:break
        espera.append((w+e*(i==0),w+e*(i==1),z))
        suma+=w
        if suma>=6:
            grupos.append(espera)
            espera=[]
            suma=0
    if espera and grupos:
        grupos[-1]+=espera
        espera=[]
    for i,(w,z) in enumerate(orden):
        if w<6:continue
        grupos.append(espera+[(w+e*(i==0),w+e*(i==1),z)])
        espera=[]
    assert not espera and len(grupos)>1
    geom=[(sum(x for x,y,z in g),sum(y for x,y,z in g),len(g)>1 or g[0][2]) for g in grupos]
    assert min(min(x,y) for x,y,z in geom)>=6
    v=W
    orig=fijas=libres=0
    prev=W
    for i,(w,h,z) in enumerate(geom):
        v-=h
        if v:
            _,hp,zp=geom[i+1]
            f=min(n for n in range(6,v+1) if (v-n)%12==0 and (not zp or n>=hp))
            assert f<=27
        else:f=0
        libre=v-f
        # El grupo anterior no puede ver interiores desde sus bloques.
        # Sus celdas fijas tampoco pueden apuntar a un bloque actual.
        if i and z:assert prev<=v
        assert prev>=libre
        prev=libre
        ix=orig
        b=v+h
        for l,m,propio in grupos[i]:
            b-=m
            alto=b+m*propio
            assert all(a==alto for a in alturas[ix:ix+l])
            ix+=l
        assert ix-orig==w
        fijas+=sum(alturas[orig:ix])-w*libre
        orig=ix
        anchos=[6]*(w//6-1)+[6+w%6]
        assert all(6<=a<=11 for a in anchos)
        libres+=(libre//12)*sum(12*a for a in anchos)
    assert fijas+libres==sum(alturas)
    assert orig==W and fijas<=50*K
    return len(grupos),fijas,libres

def geometria():
    rng=Random(379)
    perfiles=[(1000,[]),(1001,[1]*1001),(1006,[6]+[1]*999),
              (2000,[1000,999]),(2001,[1001,994,5]),(3000,[2000,995,2,2])]
    for _ in range(300):
        B=rng.randrange(0,5001)
        W=B+rng.randint(1000,5000)
        c=[B] if B else []
        libre=W-B
        for _ in range(500):
            if not libre or not B:break
            t=rng.randint(1,min(B,libre,rng.choice([5,12,80,250])))
            c.append(t);libre-=t
        perfiles.append((W,c))
    sal=[ensayo(w,c,A) for w,c in perfiles for A in (True,False)]
    print('Tableros',len(sal),'grupos, celdas fijas y libres',*map(sum,zip(*sal)))

def margenes(K):
    return [50*K-43*(K+5)-6*(K+1),6*5000*K-60*K-4-132*225*K,
            62*K-60*K-12-9*132,120*K-10*K-4-4*132-100*K,
            2*K-1-K-1-529,65*K-62*K-4*529-30,
            64*K-10*K-1-50*K-4*132-21*132,
            3*(100*K-10*K-50*K-25*132)-64*K,2*74936*K-132*1000*K,
            (225*K*12-20*K)-2*(K+1),398*K-16*24*K]

def cotas():
    a,b=margenes(1000),margenes(1001)
    assert all(y>=x>=0 for x,y in zip(a,b))
    assert 2200000000-120000*17503>0
    print('Desigualdades afines y umbral',len(a)+1)
unir()
geometria()
cotas()
