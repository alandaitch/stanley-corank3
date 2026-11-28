"""Cajas para la parábola racional con direcciones del infinito ponderadas."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations
from random import Random
from rev_nucleo_comun import volumeboxes
from disenos_y_caps import ranked


def geometria(t, especiales, pendientes):
    n=len(t);A=list(range(n,n+len(pendientes)));p=n+len(A)
    rectas=[set(A+[p])]
    por_suma=defaultdict(list)
    for i,j in combinations(range(n),2):por_suma[t[i]+t[j]].append((i,j))
    for q,s in zip(A,pendientes):
        rectas.extend({q,i,j} for i,j in por_suma[s])
    pares=list(combinations(range(p+1),2))
    cubiertas={a for L in rectas for a in combinations(sorted(L),2)}
    rectas.extend(set(par) for par in pares if par not in cubiertas)
    return rectas,A,p


def native(V,orden,w):
    cortes=list(accumulate(w[i] for i in orden))[:-1]
    return {(V-b-1,a-1) for i,a in enumerate(cortes) for b in cortes[i:]},cortes


def ejecutar(t,Z,pendientes,w_A,w_Z,a,orden_z,est,datos=None):
    U=[i for i in range(len(t)) if i not in Z];orden=orden_z+U
    rectas,A,p=datos if datos is not None else geometria(t,Z,pendientes)
    w=[w_Z.get(i,1) for i in range(len(t))]+w_A+[a]
    B=set(orden);V=sum(w[i] for i in B);W=sum(w)
    filas=[]
    for q in A:
        grupos=[L&B for L in rectas if q in L and L&B]
        X=Counter(z for g in grupos if len(g)>1 for z in g&Z)
        st=[X[z] for z in orden_z]
        assert all(len(g&Z)<=1 and len(g)<=2 for g in grupos)
        ac=[0,*accumulate(st)]
        key=tuple(-v for v in ac)
        vals=[w[z]+X[z] for z in orden_z]
        vals.extend(sorted(len(g) for g in grupos if not g&Z))
        assert sum(vals)==V
        grupos_p=[[z]+sorted(g-{z}) for z in orden_z for g in grupos if z in g]
        grupos_p+=sorted((sorted(g) for g in grupos if not g&Z),key=len)
        individual=[j for grupo in grupos_p for j in grupo]
        assert len(individual)==len(B)
        filas.append((key,q,ac,vals,individual))
    filas.sort()
    for (_,q,a1,_,_),(_,r,b1,_,_) in zip(filas,filas[1:]):
        assert all(0<=x-y<=w[r] for x,y in zip(a1,b1))
    E,cortes=native(V,filas[-1][-1],w)
    R=sum(w[q] for q in A)
    placa=set();x=0
    hist=Counter()
    for _,q,_,vals,_ in filas:
        x+=w[q]
        for c in accumulate(vals):placa.add((x-1,c-1))
        for v in vals:
            for i in range(w[q]):
                for j in range(v):hist[i+j]+=1
    C={(R+x,z) for x,z in E}|placa
    D=[];maxy=V
    izq={}
    for i in reversed(range(R)):
        arr=10**8
        for z in reversed(range(maxy)):
            arr=0 if (i,z) in C else 1+min(arr,izq.get(z,10**8))
            izq[z]=arr;D.append(arr)
    assert Counter(D)==hist
    cajas=[(W-2-y-z,y+1,z+1) for y,z in E]+[(x+1,W-2-x-z,z+1) for x,z in placa]
    esperado=ranked(rectas,w,set(range(p+1)));actual=volumeboxes(cajas,W)
    assert actual==esperado
    if a==1:
        # Comprobamos también la construcción de una pared planar para p.
        unidas={(R+y,z) for y,z in E}|placa
        cajas_planas=[(W-2-y-z,y+1,z+1) for y,z in unidas]
        assert volumeboxes(cajas_planas,W)==esperado
    est['geometrias']+=1;est['monomios']+=sum(actual)
    est['maximo_Z_por_centro']=max(est['maximo_Z_por_centro'],max(row[2][-1] for row in filas))
    est['contactos_ZU']+=sum(len((L&Z))==1 and len(L&set(A))==1 and len(L)==3 for L in rectas)
    est['pares_UU']+=sum(len(L&set(A))==1 and len(L)==3 and L&B and not L&Z for L in rectas)


def main():
    rng=Random(62215);est=Counter()
    for i in range(100):
        n=rng.randint(7,17);t=sorted(rng.sample(range(2*n),n))
        k=rng.randint(2,min(n//2,6));orden=rng.sample(range(n),k);Z=set(orden)
        pares=defaultdict(list)
        for x,y in combinations(range(n),2):pares[t[x]+t[y]].append((x,y))
        buenos=[s for s,v in pares.items() if all(len(set(par)&Z)<=1 for par in v) and sum(bool(set(par)&Z) for par in v)<=1]
        pendientes=rng.sample(buenos,min(len(buenos),rng.randint(3,11)))
        especiales={z:rng.randint(2,10) for z in Z}
        ejecutar(t,Z,pendientes,[rng.randint(1,8) for _ in pendientes],especiales,
                 1 if i%2 else rng.randrange(2,12),orden,est)
    print(dict(est))
if __name__=='__main__':main()
