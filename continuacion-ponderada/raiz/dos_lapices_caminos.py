"""Verifica dos lápices cuyas rectas largas se cruzan formando caminos."""
from collections import Counter
from random import Random
from lapiz_transversal import comprobar,agregar
from tres_rectas_libres import verifica_vector


def corrida(R,volumen):
    P=R.randint(1,9);Q=R.randint(1,P)
    w=[P,Q,0];g=[[[0],[1],[2]],[[1],[0],[2]]];cajas=[];rectas=[]
    stats=Counter()
    def paso(i,wv,modo):
        nonlocal cajas
        j=1-i;v=len(w)
        assert g[i][0][0]==i and g[j][0]==[j]
        assert sum(w[x] for x in g[i][0])>=w[j]
        cajas=agregar(cajas,w,g[i],i,wv)
        w.append(wv);g[i][0].append(v)
        if modo=='cruce':g[j][0].append(v)
        else:g[j].insert(1,[v])
        comprobar(cajas,w,g[i],i)
        comprobar(cajas,w,g[j],j)
        stats['puntos']+=1
        return v
    def refinar(i):
        g[i][:1]=[[x] for x in g[i][0]]
        comprobar(cajas,w,g[i],i)
    def valor():return max(1,P-Q)+R.randint(0,6 if volumen else 1000)
    for _ in range(R.randint(1,4)):
        i=R.randrange(2);q=R.randint(1,7)
        # Un extremo contiene un privado: si pertenece a Q, se lo incorpora desde P.
        if i==1:
            t=paso(0,valor(),'cruce');refinar(0)
        else:t=paso(0,valor(),'privado')
        actual={i,t};rectas.append(actual)
        for k in range(q):
            for _ in range(R.randint(1 if k==q-1 else 0,3)):
                u=paso(i,valor(),'privado');actual.add(u)
            if k+1<q:
                u=paso(i,valor(),'cruce');actual.add(u);refinar(i);i=1-i
                actual={i,u};rectas.append(actual)
            else:refinar(i)
        stats['caminos']+=1
    assert all(len(l)>=3 for l in rectas)
    if volumen:stats['monomios']+=verifica_vector(cajas,w,rectas)
    return stats


def main():
    R=Random(631995);a=Counter()
    for i in range(90):
        a.update(corrida(R,i<18))
    print(dict(a))

if __name__=='__main__':main()
