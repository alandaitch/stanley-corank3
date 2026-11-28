"""Construye certificados ponderados para polígonos de rectas largas."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from nbc import href


def escalera(partes,w):
    cortes=list(accumulate(sum(w[p] for p in g) for g in partes))
    W=cortes[-1]
    return {(x,y) for c in cortes[:-1] for x in range(W-c) for y in range(c)}


def apilar(E,G,a):
    assert all((x,y) in E for x,y,z in G if z==0)
    return {(x,y,z) for x,y in E for z in range(a)} | {(x,y,z+a) for x,y,z in G}


def inicio(orden,w):
    G=set()
    for i in reversed(range(len(orden)-2)):
        partes=[[v] for v in orden[i+1:]]
        G=apilar(escalera(partes,w),G,w[orden[i]])
    return orden[0],partes,G


def nuevo(x,recta,y,partes,G,w):
    Lprev=set(recta)-{x}
    # En la fila vieja de y, todos los puntos de Lprev menos y forman una parte.
    assert y in Lprev
    grupos=[]
    for C in partes:
        if Lprev.intersection(C):
            assert set(C)==Lprev-{y}
            grupos.append([y,*C])
        else:
            grupos.extend([q] for q in C)
    return x,grupos,apilar(escalera(grupos,w),G,w[x])


def revisar(libres,extras,rng,stats):
    # Se usan lineas consecutivas i, con uniones p_(i-1) y p_i.
    s=len(libres)
    proximo=s
    ls=[]
    for i,c in enumerate(libres):
        nuevos=list(range(proximo,proximo+c));proximo+=c
        ls.append(nuevos)
    orden=[s-1]+[v[0] for v in ls[:-1]]+list(range(proximo,proximo+extras))
    n=proximo+extras
    pesos=[rng.randint(1,4) for _ in range(n)]
    if len(orden)==2: raise ValueError('el polígono requiere tres rectas')
    state=inicio(orden,pesos)
    rectas=[]
    for i,V in enumerate(ls):
        ini={i-1 if i else s-1,V[0]} if i<s-1 else {s-1,s-2}
        llegan=V[1:]+[i] if i<s-1 else V[:]
        for x in llegan:
            ini.add(x)
            state=nuevo(x,ini,*state,pesos)
        rectas.append(ini)
    assert all(len(l&m)<=1 for l,m in combinations(rectas,2))
    G=state[-1]
    h=Counter(map(sum,G))
    assert [h[i] for i in range(sum(pesos)-2)]==href(rectas,pesos)
    for x,y,z in G:
        assert x==0 or (x-1,y,z) in G
        assert y==0 or (x,y-1,z) in G
        assert z==0 or (x,y,z-1) in G
        assert x+y+z==sum(pesos)-3 or any(v in G for v in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
    stats['casos']+=1
    stats['monomios']+=len(G)
    stats['mayor_poligono']=max(stats['mayor_poligono'],s)
    stats['mayor_recta']=max(stats['mayor_recta'],max(map(len,rectas)))


if __name__=='__main__':
    rng=Random(834107);stats=Counter()
    for s in range(3,10):
        for _ in range(4):
            revisar([rng.randint(1,3) for _ in range(s)],rng.randint(0,2),rng,stats)
    print(dict(stats))
