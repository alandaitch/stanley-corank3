"""Control de piezas, bandas con bordes irregulares y recuentos de incidencias."""
from collections import Counter
from math import comb
from pathlib import Path
from random import Random
from itertools import combinations
import re

def hist(tab):
    dist = {}
    for y,r in enumerate(tab):
        for x in reversed(range(len(r))):
            dist[x,y] = (1+min(dist.get((x+1,y),9),dist.get((x,y-1),9)) if int(r[x]) else 0)
            assert 0<=dist[x,y]<=3
    c=Counter(dist.values())
    return [c[1],c[2],c[3]],dist

def datos():
    s=Path(__file__).with_name('COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md').read_text()
    piezas={}
    cambios={}
    for k,tupla,filas in re.findall(r'^([a-i]) \(([-0-9,]+)\) ([0-3 ]+)$',s,flags=re.M):
        p=filas.split()
        assert len(p)==24 and all(len(f)==6 for f in p)
        h,d=hist(p)
        for y,f in enumerate(p):
            assert int(f[0])>=y%4-1 and int(f[-1])<=y%4+1
            assert all(d[x,y]==int(c) for x,c in enumerate(f))
        assert max(p[0])<='1'
        cambios[k]=[v-36 for v in h]
        assert cambios[k]==list(map(int,tupla.split(',')))
        piezas[k]=p
    metas=set()
    for tupla,suma in re.findall(r'^ \(([-0-9,]+)\)&([a-i+2-4]+)',s,flags=re.M):
        t=tuple(map(int,tupla.split(',')))
        assert sum(map(abs,t))==1
        metas.add(t)
        lista=''.join(e[-1]*int(e[:-1] or 1) for e in suma.split('+'))
        assert len(lista)<=8 and tuple(sum(cambios[p][i] for p in lista) for i in range(3))==t
    assert len(piezas)==9 and len(metas)==6
    print('Piezas',len(piezas),'ajustes',len(metas))
    return piezas,cambios

def bandas():
    p,delta=datos()
    rng=Random(1037)
    cuenta=Counter()
    for w in range(6,101):
        for borde in [False,True]:
            if borde and w<10:
                continue
            h=5*24
            anchos=[w+rng.randrange(12) if borde else w for _ in range(h)]
            for i in range(0,h,24):
                anchos[i]=w
            old=[str(i%4)*w+'0'*(anchos[i]-w) for i in range(h)]
            new=old.copy()
            adjust=[0]*3
            modificados=set()
            for y in range(0,h,24):
                for x in range(0,w-5-3*borde,7):
                    k=rng.choice(list(p))
                    cuenta['trozos']+=1
                    for i in range(3):
                        adjust[i]+=delta[k][i]
                    for i,r in enumerate(p[k]):
                        new[y+i]=new[y+i][:x]+r+new[y+i][x+6:]
                        modificados.update((j,y+i) for j in range(x,x+6))
            hh,a=hist(old)
            ht,b=hist(new)
            assert [z-v for z,v in zip(ht,hh)]==adjust
            assert all(b[q]==v for q,v in a.items() if q not in modificados)
            cuenta['celdas']+=len(b)
            cuenta['acortadas']+=sum(v!=int(old[y][x]) for (x,y),v in a.items())
    print('Uniones',dict(cuenta))

def incidencias():
    rng=Random(4567)
    cnt=0
    for m in range(9,22):
        for _ in range(120):
            a=[rng.randint(1,4) for _ in range(m)]
            # Familia de rectas disjuntas y todas las parejas que faltan.
            lines=[]
            i=0
            while i<m-1:
                j=min(m,i+rng.randint(2,6))
                lines.append(set(range(i,j)))
                i=j
            for i,j in combinations(range(m),2):
                if not any(i in l and j in l for l in lines):
                    lines.append({i,j})
            n=sum(a)
            v=[sum(a[i] for i in l) for l in lines]
            e=[sum(a[i]>=3 for i in l) for l in lines]
            f=Counter()
            for i,x in enumerate(a):
                f[x]+=sum(i in l for l in lines)-1
            def h(j):
                return comb(j+2,2)-sum(comb(j+2-n+w,2) for w in v if j>=n-w)+sum(z*comb(j+2-n+x,2) for x,z in f.items() if j>=n-x)
            T,Y,Z,H,A=map(h,range(n-3,n-8,-1))
            J=Y-T
            C=Z-Y
            k=H-Z
            d=H-A
            D=sum(w>5 and not g for w,g in zip(v,e))
            L=v.count(3)+sum(w==5 and not g for w,g in zip(v,e))
            s=sum(w==4 and g==1 for w,g in zip(v,e))
            V=v.count(4)-s
            R=sum(w==5 and max(a[i] for i in l)==4 for w,l in zip(v,lines))
            X=f[1]-s-L-R
            tau=1-sum(x>=3 for x in a)+sum(max(0,g-1) for g in e)
            assert J-C==L+V+D-tau and 2*T-J==f[1] and C==2*k+s+V+d-f[4]
            assert 2*H==12*(k-R)+8*R+X+4*L+6*s+8*V+5*(d+R-f[4])+3*(D-tau)
            cnt+=1
    print('Identidades',cnt)

if __name__=='__main__':
    bandas()
    incidencias()
