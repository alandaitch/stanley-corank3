"""Un único residuo para redondear cortes consecutivos tampoco alcanza."""
from itertools import permutations,product,accumulate
from residuos_reales import vector_por_subconjuntos
from redondear import grupos,Hil

if __name__=='__main__':
    L=[{1,4,5},{2,3,5}];w=[1,1,1,1,2,1]
    altas=[(1,1,9),(1,4,6),(1,7,3),(2,5,4),(3,3,5),(4,1,6),(4,4,3),(5,2,4)]
    X=[tuple(a+1 for a in row) for row in altas]
    H=vector_por_subconjuntos(L,w)
    assert Hil(X)==vector_por_subconjuntos(L,[2*x for x in w])
    buenos=0
    for p in permutations(range(3)):
        for shift in range(2):
            vs=[]
            for row in X:
                pref=[0]+[(u+shift)//2 for u in accumulate(row[i] for i in p)]
                vs.append([b-a for a,b in zip(pref,pref[1:])])
            buenos+=Hil(vs)==H
    loc=sum(Hil(Y)==H for Y in product(*(grupos(v,2) for v in X)))
    print('h original',H,'redondeos comunes validos',buenos,'redondeos locales validos',loc)
    assert buenos==0 and loc>0
