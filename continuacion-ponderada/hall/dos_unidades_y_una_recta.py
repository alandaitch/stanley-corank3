"""Pila por caminos y ciclos para dos unidades externas."""
from collections import Counter,defaultdict
from itertools import accumulate,combinations
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes


def disposicion(aristas):
    vecinos=defaultdict(set)
    for i,j in aristas:
        vecinos[i].add(j);vecinos[j].add(i)
    pendientes=set(vecinos);componentes=[]
    while pendientes:
        a=next(iter(pendientes));todo={a};cola=[a]
        for x in cola:
            for y in vecinos[x]-todo:cola.append(y);todo.add(y)
        inicio=next((v for v in todo if len(vecinos[v])==1),a)
        sec=[inicio];visitados={inicio}
        for u in sec:
            for v in sorted(vecinos[u]-visitados):sec.append(v);visitados.add(v)
        assert len(sec)==len(todo);pendientes-=todo
        componentes.append(sec)
    orden=[];fin=[]
    for c in componentes:
        orden+=c;fin.append(len(orden))
    for i in fin[:-1]:orden[i-1],orden[i]=orden[i],orden[i-1]
    return orden


def rectas_orden(n,filas,rng,st):
    Z=list(range(n));U=[n,n+1];A=list(range(n+2,n+2+len(filas)));B=Z+U
    L=[set(A)];mapa={};pasivas=[];unida=None;priv=len(B)+len(A)
    for q,patron in zip(A,filas):
        if patron=='libre':pasivas.append(q);continue
        if patron=='pareja':unida=q;L.append({q,*U});continue
        usados=[];g={}
        for u,z in zip(U,patron):
            if z is None:
                z=priv;priv+=1;g[z]=[u]
            else:
                L.append({q,u,z});g[z]=[z,u]
            usados.append(z)
        mapa[q]=(usados,g)
    parejas={}
    for l in L:
        for ar in combinations(sorted(l),2):
            assert ar not in parejas;parejas[ar]=l
    L.extend(set(ar) for ar in combinations(B+A,2) if ar not in parejas)
    orden=disposicion([e for e,d in mapa.values()])
    orden=[z for z in Z if z not in orden]+orden
    r={z:i for i,z in enumerate(orden)}
    ori=sorted(mapa,key=lambda q:sorted(r[z] for z in mapa[q][0]),reverse=True)
    sec=[]
    for q in ori:
        extremos,gr=mapa[q];tab=[]
        for z in orden:
            if z in gr:tab.append(gr[z])
            elif z<n:tab.append([z])
        sec.append((q,tab))
    if unida is not None:
        if sec:
            tab=[];d=False
            for g in sec[-1][1]:
                tab.extend([ [z] for z in g if z<n])
                if set(U)&set(g) and not d:tab.append(U);d=True
        else:tab=[[z] for z in Z]+[U]
        sec.append((unida,tab))
    for q in pasivas:
        tab=[[v] for g in sec[-1][1] for v in g] if sec else [[v] for v in B]
        sec.append((q,tab))
    w=[rng.randrange(1,10) for z in Z]+[1,1]+[rng.randrange(1,10) for q in A]
    V=sum(w[:n+2]);N=V
    partes=[v for g in sec[0][1] for v in g];P=list(accumulate(w[v] for v in partes))[:-1]
    cajas=[(c,d-c,V-d) for c,d in combinations(P,2)]
    for q,tab in sec:
        P=list(accumulate(sum(w[z] for z in g) for g in tab))
        if N==V:P=P[:-1]
        assert all(any(x<=c<=N-z for c in P) for x,y,z in cajas)
        cajas=[(x,y+w[q],z) for x,y,z in cajas]+[(c,w[q],N-c) for c in P]
        N+=w[q]
    h=volumeboxes(cajas,N);assert h==ranked(L,w,set(B+A))
    st['geometrias']+=1;st['monomios']+=sum(h)
    st['sin_companero']+=sum(None in e for e in filas if not isinstance(e,str))
    st['centro_UU']+=(unida is not None)


def main():
    rng=Random(44736);st=Counter()
    for j in range(150):
        n=rng.randrange(3,17);perm=list(range(n));rng.shuffle(perm)
        # Cada U colorea un matching. Los bucles corresponderían a un grupo de tres B.
        patrones=[]
        for i in range(n):
            if i==perm[i]:continue
            z0=i if rng.randrange(5) else None;z1=perm[i] if rng.randrange(5) else None
            if z0 is not None or z1 is not None:patrones.append((z0,z1))
        if not patrones:continue
        if j%2:patrones.append('pareja')
        patrones+=['libre']*(1+j%3);rng.shuffle(patrones)
        rectas_orden(n,patrones,rng,st)
    print(dict(st))
if __name__=='__main__':main()
