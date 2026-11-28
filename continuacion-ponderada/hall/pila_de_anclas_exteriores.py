"""Pila para una recta y un núcleo uniforme con bipartición Z,U."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes
from rayo_con_intervalos import geometria


def probar(rectas,A,p,B,Z,pesos,orden,modo,st):
    centros=A+[p];U=set(range(len(B)))-set(Z)
    w=pesos;V=sum(w[:len(B)])
    filas=[]
    for q in centros:
        partes=[g&set(range(len(B))) for g in rectas if q in g and g&set(range(len(B)))]
        unitarias=[next(iter(g)) for g in partes if len(g)==1 and g<=U]
        zpartes={z:g for g in partes for z in g&set(Z)}
        anteriores=[int(len(zpartes[z])==2) for z in orden]
        ac=list(accumulate(anteriores));cola=[];groups=[];usadas=set();cursor=0
        for z in orden:
            g=zpartes[z]
            if z in usadas:continue
            if len(g&set(orden))==2:
                z2=next(iter(g-{z}))
                assert modo=='doble' and orden[orden.index(z)+1]==z2
                usadas.add(z2);groups.append([z,z2]);cuota=2
            else:
                groups.append([z]+list(g-{z}));cuota=1-int(len(g)>1)
            if modo!='prefijo':
                for _ in range(cuota):
                    groups.append([unitarias[cursor]]);cursor+=1
        cola.extend(sorted(g) for g in partes if len(g)==2 and g<=U)
        cola.extend([u] for u in unitarias[cursor:])
        grupos=groups+cola
        cambios=sum(len(g&set(Z))==2 for g in partes)
        filas.append((q,grupos,[-v for v in ac],cambios))
    if modo=='prefijo':
        genericas=[f for f in filas if all(len(g)==1 for g in f[1])]
        filas=[f for f in filas if f not in genericas]
        filas.sort(key=lambda f:f[2],reverse=True)
        if filas:
            refinar=[[i] for g in filas[-1][1] for i in g]
            genericas=[(q,refinar,ac,d) for q,_,ac,d in genericas]
        filas+=genericas
    elif modo=='doble':filas.sort(key=lambda f:-f[3])
    else:filas.reverse()
    orden_base=[i for g in filas[0][1] for i in g]
    cortes=list(accumulate(w[i] for i in orden_base))[:-1]
    cajas=[(u,v-u,V-v) for u,v in combinations(cortes,2)]
    total=V
    for q,gr,_,_ in filas:
        cortes=list(accumulate(sum(w[i] for i in g) for g in gr))
        if total==V:cortes.pop()
        for x,y,z in cajas:
            assert any(x<=c<=total-z for c in cortes),(modo,q,gr,filas,total,V,(x,y,z),cortes)
        cajas=[(x,y+w[q],z) for x,y,z in cajas]+[(c,w[q],total-c) for c in cortes]
        total+=w[q]
    esperado=ranked(rectas,w,set(range(len(w))))
    h=volumeboxes(cajas,total);assert h==esperado
    st[modo]+=1;st['monomios']+=sum(h)
    st['maximo_contactos']=max(st['maximo_contactos'],max(sum(bool(g&set(Z)) and len(g)==2 for g in map(set,gr)) for q,gr,ac,cambio in filas))


def main():
    rng=Random(217744);st=Counter()
    for i in range(86):
        s=rng.randrange(3,9);m=rng.randrange(3,9);modo='reserva' if i%2 else 'prefijo'
        if modo=='prefijo':
            k=rng.randrange(1,s)
            obj=[list(range(j,j+k)) for j in range(s-k+1)]
        else:
            obj=[rng.sample(range(s),rng.randrange(1,s+1)) for j in range(m)]
        L,A,p,B=geometria(rng,obj,s,reservar=True)
        w=[rng.randrange(2,10) if j<s else 1 for j in range(len(B))]+[rng.randrange(1,7) for i in A+[p]]
        probar(L,A,p,B,list(range(s)),w,list(range(s)),modo,st)
        if i%3==1:
            # q0 se agrega al núcleo emparejando varios Z en parejas disjuntas.
            # Cada pareja determina una recta ordinaria previa y es disjunta de las demás.
            q=p+1;L=[g|{q} if p in g and g.intersection(A) else g.copy() for g in L]
            pares=[{j,j+1} for j in range(0,s-1,2)]
            L=[g|{q} if g in pares else g for g in L]
            cubiertos=set().union(*(g for g in L if q in g))
            L.extend({q,j} for j in range(q) if j not in cubiertos)
            w=w+[rng.randrange(2,8)]
            probar(L,A+[p],q,B,list(range(s)),w,list(range(s)),'doble',st)
    print(dict(st))
if __name__=='__main__':main()
