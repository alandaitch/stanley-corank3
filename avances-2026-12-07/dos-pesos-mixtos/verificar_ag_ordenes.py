"""Codex (OpenAI), IA. Ningún humano revisó este texto.
Verifica sin usar el generador las listas de AG_ORDENES.
"""
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
from collections import Counter

Q = frozenset("01235678")
F = "4"
base = Path(__file__).parent

def exigir(test):
    if not test:
        raise ValueError("Fallo del certificado")

# Geometría generada por coordenadas afines.
def coordenadas(x):
    return divmod(int(x),3)

ternas = {frozenset(t) for t in combinations(sorted(Q|{F}),3)
          if all(sum(coordenadas(x)[i] for x in t)%3 == 0 for i in (0,1))}
exigir(len(ternas)==12)

@cache
def particion(centro,previos):
    return frozenset(t & previos for t in ternas if centro in t and t & previos)

def cortes(orden):
    s=frozenset()
    for block in orden[:-1]:
        s=s|block
        yield s

@cache
def disposiciones(centro,previos):
    blocks=sorted(particion(centro,previos),key=lambda s:sorted(s))
    return tuple(tuple(cortes(perm)) for perm in permutations(blocks))

def leer(archivo):
    for row in (base/archivo).read_text().splitlines():
        if row.strip() and not row.startswith("#"):
            campos=row.split()
            exigir(len(campos)==15)
            yield campos

def letras(s):
    if s=="-":
        return frozenset()
    exigir(set(s)<=Q and len(s)==len(set(s)))
    return frozenset(s)

def pruebas(rank):
    # A <= B si las letras de A se pueden asociar a letras distintas
    # de B al menos tan pesadas. Emparejamos de mayor a menor.
    @cache
    def indices(s):
        return tuple(sorted(rank.index(x) for x in s))

    @cache
    def le(a,b):
        return len(a)<=len(b) and all(x>=y for x,y in zip(indices(a),indices(b)))

    def ventana(antes,centro,despues):
        return all(any(le(s,t) and le(t,s|{centro}) for t in despues) for s in antes)

    def revisar(campos,orden_rayos,mayor):
        pesos,tipo,ins,*data=campos
        exigir(pesos==rank and letras(ins)==Q and (not mayor or ins[0]=="0"))
        rayos=[]
        for item in data[8:]:
            r,x,z=map(letras,item.split(":"))
            rayos.append(r)
            exigir(x==Q.difference(*rayos) and not z)
        exigir(frozenset(rayos)==particion(F,Q))
        if orden_rayos is not None:
            exigir(tuple(rayos)==tuple(map(frozenset,orden_rayos.split())))
        muros=tuple(cortes(rayos))
        anteriores=frozenset()
        previa=()
        for i,(p,palabra) in enumerate(zip(ins,data[:8])):
            bloques=[] if palabra=="-" else [letras(b) for b in palabra.split(".")]
            exigir(all(bloques) and len(set(bloques))==len(bloques))
            exigir(frozenset(bloques)==particion(p,anteriores))
            esta=tuple(cortes(bloques))
            if i:
                exigir(ventana(previa,ins[i-1],esta))
            # Compara todos los rectángulos proyectados (espesores,prefijos).
            for y in esta:
                exigir(any(le(Q-anteriores,Q-s) and le(y,s) for s in muros))
            anteriores=anteriores|{p}
            previa=esta

    # Búsqueda independiente de la proyección yz en una pila cualquiera.
    # La inversión simultánea permite restringir a la mitad las filas finales.
    @cache
    def alcanza(previos,siguiente):
        if len(previos)<=2:
            return True
        for c in rank:
            if c not in previos:
                continue
            otros=previos-{c}
            for vieja in disposiciones(c,otros):
                if ventana(vieja,c,siguiente) and alcanza(otros,vieja):
                    return True
        return False
    def yz():
        return any(alcanza(Q,fin) for fin in disposiciones(F,Q) if "0" in fin[1])
    return revisar,yz

def verificar():
    familias={}
    for filename in ("ag_ordenes.txt","ag_ordenes_extra.txt"):
        for campos in leer(filename):
            familias.setdefault(campos[0],[]).append(campos)
    normalizadas={"".join(p) for p in permutations(sorted(Q))
                  if p[0]=="0" and p[2 if p[1]=="8" else 1]=="1"}
    exigir(len(normalizadas)==840 and set(familias)==normalizadas)
    resultados=Counter()
    for rank in sorted(normalizadas):
        revisar,yz=pruebas(rank)
        a,b,c=familias[rank]
        exigir(b[1]=="intercambio" and c[1]=="mayor")
        revisar(a,"35 26 17 08",False)
        revisar(b,"26 35 17 08",False)
        revisar(c,None,True)
        ambos=yz()
        exigir(a[1]==("ambas" if ambos else "xy"))
        resultados[a[1]]+=1
    print("Clases normalizadas",len(normalizadas))
    print("Testigos xy verificados",sum(map(len,familias.values())))
    print("También admiten alguna pila por yz",resultados["ambas"])
    print("Sin pila de dominancia por yz",resultados["xy"])

if __name__=="__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    verificar()
