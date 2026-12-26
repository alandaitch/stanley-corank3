"""Control independiente por órbitas de geometrías y recuento dinámico de cubiertas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product


def geometria(n):
    # Al exigir un tamaño prefijado a cada recta no hace falta distinguir los pares.
    rectas = [i for i in range(1<<n) if 3<=i.bit_count()<n]
    familias = {frozenset()}
    for R in rectas:
        familias.update([L|{R} for L in familias if all((R&T).bit_count()<2 for T in L)])
    while familias:
        F = min(familias,key=lambda l:tuple(sorted(l)))
        orbitas = {frozenset(sum(1<<p[i] for i in range(n) if R>>i&1) for R in F)
                   for p in permutations(range(n))}
        assert orbitas<=familias
        familias -= orbitas
        yield F,len(orbitas)


@lru_cache(None)
def registros(n,r):
    # Asigne a cada punto una parte o la posición exterior.
    posibilidades = set()
    for palabra in product(range(r+1),repeat=n):
        partes = tuple(sorted(sum(1<<j for j,v in enumerate(palabra) if v==i) for i in range(r)))
        if partes[0]:
            posibilidades.add(partes)
    return tuple(frozenset(t for t in range(1<<n) if t&sum(P)==t and all(t&p for p in P))
                 for P in posibilidades)


def cubiertas(n,r,largas,limite):
    subconjuntos = sorted((t for t in range(1<<n) if r<=t.bit_count()<=limite),
                          key=lambda t:(t.bit_count(),t))
    generadores = {t for t in subconjuntos if not any(t&R==t for R in largas)}
    elegidos = {t:1<<k for k,t in enumerate(t for t in subconjuntos if t in generadores)}
    opciones = [[] for _ in elegidos]
    for R in registros(n,r):
        pedido = {t for t in R if t.bit_count()<=limite}
        if pedido<=generadores:
            valor = sum(elegidos[t] for t in pedido)
            # Solo se usará cuando el mayor elemento de este registro
            # sea también el mayor de todos los pedidos aún libres.
            opciones[valor.bit_length()-1].append(valor)
    @lru_cache(None)
    def caminos(faltan):
        if not faltan:
            return 1
        return sum(caminos(faltan^mascara) for mascara in opciones[faltan.bit_length()-1]
                   if mascara&faltan==mascara)
    cuenta = caminos((1<<len(elegidos))-1)
    caminos.cache_clear()
    return cuenta


def torneos():
    pares = list(combinations(range(5),2))
    regulares = set()
    for decisiones in product((0,1),repeat=10):
        arcos = frozenset((a,b) if k else (b,a) for (a,b),k in zip(pares,decisiones))
        if all(sum(u==i for u,v in arcos)==2 for i in range(5)):
            regulares.add(arcos)
    ciclicos = {frozenset((p[i],p[(i+j)%5]) for i in range(5) for j in (1,2))
                for p in permutations(range(5))}
    assert regulares==ciclicos
    print('Torneos regulares etiquetados',len(regulares))


def principal():
    torneos()
    for n in (5,6):
        suma = Counter()
        for F,k in geometria(n):
            a = k*cubiertas(n,3,F,n)
            suma['geometrías'] += k
            suma['órbitas'] += 1
            suma['completas'] += a
            if n==5:
                suma['hasta cuatro'] += k*cubiertas(n,3,F,4)
            else:
                assert a==k*cubiertas(n,3,F,5)
                if not F:
                    print('Uniforme rango tres, seis puntos, hasta cuatro y completas',
                          cubiertas(n,3,F,4),a)
        print('Puntos',n,dict(suma))
    print('Uniforme rango dos, seis puntos, hasta tres y completas',
          cubiertas(6,2,(),3),cubiertas(6,2,(),6))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
