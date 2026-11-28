"""Revisa por incidencias la pared prescrita en el esquema de paridad."""
from itertools import accumulate,product
from collections import Counter
from random import Random
from rev_peso4 import espacio
from nbc import href


def apilar(gamma,grupos,a):
    W=sum(grupos);E={(x,y) for s in list(accumulate(grupos))[:-1] for x,y in product(range(W-s),range(s))}
    assert all((x,y) in E for x,y,z in gamma if z==0)
    return {(x,y,z+a) for x,y,z in gamma}|{(x,y,z) for x,y in E for z in range(a)}

def ensayo(w,L,A,rng):
    W=sum(w);d=W-3;e=W%2
    usados=set();grupos=[]
    candidatos=L[:];rng.shuffle(candidatos);candidatos.sort(key=lambda g:-sum(w[p] for p in g))
    for g in candidatos:
        if not usados&g and rng.random()<0.75:
            grupos.append(g);usados|=g
    grupos.extend({p} for p in range(len(w)) if p not in usados)
    grupos.sort(key=lambda g: -sum(w[p] for p in g))
    gs=[sum(w[p] for p in g) for g in grupos]
    ps=[0]+list(accumulate(gs));rem=set();extra=set()
    for g,s in zip(gs,ps):
        if g==4:rem.add((d-1-s,s,0))
        elif g==3:extra.add((d-s,s,0))
    conteo=Counter(sum(w[p] for p in g) for g in L)
    u=conteo[4];v=conteo[3]
    capa=lambda grado:{(x,y,grado-x-y) for x in range(grado+1) for y in range(grado-x+1)}
    par=lambda xyz:tuple(i%2 for i in xyz)
    subir=lambda c,i:tuple(v+(i==h) for h,v in enumerate(c))
    candidatos={c for c in capa(d-1) if par(c)==(e,0,0)}
    assert rem<=candidatos and len(rem)<=u
    rem|=set(rng.sample(sorted(candidatos-rem),u-len(rem)))
    sombra={subir(c,i) for c in rem for i in range(3)}
    assert len(sombra)==3*u
    extra-=sombra
    posibles={c for c in capa(d)-sombra if par(c) in [(1-e,0,0),(e,1,0)]}
    assert extra<=posibles and len(extra)<=v
    extra|=set(rng.sample(sorted(posibles-extra),v-len(extra)))
    G=set().union(*(capa(i) for i in range(d+1)))-sombra-rem-extra
    G=apilar(G,gs,A)
    p=len(w);LL=[l for l in L if l not in grupos]+[g|{p} for g in grupos]
    h=href([l for l in LL if len(l)>2],w+[A]);cnt=Counter(map(sum,G))
    assert [cnt[i] for i in range(W+A-2)]==h
    assert all(sum(c)==W+A-3 or any(subir(c,i) in G for i in range(3)) for c in G)
    return len(G),gs.count(4)

if __name__=='__main__':
    rng=Random(486); n=tot=g4=0
    for m in range(3,16):
        for t in range(m+1):
            w=[2]*t+[1]*(m-t)
            L=espacio(w,rng)
            if max(map(len,L))==m:continue
            g,q=ensayo(w,L,rng.randint(2,10),rng);n+=1;tot+=g;g4+=q
    print('pegados:',n,'monomios:',tot,'grupos_de_cuatro:',g4)
