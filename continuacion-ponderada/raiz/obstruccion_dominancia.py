"""Audita por niveles todas las pilas dominantes de un orden sobre PG(2,3)."""
from itertools import accumulate,permutations,product

ORDEN=(12,2,0,8,11,1,6,10,7,9,5,4,3)


ORDEN_DIEZ=(12,2,8,11,1,6,10,9,5,3)


def incidencias(orden):
    p=[x for x in product(range(3),repeat=3) if next((a for a in x if a),0)==1]
    # Los índices de los bits son los rangos de peso y el bit cero es el más pesado.
    lines=[]
    for a in p:
        mask=sum(1<<r for r,j in enumerate(orden) if sum(h*k for h,k in zip(a,p[j]))%3==0)
        lines.append(mask)
    assert len(p)==13 and len(set(orden))==len(orden)
    lines=sorted({L for L in lines if L.bit_count()>=2})
    assert all(sum(bool(L&(1<<i)) and bool(L&(1<<j)) for L in lines)==1
               for i in range(len(orden)) for j in range(i))
    return lines

def grupos(ls,q,rest):
    return [l&rest for l in ls if l>>q&1 and l&rest]


def compatible(viejo,nuevo,saliente,m):
    # Las dos dominancias equivalen a esta ventana de conteos en cada prefijo.
    for k in range(1,m+1):
        mask=(1<<k)-1
        dif=(viejo&mask).bit_count()-(nuevo&mask).bit_count()
        if dif<0 or dif>int(saliente<k):
            return False
    return True


def ejecutar(orden):
    m=len(orden)
    print("orden",orden)
    ls=incidencias(orden)
    print("rectas largas (rangos desde cero)",[tuple(j for j in range(m) if L>>j&1) for L in ls if L.bit_count()>=3])
    rest=(1<<m)-1
    estados={(rest,())}
    level=0
    while estados:
        new=set();transiciones=0
        for Q,old in estados:
            for q in range(m):
                if not Q>>q&1:continue
                smaller=Q^(1<<q)
                g=grupos(ls,q,smaller)
                for order in permutations(g):
                    # Cada grupo es disjunto. Sumar máscaras equivale aquí a unirlas.
                    cuts=tuple(accumulate(order))[:-1]
                    if old and any(not any(compatible(a,b,q,m) for a in old) for b in cuts):
                        continue
                    transiciones+=1
                    if any(smaller&~L==0 for L in ls):
                        return True
                    new.add((smaller,cuts))
        level+=1
        print('nivel',level,'estados previos',len(estados),'transiciones',transiciones,
              'estados nuevos',len(new),flush=True)
        estados=new
    return False

if __name__=='__main__':
    for orden in (ORDEN_DIEZ, ORDEN):
        assert ejecutar(orden) is False
        print("Ninguna pila dominante para este orden.")
