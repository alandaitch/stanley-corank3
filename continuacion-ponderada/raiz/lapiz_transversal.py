"""Reconstruye dos paredes con primer grupo común para un lápiz y su transversal."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from tres_rectas_libres import verifica_vector


def corte(w,grupos):
    n=sum(w)
    return [a for a in list(accumulate(sum(w[i] for i in g) for g in grupos))[:-1] if 0<a<n]


def comprobar(cajas,w,G,i):
    W=sum(w); c=corte(w,G)
    assert all(any(u[1-i]<=t<=W-u[2] for t in c) for u in cajas)


def agregar(cajas,w,G,i,peso):
    comprobar(cajas,w,G,i)
    alt=[tuple(x+(peso if k==i else 0) for k,x in enumerate(u)) for u in cajas]
    for t in corte(w,G):
        caja=[0,0,sum(w)-t];caja[i]=peso;caja[1-i]=t
        if min(caja)>0: alt.append(tuple(caja))
    return alt


def caso(rng, comprobar_todo):
    # Los dos auxiliares sobre L representan la especialización a pesos cero.
    w=[rng.randint(1,8),0,0];Gx=[[0],[1,2]];Gy=[[0],[1],[2]]
    apices=[];L={1,2};rayos=[];mon=0;pasos=0
    for _ in range(rng.randint(3,13)):
        v=len(w);a=rng.choice([0,1,2,3,4,8,19])
        if not comprobar_todo: a*=rng.randint(100,800)
        apices=agregar(apices,w,Gx,0,a)
        w.append(a);L.add(v);next(g for g in Gx if 1 in g).append(v)
        Gy[0].append(v)
        comprobar(apices,w,Gy,1)
        R={0,v};rayos.append(R)
        if comprobar_todo:mon+=verifica_vector(apices,w,[L,*rayos])
        for _ in range(rng.randrange(6)):
            u=len(w);d=rng.randint(1,9) if comprobar_todo else rng.randint(1,10007)
            apices=agregar(apices,w,Gy,1,d)
            Gy[0].append(u);Gx.insert(1,[u]);w.append(d);R.add(u)
            comprobar(apices,w,Gx,0)
            if comprobar_todo:mon+=verifica_vector(apices,w,[L,*rayos])
            pasos+=1
        Gy[:1]=[[x] for x in Gy[0]]
        assert Gy[0]==[0] and Gx[0]==[0]
        comprobar(apices,w,Gy,1)
    return mon,pasos


def main():
    rng=Random(4481);stats=Counter()
    for i in range(100):
        m,q=caso(rng,i<30);stats['monomios']+=m;stats['puntos agregados al lapiz']+=q
        stats['incidencias']+=1
    print(dict(stats))

if __name__=='__main__':main()
