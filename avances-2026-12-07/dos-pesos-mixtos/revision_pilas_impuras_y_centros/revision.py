"""Control independiente de PICEX1. Python 3.12."""
from collections import Counter
from itertools import combinations


def geometria(q):
    U = 100*q**4
    K = 2**(2*q+2)
    V = 100*q*q*K*U
    C = (2*q+1)*V
    W = 4*V
    masas = [C+U*(K*(x//2)+2**x) for x in range(2*q)]
    centros = [W+h for h in range(q)]
    assert len(set(masas+centros))==3*q
    assert sum(masas)-2*q*C<V//25
    assert sum(centros)+V//25<2*C
    assert C+(q+1)//2*W>=2*C+V
    assert 4*(18*q*q+2)*q*q<U
    # Obtener el color de cada pareja por sus dos extremos.
    filas = [[] for _ in range(q)]
    for x,y in combinations(range(2*q),2):
        a,e = divmod(x,2)
        b,f = divmod(y,2)
        if e==f or a==b:
            filas[(a+b)%q].append((x,y))
    extremos = set()
    valores = {}
    for h,F in enumerate(filas):
        assert sorted(i for p in F for i in p)==list(range(2*q))
        for x,y in F:
            v = masas[x]+masas[y]
            assert v not in valores and 2*C<v<2*C+V//25
            valores[v] = x//2+y//2
            assert valores[v] in (h,h+q)
        for a,b in F:
            for x,y in F:
                if x!=a:
                    extremos.add((a//2+b//2,x//2+y//2))
    assert [valores[v] for v in sorted(valores)]==sorted(valores.values())
    for f,g in combinations(filas,2):
        ady = [[] for _ in masas]
        for a,b in f+g:
            ady[a].append(b)
            ady[b].append(a)
        vistos = set()
        x,y = 0,-1
        while x not in vistos:
            vistos.add(x)
            y,x = x,next(j for j in ady[x] if j!=y)
        assert x==0 and len(vistos)==2*q
    # Permitir todas las comparaciones estrictas de extremos, incluso sin
    # controlar los prefijos intermedios, da una cota superior.
    altura = {}
    for x,y in sorted(extremos):
        altura[x,y] = 1+max((n for (a,b),n in altura.items() if a<x and b>y),default=0)
    assert max(altura.values())==3
    return len(filas)*(q-1)//2


def fronteras(t):
    """Partir el intervalo de t centros en bloques no vacíos con lado 0 o 1."""
    if not t:
        yield ()
        return
    for b in range(t):
        for anterior in fronteras(b):
            for lado in range(2):
                yield anterior+((b,t,lado),)


def datos(particion):
    # De más reciente a más antiguo.
    anchos = [0,0]
    esquinas = {}
    for b,e,lado in reversed(particion):
        anchos[lado] += e-b
        esquinas[e] = (lado,anchos[lado])
    return tuple(anchos),esquinas


def prolongar(e,anchos,anterior):
    """Reconstruir las heredadas de atrás hacia adelante sin suponer qué lado crece."""
    nuevas = []
    while e>0:
        if e not in anterior:
            return None
        lado,x = anterior[e]
        b = e-(x-anchos[lado])
        if not 0<=b<e:
            return None
        nuevas.append((b,e,lado))
        anchos[lado] = x
        e = b
    return tuple(reversed(nuevas))


def simples(t,fila):
    antes,anterior = datos(fila)
    # Elegir solo la esquina nueva de frontera, con todas las longitudes posibles.
    for e in range(t+1):
        for lado in range(2):
            anchos = [0,0]
            anchos[lado] = t+1-e
            resto = prolongar(e,anchos,anterior)
            if resto is None:
                continue
            dx = anchos[0]-antes[0]
            if dx not in (0,1):
                continue
            nueva = resto+((e,t+1,lado),)
            assert datos(nueva)[0]==tuple(anchos)
            yield nueva,dx


def control(t):
    dobles = 0
    for d in range(1,t+1):
        for fila in fronteras(t-d):
            _,anterior = datos(fila)
            assert prolongar(t+1-d,[0,0],anterior) is None
            dobles += 1
    assert dobles==3**(t-1)
    estados = {(fila,()) for fila in fronteras(t)}
    assert len(estados)==2*3**(t-1)
    print('Centros anteriores',t,'simples',len(estados),'dobles',dobles)
    for paso in range(1,6):
        siguiente = set()
        for fila,historia in estados:
            for nueva,dx in simples(t+paso-1,fila):
                h = historia+(dx,)
                if len(h)<3 or len(set(h[-3:]))>1:
                    siguiente.add((nueva,h))
        signos = Counter(h for _,h in siguiente)
        assert all(sum(a!=b for a,b in zip(h,h[1:]))<=1 for h in signos)
        print('Filas simples',paso+1,'estados y sentidos',len(siguiente),
              sorted(''.join(map(str,h)) for h in signos))
        estados = siguiente
    assert not estados


def ejecutar():
    qs = [17,19,23,29,31,37,41,43]
    print('Primos',qs,'pares de filas',sum(geometria(q) for q in qs))
    control((17+3)//2)


if __name__=='__main__':
    ejecutar()
