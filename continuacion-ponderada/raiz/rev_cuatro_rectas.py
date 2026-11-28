"""Audita cuatro rectas usando cajas de anchuras y un recuento por líneas."""
from itertools import combinations, accumulate
from random import Random
from collections import Counter
from tres_rectas_libres import verifica_vector, paredes


def caso(R, concurrente):
    # Tres centros y puntos del cuarto lado. Los pesos cero indican encuentros ausentes.
    z = 0 if concurrente else None
    m = R.randint(4,8)
    w = [R.randint(1,5) for _ in range(3+m)]
    Q = list(range(3,3+m))
    lados = [{0,1},{1,2},{2,0}]
    cuarta = set(Q)
    if z is not None:
        cuarta.add(z)
        lados[1].add(Q[0]); w[Q[0]]=R.randrange(5)
    else:
        for i in range(3):
            lados[i].add(Q[i])
            w[Q[i]]=R.randrange(5)
    W=sum(w[v] for v in Q)
    # En el plano normal i se usa r=i+2 como prefijo, j=i+1 como sufijo.
    C=[]; frentes=[]
    for i in range(3):
        j,r=(i+1)%3,(i+2)%3
        g0=sorted((lados[r]&set(Q)))
        gf=sorted((lados[i]&set(Q)))
        orden=g0+[u for u in Q if u not in g0+gf]+gf
        if i==z:
            cortes=[]
        else:
            cortes=sorted({c for c in list(accumulate(w[u] for u in orden))[:-1] if 0<c<W})
        C.append(cortes)
        # Si i está sobre la cuarta, la proyección alta de la propia pared es vacía.
        frentes.append([[r],*([u] for u in orden if u not in gf),[i,j,*gf]])
    cajas=[]
    for i,cortes in enumerate(C):
        j,r=(i+1)%3,(i+2)%3
        for c in cortes:
            h=w[:3];h[r]+=c;h[j]+=W-c
            if min(h)>0:cajas.append(tuple(h))
    for i in range(3):
        r=(i+2)%3
        g=sum(w[u] for u in lados[i]&set(Q))
        # La región de dos índices bajos continúa por alguna pared si g>0.
        h=w[:3];h[r]+=W-g
        if min(h)>0:cajas.append(tuple(h))
    def maximales(cxs):
        return set(u for u in cxs if not any(u!=v and all(a<=b for a,b in zip(u,v)) for v in cxs))
    cajas=maximales(cajas)
    mon=verifica_vector(cajas,w,[*lados,cuarta])
    for rep in range(8):
        i=R.randrange(3)
        j,r=(i+1)%3,(i+2)%3
        # Al final agregamos genéricos refinando en individuales toda la partición vigente.
        generico=rep>=6
        if generico:frentes[i]=[[v] for g in frentes[i] for v in g]
        cortes=paredes(w,frentes[i]);n=sum(w);d=R.randint(1,6)
        assert all(any(u[r]<=c<=n-u[j] for c in cortes) for u in cajas)
        altas={tuple(x+(d if k==i else 0) for k,x in enumerate(u)) for u in cajas}
        for c in cortes:
            if c in (0,n):continue
            h=[0]*3;h[r]=c;h[j]=n-c;h[i]=d;altas.add(tuple(h))
        cajas=altas;v=len(w)
        if not generico:lados[i].add(v)
        for eje in range(3):
            if eje==i:
                if generico: frentes[eje].append([v])
                else: next(g for g in frentes[eje] if i in g and j in g).append(v)
            elif (eje+2)%3==i: frentes[eje].insert(0,[v])
            else: frentes[eje].append([v])
        w.append(d)
        mon+=verifica_vector(cajas,w,[*lados,cuarta])
    return mon

def main():
    R=Random(57093)
    res=Counter()
    for concurrencia in (False,True):
        for _ in range(100):
            res['monomios']+=caso(R,concurrencia)
            res['iniciales']+=1;res['incorporaciones']+=8
    print(dict(res))

if __name__=='__main__':main()
