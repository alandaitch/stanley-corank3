"""Control desde las rectas de la inducción por colores.
7 de diciembre de 2026. Codex. Ningún humano revisó este código.
"""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from signal import alarm

from control import pieza, completar, controlar, exigir
from control_subsistema import alturas


def fusionar(orden, pares):
    piezas = []
    consumidos = set()
    for punto in orden:
        if punto in consumidos:
            continue
        pareja = pares.get(punto)
        if pareja is None:
            piezas.append((punto,))
        else:
            piezas.append((punto, pareja))
            consumidos.add(pareja)
    return piezas


def bloques(centro, pesos, rectas, libre):
    T = set(pesos)
    rayos = [F & T for F in rectas if centro in F and F & T]
    exigir(sum(map(len,rayos))==len(T) and max(map(len,rayos))<=2, 'rayos')
    if libre:
        return sorted(sum(pesos[i] for i in f) for f in rayos)
    pares = {}
    for f in rayos:
        if len(f)==2:
            x,y = f
            pares[x],pares[y] = y,x
    orden = sorted(T,key=lambda i:(pesos[i],pesos[pares.get(i,i)]))
    piezas = fusionar(orden,pares)
    exigir(sorted(pesos.values())==[pesos[i] for f in piezas for i in f], 'orden')
    return [sum(pesos[i] for i in f) for f in piezas]


def cara(ideal,pesos):
    # En cada letra probamos la menor altura de todas las escaleras permitidas.
    palabra = sorted(pesos.values())
    tot = sum(palabra)
    fin = list(accumulate(palabra))
    limites = []
    for i,b in enumerate(palabra):
        limites.extend([tot-fin[min(i+1,len(fin)-1)]]*b)
    exigir(all(y<limites[z] for x,y,z in ideal), 'invariante de la cara')


def construir(grupos,valores,rectas,libres,tot):
    pesos = {}
    ideal = set()
    for k,conjunto in enumerate(grupos):
        A = valores[k]
        Q = set(conjunto)
        W,D = len(Q)*A,sum(pesos.values())
        G = {(x,y,z+D) for x,y,z in pieza(Q,rectas,A)}
        if k:
            G.update((x+W,y,z) for x,y,z in ideal)
            for j,centro in enumerate(conjunto):
                lista = bloques(centro,pesos,rectas,centro in libres)
                if centro in libres:
                    exigir(A>=2*valores[k-1]-1 and j+1<len(Q), 'separación')
                    tot['columnas_libres'] += 1
                f = alturas(lista)
                for z,alto in enumerate(f):
                    G.update((x,y,z) for x in range(j*A,(j+1)*A) for y in range(W-(j+1)*A+alto))
        pesos.update(dict.fromkeys(Q,A))
        if not any(set(pesos)<=f for f in rectas):
            controlar(G,pesos,rectas)
            tot['ideales'] += 1
            tot['monomios'] += len(G)
        else:
            exigir(not G,'rango menor')
        cara(G,pesos)
        ideal = G
    tot['finales'] += 1


def ensayo(valores,azar,tot):
    grupos = []
    P = []
    colores = {}
    for k in range(len(valores)):
        tam = azar.choice((2,3,4)) if k < 3 else 2
        grupo = list(range(len(P),len(P)+tam))
        P.extend(grupo)
        grupos.append(grupo)
        colores.update(dict.fromkeys(grupo,k))
    tomadas = set()
    rectas = []
    libres = set()
    for k,grupo in enumerate(grupos):
        if len(grupo)>=3 and azar.randrange(2):
            rectas.append(grupo)
            tomadas.update(combinations(grupo,2))
        if not k:
            continue
        for centro in grupo:
            flexible = k>=3 and valores[k]>=2*valores[k-1]-1 and centro!=grupo[-1]
            if flexible:
                libres.add(centro)
            bordes = set()
            pares = list(combinations(range(grupo[0]),2))
            azar.shuffle(pares)
            for x,y in pares:
                i,j = colores[x],colores[y]
                if not flexible and (j-i>1 or (i!=j and i in bordes)):
                    continue
                bloque = (x,y,centro)
                uniones = set(combinations(bloque,2))
                if tomadas & uniones:
                    continue
                if i!=j:
                    bordes.add(i)
                    tot['cruces' if j-i==1 else 'saltos'] += 1
                rectas.append(bloque)
                tomadas.update(uniones)
    construir(grupos,valores,completar(P,rectas),libres,tot)


if __name__=='__main__':
    alarm(65)
    azar = Random(771)
    tot = Counter()
    for valores in [(1,2,3),(1,2,3,4,5),(1,2,3,5),(1,2,3,5,9),(2,3,4,7)]:
        for i in range(5):
            ensayo(valores,azar,tot)
    print(dict(tot))
