"""Unión de sombras por MCD, con particiones de rayos en planos afines finitos."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from pisos_intactos import probar


def poligonos(caras,b,h,rng):
    # Elegimos los intervalos tomando sus puntos reales, antes de calcular los MCD.
    vertical=b*((h+b-1)//b)
    diagonal=vertical+1
    horizontal=vertical+2*b-1
    rutas=[]
    def tramo(x,y,dx,dy,a,b):return [(x+dx*j,y+dy*j) for j in range(a,b+1)]
    for i in range(caras+1):
        x,y=-diagonal*i,(vertical+diagonal)*i
        rutas.append(tramo(x,y,1,0,0,horizontal))
        if i==caras:continue
        rutas.append(tramo(x+horizontal,y,0,1,1,vertical))
        rutas.append(tramo(x+horizontal,y+vertical,-1,1,1,diagonal-1))
        rutas.append(tramo(x-diagonal,y+vertical+diagonal,0,-1,1,vertical))
        rutas.append(tramo(x,y,-1,1,1,diagonal-1))
    grupos=[t[k:k+b] for t in rutas for k in range(0,len(t),b)]
    assert all(len(g)==b for g in grupos)
    return grupos,(horizontal,vertical)


def grafos(partes,caras,K,t,rng):
    b=max(set(partes),key=partes.count)
    quedan=Counter(partes)
    piezas=[];origenes=[];totales=[]
    for i in range(t):
        pp,fin=poligonos(caras if i==0 else 1,b,5*K+1,rng)
        quedan[b]-=len(pp);assert quedan[b]>=0
        piezas.append(pp);origenes.append(fin);totales.append(0)
    tail=list(quedan.elements());rng.shuffle(tail)
    for h in tail:
        i=min(range(t),key=totales.__getitem__)
        x,y=origenes[i]
        piezas[i].append([(x+totales[i]+j,y) for j in range(1,h+1)])
        totales[i]+=h
    assert sum(len(g) for p in piezas for g in p)==sum(partes)
    return piezas


def main():
    rng=Random(141638);st=Counter()
    for q in (3,5,7):
        for repetir in range(2):
            pesos=[1+repetir,2,3]
            # Tres puntos antiguos independientes reciben grupos de tres direcciones distintas.
            # Cada bloque es una restricción de AG(2,q); parejas entre bloques quedan ordinarias.
            rayos=[[] for p in pesos];internas=Counter();r=0
            for _ in range(18000//(q*q)):
                pts=[(x,y) for x in range(q) for y in range(q) if rng.random()>.16]
                r+=len(pts)
                for t in range(q+1):
                    gr=Counter(x if t==q else (y-t*x)%q for x,y in pts)
                    if t<3:rayos[t].extend(gr.values())
                    else:internas.update(h for h in gr.values() if h>=3)
            # Dos puntos nuevos adicionales comparten una recta antigua.
            r+=2
            frescas=[pesos[0]+pesos[1]+2,pesos[0]+pesos[2],pesos[1]+pesos[2]]
            rayos[2]+=[1,1]
            n=r+sum(pesos);d=n-3
            H=max([*frescas,*[a+max(m) for a,m in zip(pesos,rayos)],q])
            h=internas.copy();h[2]=comb(n,2)-sum(comb(s,2)*t for s,t in h.items())
            libres,_=probar(n,h,C=2)
            mod=n+3;ysig=2*H;ancho=0;muchos=[];formula=Counter(frescas)
            for a,items in zip(pesos,rayos):
                formula.update(a+h for h in items)
                formula[a]-=len(items)+1
                for p in grafos(items,2,H,2,rng):
                    st['componentes']+=1
                    cells=[v for g in p for v in g]
                    assert len(cells)==len(set(cells))
                    xmin=min(x for x,y in cells);ymin=min(y for x,y in cells)
                    xmax=max(x for x,y in cells);ymax=max(y for x,y in cells)
                    ancho=max(ancho,xmax-xmin+2*H)
                    for g in p:
                        xyz=[(x-xmin+2*H,y-ymin+ysig,d-a+2-(x-xmin+2*H)-(y-ymin+ysig)) for x,y in g]
                        ra=tuple(map(min,zip(*xyz)))
                        assert all(v>=0 for v in ra)
                        peso=n-sum(ra)
                        assert peso==len(g)+a
                        muchos.append((ra[0]*mod+ra[1],peso))
                    ysig+=ymax-ymin+4*H+1
            for s in frescas:
                muchos.append((2*H*mod+ysig,s));ysig+=4*H+1
            assert ancho+2*H<libres-ysig-2*H
            ant=None
            for j in range(H-1):
                F=set()
                for centro,s in muchos:
                    z=s-3-j
                    for x in range(z+1):
                        for y in range(z-x+1):F.add(centro+x*mod+y)
                assert len(F)==sum(n*comb(s-1-j,2) for s,n in formula.items() if s>=j+3)
                if ant is not None:assert F=={u for u in ant if u+1 in ant and u+mod in ant}
                ant=F;st['monomios perdidos']+=len(F)
            assert not ant
            st['geometrías']+=1;st['grupos verificados']+=sum(map(len,rayos))
            st['rectas no ordinarias del fondo']+=sum(internas.values())
    print(dict(st))


if __name__=='__main__':main()
