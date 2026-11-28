"""Reconstruye un cubo de dos umbrales en cada cruce de un par de rectas."""
from collections import Counter
from random import Random
from lapiz_transversal import corte,comprobar
from tres_rectas_libres import verifica_vector


def ronda(w,apices,pared,largas,masas):
    W=sum(w);p=w[0];a,b=masas
    alt=[(x+a,y+b,z) for x,y,z in apices]
    alt.extend((a,b+c,W-c) for c in corte(w,pared[0]))
    alt.extend((a+c,b,W-c) for c in corte(w,pared[1]))
    # Sólo incluimos generadores de regiones no vacías; c satisface 0<c<W.
    alt=[u for u in alt if min(u)>0]
    # La intersección tiene grado inferior. Sólo se incorpora si no es vacía.
    inter=(a,b,W-p)
    if min(inter)>0:
        assert any(all(x<=y for x,y in zip(inter,u)) for u in alt)
    for i,d in enumerate(masas):
        j=1-i;v=len(w)+i
        # La parte de la recta se identifica por el encuentro común.
        next(g for g in pared[i] if 1 in g).append(v)
        pared[j].insert(1,[v]);largas[i].add(v)
    w.extend(masas)
    for i in range(2):comprobar(alt,w,pared[i],i)
    return alt


def caso(R,q,modo,volumen):
    w=[R.randint(1,7),0 if modo%2 else R.randint(1,7)]
    p=[[ [0],[1] ],[ [0],[1] ]]
    apices=[]; L={1};T={1};radios=[];nmon=0
    for k in range(q):
        v=len(w)
        if not volumen and modo>=2:a,b=R.randrange(20,900),R.randrange(20,900)
        else:a,b=R.randrange(1,9),R.randrange(1,9)
        if k>=2 and modo>=2 and R.randrange(3)==0:
            if R.randrange(2):a=0
            else:b=0
        apices=ronda(w,apices,p,[L,T],(a,b));radios.append({0,v,v+1})
        if volumen:nmon+=verifica_vector(apices,w,[L,T,*radios])
    return nmon


def main():
    R=Random(893772);st=Counter()
    for q in range(3,22):
        for m in range(4):
            st['monomios']+=caso(R,q,m,q<11)
            st['espacios']+=1;st['incorporaciones dobles']+=q
    # Antiguo caso sin ninguna de las tres proyecciones de la rejilla.
    for c in (0,1,3):
        w=[11,c];p=[[[0],[1]],[[0],[1]]];A={1};B={1};lar=[];ap=[]
        for a,b in zip([18,18,18,1,1],[13,13,13,13,2]):
            v=len(w);ap=ronda(w,ap,p,[A,B],(a,b));lar.append({0,v,v+1})
        st['monomios ejemplos anteriores']+=verifica_vector(ap,w,[A,B,*lar])
    print(dict(st))

if __name__=='__main__':main()
