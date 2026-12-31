"""Control exacto por eliminación entera para BPTX1 y BPTX2."""
from collections import defaultdict, deque
from itertools import combinations, product


def colores(n, E):
    # Dos emparejamientos por caminos aumentantes. El tercero queda determinado.
    resto = set(E)
    color = {}
    for t in range(3):
        vecinos = [[] for _ in range(n)]
        for u,v in sorted(resto):
            vecinos[u].append(v)
        dueno = {}

        def aumentar(u, vistos):
            for v in vecinos[u]:
                if v in vistos:
                    continue
                vistos.add(v)
                if v not in dueno or aumentar(dueno[v], vistos):
                    dueno[v] = u
                    return True
            return False

        for u in range(n):
            assert aumentar(u, set())
        assert len(dueno) == n
        for v,u in dueno.items():
            color[u,v] = t
            resto.remove((u,v))
    assert not resto
    return color


def firmas(n, E, adj):
    # Ecuaciones de estrella. Una fila es un diccionario de coeficientes.
    filas = [{e:1 for e in inc.values()} for inc in adj]
    base = {}
    for e in sorted(E):
        for j,f in enumerate(filas):
            if e in f:
                break
        else:
            continue
        pivote = filas.pop(j)
        assert abs(pivote[e]) == 1
        pivote = {k:v*pivote[e] for k,v in pivote.items()}
        for g in filas + list(base.values()):
            if e in g:
                factor = g[e]
                for k,v in pivote.items():
                    nuevo = g.get(k,0) - factor*v
                    if nuevo:
                        g[k] = nuevo
                    else:
                        g.pop(k,None)
        base[e] = pivote
    libres = sorted(E - set(base))
    assert len(libres) >= n+1 and not any(filas)
    coef = {}
    for e in E:
        if e in base:
            coef[e] = tuple(-base[e].get(t,0) for t in libres)
        else:
            coef[e] = tuple(int(t==e) for t in libres)
    for inc in adj:
        assert all(sum(col)==0 for col in zip(*(coef[e] for e in inc.values())))
    # Las firmas se comparan lexicográficamente, sin evaluar un funcional.
    codigos = {v:i for i,v in enumerate(sorted(set(coef.values())))}
    return {e:codigos[v] for e,v in coef.items()}


def ramas(adj, pares, etiquetas):
    for v,w in pares:
        comp = {v}
        todo = [v]
        for u in todo:
            for j in adj[u]:
                if j not in comp:
                    comp.add(j)
                    todo.append(j)
        por_clase = {}
        por_vertice = {}
        total = int(w in adj[v])
        if total:
            por_clase[etiquetas[adj[v][w]]] = 0
        for i in sorted(comp):
            if i == v or i == w or i in por_vertice:
                continue
            id_rama = total
            total += 1
            cola = [i]
            por_vertice[i] = id_rama
            puertos = []
            for u in cola:
                for j,e in adj[u].items():
                    assert por_clase.setdefault(etiquetas[e],id_rama) == id_rama
                    if j in (v,w):
                        puertos.append(j)
                    elif j not in por_vertice:
                        cola.append(j)
                        por_vertice[j] = id_rama
            assert sorted(puertos) == [v,w]
        assert total == 3 and len(por_clase) == len({etiquetas[e] for u in comp for e in adj[u].values()})
        for p,q in pares:
            if p != v and p in comp:
                assert por_vertice[p] == por_vertice[q]


def comprobar_orden(listas, estrellas):
    rango = {e:i for lista in listas for i,e in enumerate(lista)}
    puntos = [tuple(rango[e] for e in terna) for terna in estrellas]
    for x,y in combinations(puntos,2):
        assert any(i<j for i,j in zip(x,y)) and any(i>j for i,j in zip(x,y))
    return len(puntos)*(len(puntos)-1)//2


