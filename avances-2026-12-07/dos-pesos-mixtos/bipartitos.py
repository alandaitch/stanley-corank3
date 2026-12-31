"""Ordenar las estrellas por ciclos fundamentales. Python 3.12."""
from itertools import combinations, permutations
from collections import defaultdict, Counter


def ordenar(perms):
    n=len(perms[0])
    adj=[{} for _ in range(2*n)]
    for k,p in enumerate(perms):
        for i,y in enumerate(p):
            adj[i][n+y]=adj[n+y][i]=(k,i)
    assert all(len(row)==3 for row in adj)
    padre={}
    altura={}
    for x in range(2*n):
        if x in padre:
            continue
        padre[x]=x
        altura[x]=0
        cola=[x]
        for v in cola:
            for w in adj[v]:
                if w not in padre:
                    padre[w]=v
                    altura[w]=altura[v]+1
                    cola.append(w)
    etiquetas=Counter()
    potencia=1
    for v in range(n):
        for w,e in adj[v].items():
            if padre[v]==w or padre[w]==v:
                continue
            etiquetas[e]+=potencia
            a,b=v,w
            sa=sb=-potencia
            while a!=b:
                if altura[a]>=altura[b]:
                    etiquetas[adj[a][padre[a]]]+=sa
                    a=padre[a]
                    sa=-sa
                else:
                    etiquetas[adj[b][padre[b]]]+=sb
                    b=padre[b]
                    sb=-sb
            assert sa+sb==0
            potencia*=3
    estrellas=[sorted(row.values()) for row in adj]
    clases=defaultdict(list)
    for e in sum(estrellas[:n],[]):
        clases[etiquetas[e]].append(e)
    assert all(len({e[0] for e in grupo})==1 for grupo in clases.values())
    grupos=defaultdict(list)
    for i,es in enumerate(estrellas):
        valores=tuple(etiquetas[e] for e in es)
        assert sum(valores)==0
        grupos[valores].append(i)
    inc=defaultdict(list)
    pares=[]
    for g in grupos.values():
        assert len(g)<=2
        if len(g)==2:
            a,b=g
            arcos={etiquetas[e]:(e,f) for e,f in zip(estrellas[a],estrellas[b]) if e!=f}
            assert len(arcos)>=2
            for z in arcos:
                inc[z].append(len(pares))
            pares.append(arcos)
    orden={}
    for z in clases:
        if z in orden:
            continue
        orden[z]=sorted(clases[z])
        cola=[(z,None)]
        for r,prev in cola:
            for j in inc[r]:
                if j==prev:
                    continue
                e,f=pares[j][r]
                signo=orden[r].index(e)<orden[r].index(f)
                for s,(e,f) in pares[j].items():
                    if s==r:
                        continue
                    assert s not in orden
                    orden[s]=([f,e] if signo else [e,f])+[k for k in clases[s] if k not in (e,f)]
                    cola.append((s,j))
    num={e:i for i,e in enumerate(e for z in sorted(orden) for e in orden[z])}
    for g,h in combinations(estrellas,2):
        dif=[num[e]-num[f] for e,f in zip(g,h)]
        assert min(dif)<0<max(dif)
    return len(pares)


def intercalar(perms,k,i):
    # Sustituimos una arista por una copia de K3,3 con esa arista abierta.
    n=len(perms[0])
    out=[list(p)+[n+(j+l)%3 for j in range(3)] for l,p in enumerate(perms)]
    out[k][n],out[k][i]=out[k][i],out[k][n]
    return out


def pruebas():
    for n in range(3,7):
        uno=tuple(range(n))
        lista=[p for p in permutations(uno) if all(a!=b for a,b in enumerate(p))]
        casos=gem=0
        for p,q in combinations(lista,2):
            if all(a!=b for a,b in zip(p,q)):
                gem+=ordenar([uno,p,q])
                casos+=1
        print('Tamaño por lado',n,'ternas de emparejamientos',casos,'parejas de gemelos',gem)
    for aridad in (2,3):
        perms=[[0],[0],[0]]
        for k in range(aridad):
            perms=intercalar(perms,k,0)
        assert ordenar(perms)==1
        for j in range(1,13):
            n=len(perms[0])
            for lista in perms:
                lista.append(n)
            perms[0][0],perms[0][n]=perms[0][n],perms[0][0]
            perms=intercalar(perms,1,n)
            assert ordenar(perms)>=j+1
        print('Ramas sin arista directa',aridad,'último tamaño por lado',len(perms[0]),
              'gemelos al final',ordenar(perms))


if __name__=='__main__':
    pruebas()
