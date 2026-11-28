"""Comprueba paredes y extensiones principales sobre las tres rectas de un triángulo."""
from itertools import combinations, accumulate
from collections import Counter
from random import Random
from math import comb


def paredes(w, grupos):
    return list(accumulate(sum(w[v] for v in g) for g in grupos))[:-1]


def verifica_vector(cajas, w, lineas):
    n = sum(w)
    Q = [v for v in range(len(w)) if w[v]]
    cubiertos = set()
    Ls = []
    for linea in lineas:
        l = set(linea).intersection(Q)
        if len(l)<2: continue
        ps = set(combinations(sorted(l),2))
        assert not ps.intersection(cubiertos)
        cubiertos |= ps
        Ls.append(l)
    Ls += [set(pair) for pair in combinations(Q,2) if pair not in cubiertos]
    if not any(all(not set(b)<=l for l in Ls) for b in combinations(Q,3)):
        assert not cajas
        return 0
    numerador = Counter({0:1})
    for l in Ls:
        numerador[n-sum(w[v] for v in l)]-=1
    for v in Q:
        numerador[n-w[v]]+=sum(v in l for l in Ls)-1
    alturas={}
    for x,y,z in cajas:
        assert x+y+z==n and min(x,y,z)>0
        for i in range(x):
            for j in range(y):
                alturas[i,j] = max(alturas.get((i,j),0), z)
    dif=Counter()
    for (i,j),z in alturas.items():
        dif[i+j]+=1
        dif[i+j+z]-=1
    h=list(accumulate(dif[d] for d in range(n-2)))
    assert h==[sum(a*comb(d-k+2,2) for k,a in numerador.items() if k<=d) for d in range(n-2)]
    return sum(h)


def montar(w, bloques):
    corte=list(accumulate(w[3:]))[:-1]
    W=sum(w[3:])
    base=[(x,y-x,W-y) for x,y in combinations(corte,2)]
    # El primer miembro del par recibe el prefijo en su pared respectiva.
    planos=[(1,2),(0,2),(0,1)]
    cajas=[]
    def produce(u):
        if min(u)>0:cajas.append(tuple(u))
    special=w[:3]
    if W==0:produce(special)
    def insertar(retirar, lados):
        caja=list(special)
        for idx, ancho in lados:
            if ancho<=0:return
            caja[idx]+=ancho
        if any(special[i]==0 for i in retirar):return
        produce(caja)
    for u in base:insertar([],list(enumerate(u)))
    for i,(x,y) in enumerate(planos):
        cortes=paredes(w,bloques[i])
        for u in base:
            assert any(u[x]<=c<=W-u[y] for c in cortes), (w,i,u,cortes)
        for c in cortes:insertar([i],[(x,c),(y,W-c)])
        insertar([x,y],[(i,W)])
    # Recta (i,i+1) con normal i. El tercer centro mide el prefijo.
    libres=[]
    for i,(x,y) in enumerate(planos):
        otro=(i+2)%3
        grupos=bloques[i] if otro==x else bloques[i][::-1]
        singles=[[v] for g in grupos for v in g]
        libres.append([[otro],*singles,[i,(i+1)%3]])
    return cajas, libres


def correr(w, grupos, lineas, extensiones, rng):
    cajas, libres=montar(w, grupos)
    rectas=[{i,(i+1)%3} for i in range(3)]
    mon=verifica_vector(cajas,w,[*lineas,*rectas])
    for i,a in extensiones:
        otro=(i+2)%3
        y=(i+1)%3
        c=paredes(w,libres[i])
        W=sum(w)
        for u in cajas:
            assert any(u[otro]<=t<=W-u[y] for t in c)
        # Todas las cajas superiores se trasladan en la dirección i.
        altas=[tuple(z+(a if j==i else 0) for j,z in enumerate(u)) for u in cajas]
        for t in c:
            u=[0,0,0];u[i]=a;u[otro]=t;u[y]=W-t
            if min(u)>0:altas.append(tuple(u))
        cajas=altas
        v=len(w)
        for j in range(3):
            if i==j:
                next(g for g in libres[j] if i in g and y in g).append(v)
            elif i==(j+2)%3:
                libres[j].insert(0,[v])
            else:
                libres[j].append([v])
        w.append(a)
        rectas[i].add(v)
        mon+=verifica_vector(cajas,w,[*lineas,*rectas])
    return mon


def ensayo(rng,n,con_parejas):
    if not con_parejas:
        w=[rng.randint(0,5) for _ in range(3)]+[rng.randint(1,6) for _ in range(n)]
        v=list(range(3,3+n))
        grupos=[[[t] for t in v] for _ in range(3)]
        lineas=[]
    else:
        w=[rng.randint(1,5) for _ in range(n+3)]
        w[3]=max(w[3:])+1;w[-1]=max(w[3:])+1
        v=list(range(3,3+n)); ocupadas=set(); grupos=[];lineas=[]
        for normal in range(3):
            # Con normal Y se usan parejas adyacentes. Con normal X se recorre al revés.
            orden=list(reversed(v)) if normal==0 else v
            j=0; gs=[]
            while j<n:
                distancia=1 if normal==1 else rng.randint(1,4)
                otro=j+distancia
                if otro<n and rng.randrange(3) and frozenset((orden[j],orden[otro])) not in ocupadas:
                    par=[orden[j],orden[otro]];gs.append(par);ocupadas.add(frozenset(par))
                    lineas.append([normal,*par])
                    gs.extend([[orden[k]] for k in range(j+1,otro)])
                    j=otro+1
                else:gs.append([orden[j]]);j+=1
            # Para YZ la coordenada natural hacia atrás es Z.
            grupos.append(gs[::-1] if normal==0 else gs)
    ext=[(rng.randrange(3),rng.randint(1,5)) for _ in range(6)]
    return correr(w,grupos,lineas,ext,rng)


def main():
    R=Random(87623);s=Counter()
    for r in range(130):
        for b in (0,1):
            n=R.randint(4,11) if b else R.randrange(8)
            s['monomios']+=ensayo(R,n,b)
            s['triangulos']+=1;s['extensiones']+=6
    print(dict(s))

if __name__=='__main__':main()
