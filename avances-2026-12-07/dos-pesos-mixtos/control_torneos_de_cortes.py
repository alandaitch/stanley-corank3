"""Comprobación de Torneos de cortes. Python 3.12, sin -O, sin dependencias."""
from collections import defaultdict
from functools import cache
from itertools import combinations,product

def ordenar(seq):
    return tuple(sorted(seq,reverse=True))

def composicion(K,b):
    extremos=[0]+[i for i in range(1,K) if b>>(i-1)&1]+[K]
    return tuple(v-u for u,v in zip(extremos,extremos[1:]))

def opciones(K):
    d=defaultdict(list)
    for b in range(1<<(K-1)):d[ordenar(composicion(K,b))].append(b)
    return dict(sorted(d.items()))

def familias(K,n0,d):
    usados=defaultdict(set)
    def admite(b,c):
        return not (c & ~(b | (b>>1) | (1<<(K-2))))
    def elegir(resto,tomados):
        if not resto:return tomados
        p,*cola=resto
        for b in d[p]:
            if all(admite(b,c) or admite(c,b) for c in tomados.values()):
                r=elegir(cola,{p:b,**tomados})
                if r:return r
    for p in d:
        l=len(p)
        grupo=[q for q in d if q==p or (len(q)>=l and
              sum(max(0,x-len(q)) for x in p)<=K-n0 and
              sum(max(0,x-l) for x in q)<=K-n0)]
        r=elegir(sorted(grupo,key=lambda q:len(d[q])),{})
        assert r and set(r)==set(grupo)
        for q,b in r.items():
            fila=composicion(K,b)
            assert ordenar(fila)==q
            usados[q].add(fila)
        assert all(admite(b,c) or admite(c,b) for b,c in combinations(r.values(),2))
    return usados

# Histogramas empaquetados en base 64. Se cuentan a lo sumo 45 celdas.
def aporte(fila):
    s=sum(fila)
    out=0
    for x in fila:
        s-=x
        for i,j in product(range(x),range(s)):out+=1<<(6*(i+j))
    return out

def transversales(f):
    pts=[(i,x) for i,grupo in enumerate(f) for x in grupo]
    n=len(pts)
    aristas=[ordenar((s,t)) for ((i,s),(j,t)) in combinations(pts,2) if i!=j]
    tipos=sorted(set(aristas))
    cuentas=tuple(aristas.count(z) for z in tipos)
    def gastos(fila):
        pares=[ordenar(a) for a in combinations(fila,2)]
        return tuple(pares.count(z) for z in tipos)
    posibles={ordenar(w for i,w in grupo)
              for m in range(3,len(f)+1) for grupo in combinations(pts,m)
              if len({i for i,w in grupo})==m}
    largas=[(p,gastos(p),aporte(p)) for p in sorted(posibles,key=len,reverse=True)]
    hist=set()
    def buscar(j,c,val,tope):
        hist.add(val+sum(i*aporte(v) for i,v in zip(c,tipos)))
        for h in range(j,len(largas)):
            p,r,d=largas[h]
            if len(p)>tope or any(t>i for t,i in zip(r,c)):continue
            buscar(h,tuple(i-t for i,t in zip(c,r)),val+d,min(tope,n+1-len(p)))
    buscar(0,cuentas,0,n)
    return hist

def requeridos(p,n0):
    casos=set()
    for partes in product(*(opciones(j) for j in p)):
        if sum(map(len,partes))>=n0:casos.add(ordenar(partes))
    meta=set()
    for f in casos:meta.update(transversales(f))
    area=sum(a*b for a,b in combinations(p,2))
    assert area<=45
    assert all(sum(h>>(6*i)&63 for i in range(10))==area for h in meta)
    return {h&~63 for h in meta}

@cache
def tableros(p):
    h=[]
    s=sum(p)
    for v in p:
        s-=v
        if s:h.extend([s]*v)
    if not h:return {0}
    # Los cuatro bits de la columna x empiezan en el bit 4x.
    # A falta de vecina se asigna valor 15. La edad real nunca pasa de 8.
    states={(0,0)}
    for z in range(max(i+y for i,y in enumerate(h))-1,-1,-1):
        for x in range(min(z,len(h)-1)+1):
            if z-x>=h[x]:continue
            up=z-x+1<h[x]
            right=x+1<len(h) and z-x<h[x+1]
            if not up and not right:continue
            nuevo=set()
            for s,v in states:
                i=min((s>>(4*x))&15 if up else 15,(s>>(4*x+4))&15 if right else 15)+1
                t=s&~(15<<(4*x))
                nuevo.add((t,v))
                nuevo.add((t+(i<<(4*x)),v+(1<<(6*i))))
            states=nuevo
        # La diagonal z-1 como máximo consultará la columna z.
        states={(s&((1<<(4*(z+1)))-1),v) for s,v in states}
    return {v for s,v in states}

print('K n0 particiones composiciones pares')
for K,n0 in enumerate((6,6,6,8,10),6):
    d=opciones(K)
    usados=familias(K,n0,d)
    casos=0
    for p in d:
        metas=requeridos(p,n0)
        assert metas and usados[p]
        for f in sorted(usados[p]):
            # Al invertir los rayos se traspone el tablero.
            assert metas<=tableros(min(f,f[::-1]))
            casos+=len(metas)
    print(K,n0,len(d),sum(map(len,usados.values())),casos,flush=True)
