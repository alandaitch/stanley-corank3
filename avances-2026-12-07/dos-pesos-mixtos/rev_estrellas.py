"""Búsqueda independiente para ESTRELLAS, §§4-6. Python 3, sin dependencias."""
from collections import Counter
from functools import lru_cache
from itertools import product

# Usamos la base de pesos (gamma, beta-gamma).
masas = {"B":(1,1), "C":(1,0), "L":(2,2), "S":(2,0), "X":(2,1)}
Z = (0,0)
G = (1,0)
B = (1,1)
excepciones = {"CLC":"CBC", "CLCL":"CBCL", "CLCS":"CBCS"}


@lru_cache(None)
def cortes(x, inicio=Z):
    n,d = inicio
    c = [(n,d)]
    for letra in x:
        i,j = masas[letra]
        n += i
        d += j
        c.append((n,d))
    return tuple(c)


@lru_cache(None)
def cubre(x,y,signo=1,inicio=Z):
    a = x.replace("L","BB").replace("S","CC")
    # Cada corte nuevo (n,d) cubre a lo sumo cuatro puntos de la retícula.
    zona = {(n-r,d-s) for n,d in cortes(y,inicio)
            for r in (0,signo) for s in (0,signo)}
    return set(cortes(a)) <= zona


def ordenes(estado, prefijo=""):
    if not any(estado.values()):
        yield prefijo
    else:
        for letra in estado:
            if estado[letra]:
                estado[letra] -= 1
                yield from ordenes(estado, prefijo+letra)
                estado[letra] += 1


@lru_cache(None)
def bases(p,r,j):
    if j<0 or j>min(p,r):
        return ()
    a = p-j
    b = r-j
    ficha = "X"*j + "L"*(a//2) + "S"*(b//2) + "B"*(a%2) + "C"*(b%2)
    return tuple(ordenes(Counter(ficha)))


def contacto(*partes):
    x = "".join(partes)
    return ("X" not in x or "C" not in x or
            any("XC" in p or "CX" in p for p in partes))


@lru_cache(None)
def corta(p,r,j,y):
    for x in bases(p-1,r,j):
        if contacto(x) and cubre(x,y):
            return x
    if j==0 and y in excepciones:
        x = excepciones[y]
        if (r%2==0 and x.startswith("CBC") and
            "S"+x[3:] in bases(p-2,r,0) and cubre(x,y)):
            return x
    return None


@lru_cache(None)
def largas_posibles(p,r,j):
    pares = []
    for x in bases(p+1,r+2,j):
        for i,(n,d) in enumerate(cortes(x)):
            desfase = (p+r-n,p-d)
            if desfase in (Z,G) and contacto(x[:i],x[i:]):
                pares.append((x[:i],x[i:],desfase))
    return pares


@lru_cache(None)
def larga(p,r,j,y,ord_sup):
    # Las dos mitades deben funcionar por separado y el corte
    # se hace entre bloques enteros de la palabra inferior.
    for v,w,dif in largas_posibles(p,r,j):
        if cubre(v,y) and cubre(w,ord_sup,1,dif):
            return v,w,dif
    return None


def cortas(m,p,r):
    return range(2 if r==1<p else m)


def entra(m,p,r,y,modo):
    if modo=="C":
        return all(corta(p,r,j,y) is not None for j in cortas(m,p,r))
    return all(larga(p,r,j,y,estado) is not None
               for j in (m,m+1) for estado in ("LS","XX"))


def listas(opciones,signo):
    for lista in product(*opciones):
        ok = True
        for j,y in enumerate(lista):
            for x in lista[:j]:
                for s in ((1,-1) if j==1 else (signo,)):
                    if not (cubre(x,y,s) and cubre(y,x,-s)):
                        ok = False
                        break
                if not ok:
                    break
            if not (ok and cubre(y,y,1) and cubre(y,y,-1)):
                ok = False
                break
        if ok:
            yield lista


def hallar(p,r,color,e_max,modo):
    m = min(p,r)
    a,b = p-(color=="B"),r-(color=="C")
    E = min(a,b,max(1,e_max))
    opciones = [[color+x for x in bases(a,b,j)] for j in range(E+1)]
    primeras = [[y for y in fila if entra(m,p,r,y,modo)] for fila in opciones]
    segundas = {l[e_max]:l for l in listas(opciones,1)}
    for l in listas(primeras,-1):
        if l[e_max] in segundas:
            return l,segundas[l[e_max]]
    raise ValueError(("sin listas",p,r,color,e_max,modo,primeras,segundas))


def verificar():
    n = Counter()
    for p,r in product(range(1,6),repeat=2):
        m = min(p,r)
        if m>3 or abs(p-r)>2:
            continue
        n["tamaños"] += 1
        for color in "BC":
            for e_max in range(1+min(p-(color=="B"),r-(color=="C"))):
                for modo in (["C"] if m==1 else ["C","L"]):
                    a,d = hallar(p,r,color,e_max,modo)
                    if modo=="C":
                        entradas = [corta(p,r,j,x) for x in a for j in cortas(m,p,r)]
                    else:
                        entradas = []
                        for x,j,z in product(a,(m,m+1),("LS","XX")):
                            v,w,dif = larga(p,r,j,x,z)
                            entradas.append(v+"|"+w)
                    print(p,r,color,e_max,modo,",".join(a),",".join(d),",".join(entradas))
                    n["casos "+modo] += 1
                    n["terminales de entrada "+modo] += len(a)
    for k,v in sorted(n.items()):
        print(k,v)


if __name__=="__main__":
    verificar()
