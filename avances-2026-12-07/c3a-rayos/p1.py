"""P1 mediante intercambio de anfitriones. El consumidor valida los cortes.
Ningún humano revisó este código.
"""
from itertools import permutations


def propuestas(g,a):
    out=[]
    T=g.R[:3]
    if len(g.R)!=5 or not any(set(T)<=l for l in g.lines):
        return out
    def centro(i,j):
        return next((u for u in g.L if any({i,j,u}<=l for l in g.lines)),None)
    X=centro(T[0],T[1])
    Y=centro(*g.R[3:])
    for d,e in permutations(g.R[3:]):
        D={i:centro(d,i) for i in T}
        E={i:centro(e,i) for i in T}
        cruces=set(D.values()) & set(E.values())
        if None in {X,Y,*D.values(),*E.values()} or len(cruces)>1 or (X==Y and cruces):
            continue
        for o in permutations(T):
            i,j,k=o
            plantillas=[]
            if not cruces:
                for izq1,izq2 in ((a[D[j]]>a[D[i]],a[D[k]]>a[D[j]]),(False,False)):
                    izq=[D[t] for t,b in [(j,izq1),(k,izq2)] if b]
                    der=[D[t] for t,b in [(j,izq1),(k,izq2)] if not b]
                    cola = [X,E[k],E[j],E[i]] if X==Y else [Y,E[i],E[j],E[k],X]
                    plantillas.append(izq+[D[i]]+der+cola)
            else:
                if D[i]==E[k]:
                    plantillas.append([D[i],D[k],Y,E[i],E[j],D[j],X])
                # Espejo temporal del intercambio: el mixto sirve primero a e.
                if E[i]==D[k]:
                    plantillas.append([D[i],D[j],Y,D[k],E[j],E[k],X])
                if D[i]==E[j]:
                    plantillas.append([D[i],D[k],Y,E[i],D[j],E[k],X])
                if D[j]==E[k]:
                    plantillas.append([D[i],D[j],Y,E[i],E[j],D[k],X])
                if E[i]==D[j]:
                    plantillas.append([D[i],Y,D[j],D[k],E[j],E[k],X])
                if E[j]==D[k]:
                    plantillas.append([D[i],D[j],Y,E[i],D[k],E[k],X])
                # El anfitrión mixto sirve a e en el lugar que tenía
                # originalmente D_p si q<p, o D_(p+1) si p<q.
                mixto=next(iter(cruces))
                p=next(s for s,t in enumerate(o) if D[t]==mixto)
                q=next(s for s,t in enumerate(o) if E[t]==mixto)
                sitio=D[o[p if q<p else p+1]]
                izq,der=[],[]
                for s in (1,2):
                    (izq if a[D[o[s]]]>a[D[o[s-1]]] else der).append(D[o[s]])
                base=izq+[D[i]]+der
                z=base.index(sitio)
                bloque=[E[t] for t in o[:q]]+[sitio]+[E[t] for t in o[q+1:]]
                inicio=base[:z]+bloque+base[z+1:]
                # Y cae entre el lugar activo de d y el último lugar de e.
                inicio.insert(min(inicio.index(D[i]),z+2)+1,Y)
                plantillas.append(inicio+[X])
            for inicio in plantillas:
                if set(inicio)!=set(g.L) or len(inicio)!=len(g.L):continue
                orden=list(o)+[d,e]
                slots=inicio[:]
                filas=[]
                for t,r in enumerate(o):
                    if t:
                        u,v=slots.index(D[o[t-1]]),slots.index(D[r])
                        slots[u],slots[v]=slots[v],slots[u]
                    filas.append([frozenset([u]+([d] if u==D[r] else [e] if u==E[r] else list(o[t+1:]) if u==X else [])) for u in slots])
                filas.append([frozenset([u,e] if u==Y else [u]) for u in slots])
                filas.append([frozenset([u]) for u in slots])
                c=dict(familia='P1',orden=orden,filas=filas)
                if c not in out:out.append(c)
    return out