def probar(n,E,origen=None):
    E = set(E)
    assert len(E) == 3*n
    adj = [dict() for _ in range(2*n)]
    for u,v in sorted(E):
        adj[u][n+v] = adj[n+v][u] = (u,v)
    assert all(len(d)==3 for d in adj)
    color = colores(n,E)
    etiqueta = firmas(n,E,adj)
    estrellas = [tuple(sorted(d.values(),key=color.get)) for d in adj]
    assert all(list(map(color.get,s))==[0,1,2] for s in estrellas)
    clases = defaultdict(list)
    for e in sorted(E):
        clases[etiqueta[e]].append(e)
    assert all(len({color[e] for e in grupo})==1 for grupo in clases.values())
    puertos = defaultdict(list)
    for i,estrella in enumerate(estrellas):
        puertos[tuple(map(etiqueta.get,estrella))].append(i)
    assert all(len(vecinos)<=2 for vecinos in puertos.values())
    pares = [tuple(p) for p in puertos.values() if len(p)==2]
    ramas(adj,pares,etiqueta)

    # En el bosque las parejas se representan por tuplas, las clases por enteros.
    incidencia = defaultdict(list)
    comparacion = {}
    for par in pares:
        u,v = par
        for e,f in zip(estrellas[u],estrellas[v]):
            if e==f:
                continue
            k = etiqueta[e]
            incidencia[par].append(k)
            incidencia[k].append(par)
            comparacion[par,k] = (e,f)
        assert len(incidencia[par]) in (2,3)
    orden = {}
    vistos = set()
    maxnivel = 0
    for inicio in sorted(clases):
        if inicio in vistos:
            continue
        cola = deque([(inicio,None,0)])
        vistos.add(inicio)
        orden[inicio] = list(clases[inicio])
        while cola:
            u,previo,nivel = cola.popleft()
            maxnivel = max(maxnivel,nivel)
            for v in incidencia[u]:
                if v==previo:
                    continue
                assert v not in vistos
                vistos.add(v)
                cola.append((v,u,nivel+1))
                if isinstance(v,int):
                    e,f = comparacion[u,previo]
                    asc = orden[previo].index(e) < orden[previo].index(f)
                    i,j = comparacion[u,v]
                    orden[v] = [q for q in clases[v] if q not in (i,j)]
                    # Se impone el signo opuesto en todas las clases hijas.
                    orden[v].extend([j,i] if asc else [i,j])
    assert set(clases)==set(orden) and set(pares)<=vistos
    listas = [[e for k in sorted(orden) for e in orden[k] if color[e]==t] for t in range(3)]
    assert all(len(lista)==n for lista in listas)
    pruebas = comprobar_orden(listas,estrellas)
    if origen is not None:
        a,b,aristas = origen
        iniciales = estrellas[:a] + estrellas[n:n+b]
        usados = {e for terna in iniciales for e in terna}
        assert len(usados)==3*(a+b)-len(aristas)
        assert {e for e in usados if e[0]<a and e[1]<b}==aristas
        reducidas = [[e for e in lista if e in usados] for lista in listas]
        pruebas += comprobar_orden(reducidas,iniciales)
    return len(pares),maxnivel,pruebas


def completar(a,b,F):
    E = set()
    for i in range(3):
        for u,v in F:
            E.add((i*a+u,i*b+v))
            E.add((3*a+i*b+v,3*b+i*a+u))
        for u in range(a):
            for j in range(3-sum(x==u for x,y in F)):
                E.add((i*a+u,3*b+((i+j)%3)*a+u))
        for v in range(b):
            for j in range(3-sum(y==v for x,y in F)):
                E.add((3*a+((i+j)%3)*b+v,i*b+v))
    return probar(3*(a+b),E,(a,b,F))


def cubicos(n):
    filas = list(combinations(range(n),3))
    grados = [0]*n
    E = set()

    def elegir(i):
        if i==n:
            yield probar(n,E)
            return
        for fila in filas:
            if any(grados[v]==3 for v in fila):
                continue
            if any(grados[v]+(v in fila)+n-i-1<3 for v in range(n)):
                continue
            for v in fila:
                grados[v]+=1
                E.add((i,v))
            yield from elegir(i+1)
            for v in fila:
                grados[v]-=1
                E.remove((i,v))
    yield from elegir(0)


def pequenos():
    for a,b in product(range(4),repeat=2):
        if a+b==0:
            continue
        aristas = list(product(range(a),range(b)))
        for i in range(1<<len(aristas)):
            yield completar(a,b,{e for j,e in enumerate(aristas) if (i>>j)&1})


def anidados():
    for camino in (False,True):
        for separar in (False,True):
            E = set(product(range(3),repeat=2))
            n = 3
            u,v = 0,0
            for k in range(1,11):
                E.remove((u,v))
                # Dos vértices nuevos. Una rama con K_3,3 menos una arista.
                # La otra rama puede ser directa o de la misma forma.
                E.update([(u,n),(n,v)])
                for paso in range(1+int(separar)):
                    t = n+1+3*paso
                    E.update(product(range(t,t+3),repeat=2))
                    E.remove((t,t))
                    E.update([(t,n),(n,t)])
                if not separar:
                    E.add((n,n))
                u,v = (n,n+1) if camino else (u,n)
                n += 4+3*int(separar)
                resultado = probar(n,E)
                assert resultado[0] >= k
                yield resultado


def resumen(nombre,iterador):
    casos = list(iterador)
    print(nombre,'grafos',len(casos),'gemelos',sum(p for p,_,_ in casos),
          'nivel máximo',max(d for _,d,_ in casos),
          'comparaciones',sum(r for _,_,r in casos))


if __name__=='__main__':
    for n in range(3,6):
        resumen(f'Cúbicos de lado {n}',cubicos(n))
    resumen('Seis copias',pequenos())
    resumen('Inserciones',anidados())
