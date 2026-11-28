"""Audita D-prima con filas numeradas, contabilidad individual y monomios."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from geometry import affine, arrangements, complete


def cadenas(n, lines, count, holgura=None):
    lengths = sorted(map(len,lines), reverse=True)
    K, *sec = lengths
    if holgura is None:
        holgura = len(sec)
    J, k = max(sec)-2, n-K
    pendientes = [sum(max(0,m-1-i) for m in sec) for i in range(1,J+1)]
    inicial = list(pendientes)
    libres = [*range(1,k), *([k]*K)]
    deudas, pila = [], []
    extra = 0
    while any(pendientes):
        p = len(pendientes)
        for ordinal,(r,coste) in enumerate(deudas,1):
            mayores = len(libres)-bisect_left(libres,r+1)
            if mayores<=p:
                assert coste+mayores<=J-ordinal
        assert len(libres)>p
        valor = min(k,libres[-1-p])
        ofrecidas = [valor]
        for _ in range(p):
            valor = min(k,valor+1)
            ofrecidas.append(valor)
        ofrecidas.reverse()
        q = next((i for i,(v,h) in enumerate(zip(pendientes,ofrecidas[1:])) if v<h),p)
        fila = ofrecidas[1:1+q]+pendientes[q:]
        assert all(a>b or a==b in (k,0) for a,b in zip(fila,fila[1:]))
        assert all(v<h for v,h in zip(pendientes[q:],ofrecidas[1+q:]))

        def cobrar(f, h, compresion):
            margen = bottom+1 if compresion else h
            seleccion = [par for par in reversed(deudas) if margen<=par[0]<f]
            assert len(seleccion)>=f-h
            for par in seleccion[:f-h]:
                par[1] += 1
            count['coste_comprimido' if compresion else 'coste_salida'] += f-h

        bottom = libres[-1-p]
        if q:
            for i in range(q+1):
                cobrar(libres.pop(), ofrecidas[i], True)
            extra += ofrecidas[0]-ofrecidas[1]
        for i in range(q,p):
            v = pendientes[i]
            if v:
                for _ in range(1+(i==0)):
                    f = libres.pop(bisect_left(libres,v))
                    cobrar(f,v,False)
                    deudas.append([f,0])
        pendientes = [pendientes[i]-fila[i] for i in range(q)]
        if any(pendientes):
            area = sum(libres)+extra+sum(coste for _,coste in deudas)
            assert area==sum(pendientes)+pendientes[0]+holgura
        pila.append([a for a in fila if a])
        assert extra<=k//2
    assert all(sum(f[i] for f in pila if i<len(f))==v for i,v in enumerate(inicial))
    return pila,k


def ideal(n,k,chains,return_elements=False):
    # Guardamos el id de cada cadena al retirar ladrillos.
    piezas = [(i,1+len(c)) for i,c in enumerate(chains) if c]
    libres = n-1-sum(v for _,v in piezas)
    assert libres>=0
    piezas += [(None,1)]*libres
    gamma = set()
    for s in range(1,k+1):
        assert len(piezas)>=2 and sum(v for _,v in piezas)==n-s
        corte = 0
        for _,largo in piezas[:-1]:
            corte += largo
            gamma.update((x,y,s-1) for x in range(n-s-corte) for y in range(corte))
        if s==k: break
        cambios = [pos for pos,(i,v) in enumerate(piezas)
                   if i is not None and s in chains[i]]
        if not cambios:
            piezas.pop(next(pos for pos,(_,v) in enumerate(piezas) if v==1))
            continue
        ultimo = cambios[-1]
        for pos in reversed(cambios):
            i,v = piezas[pos]
            assert chains[i].count(s)==1 and v>=2
            piezas[pos] = (i,v-1)
            if pos!=ultimo:
                piezas.insert(pos+1,(None,1))
    por_grado = Counter(map(sum,gamma))
    for u in gamma:
        extensiones = 0
        for t in range(3):
            menor = list(u)
            menor[t]-=1
            assert u[t]==0 or tuple(menor) in gamma
            mayor = list(u)
            mayor[t]+=1
            extensiones += tuple(mayor) in gamma
        assert extensiones or sum(u)==n-3
    if return_elements:
        return gamma
    return [por_grado[i] for i in range(n-2)],len(gamma)


def directo(n,lines):
    r=n-3
    f=[0]*(r+1)
    # A es independiente en el dual cuando su complemento genera rango tres.
    # Los complementos considerados tienen como mínimo tres puntos.
    for t in range(r+1):
        f[t]=comb(n,t)-sum(comb(len(b),n-t) for b in lines if len(b)>=n-t)
    return [sum((-1)**(i-t)*comb(r-t,i-t)*f[t] for t in range(i+1)) for i in range(r+1)]


def ensayo(pts,blocks,stats,full):
    lines=complete(blocks,pts)
    n=len(pts)
    if max(map(len,lines))==n: return
    chains,k=cadenas(n,lines,stats)
    stats['tableros']+=1
    if full:
        h,numero=ideal(n,k,chains)
        assert h==directo(n,lines)
        stats['ideales']+=1
        stats['monomios']+=numero


if __name__=='__main__':
    rng=Random(462)
    stats=Counter()
    for k in range(3,8):
        for s in range(3,min(k+1,7)):
            pts,blocks=arrangements(s,k)
            ensayo(pts,blocks,stats,True)
    for q in (3,5,7,11,17,23):
        pts,blocks=affine(q)
        ensayo(pts,blocks,stats,q<=5)
        for _ in range(28):
            n=rng.randint(6,min(len(pts),82))
            subset=set(rng.sample(list(pts),n))
            ensayo(subset,[b&subset for b in blocks],stats,n<=34)
    print(dict(sorted(stats.items())))
