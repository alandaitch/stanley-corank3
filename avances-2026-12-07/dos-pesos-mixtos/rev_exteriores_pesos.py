"""Comprobación independiente de las tablas de EXTERIORES_PESOS.md.

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.
No hay prueba general. Se usan únicamente las tablas matemáticas de la nota.
"""
from itertools import groupby, permutations, product
from pathlib import Path
import re
import sys


def comprobar(condicion, *datos):
    if not condicion:
        raise ValueError(datos)


def tablas(ruta):
    # Las tres tablas se distinguen por sus cabeceras.
    salida = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if linea.startswith("| $("):
            salida.append({})
        elif re.match(r"^\|\s*\d+,", linea):
            clave, *resto = [t.strip() for t in linea.strip("|").split("|")]
            fila = tuple(map(int, clave.split(",")))
            comprobar(fila not in salida[-1], "fila duplicada", fila)
            salida[-1][fila] = resto
    return salida


def abrir(w):
    return w.replace("L", "BB").replace("S", "CC")


def prefijos(w):
    b = n = 0
    yield b, n
    for letra in w:
        bloque = {"B": "B", "C": "C", "X": "BC", "L": "BB", "S": "CC"}[letra]
        b += bloque.count("B")
        n += len(bloque)
        yield b, n


def inventario(w, b, c, s, inferior=False):
    comprobar(list(prefijos(w))[-1] == (b, b + c), w, b, c)
    comprobar(w.count("X") == s, w, s)
    if not inferior:
        comprobar(w.count("L") == (b-s)//2, w, b, s)
        comprobar(w.count("S") == (c-s)//2, w, c, s)
        return
    comprobar(w == abrir(w), w)
    # El máximo de parejas adyacentes exige a lo sumo un grupo impar.
    grupos = [(i, "".join(g)) for i, g in groupby(w)]
    for letra in "BC":
        impares = [j for j, (i, g) in enumerate(grupos) if i == letra and len(g) % 2]
        comprobar(len(impares) <= 1, w, impares)
        if letra == "C" and s and impares:
            j = impares[0]
            comprobar(any(0 <= u < len(grupos) and grupos[u][0] == "X"
                          for u in (j-1, j+1)), "contacto", w)


def cortes(vieja, nueva, signo, testigo=None):
    # Cada coordenada es una evaluación en un rayo extremo del cono.
    # (beta,gamma) = (1,0) y (1,1). El índice debe ser el mismo en ambos.
    antes = list(prefijos(abrir(vieja)))
    despues = list(prefijos(nueva))
    if testigo is not None:
        if testigo in ("-", "–"):
            testigo = ""
        indices = [0, *map(int, testigo), len(nueva)]
        comprobar(len(indices) == len(antes), vieja, nueva, testigo)
    for j, (b, n) in enumerate(antes):
        destinos = [indices[j]] if testigo is not None else range(len(despues))
        comprobar(any(0 <= i < len(despues) and
                      0 <= signo*(despues[i][0]-b) <= 1 and
                      0 <= signo*(despues[i][1]-n) <= 1 for i in destinos),
                  "sin corte", vieja, nueva, signo, testigo, j)
    return len(antes)-2


def verificar_especiales(esp, pasos):
    claves = {(1, 1), (1, 2), (2, 1), (2, 2), (3, 2), (2, 3)}
    comprobar(set(esp) == set(pasos) == claves, "paquetes")
    transiciones = cantidad = 0
    for (p, q), estados in esp.items():
        comprobar(len(estados) == 3, estados)
        for i, w in enumerate(estados):
            comprobar(bool(w) == (i <= min(p, q)), p, q, i)
            if w:
                inventario(w, p, q, i)
                for signo in (1, -1):
                    cortes(w, w, signo)
        arcos = [(0, 1), (1, 0), (0, 2), (1, 2), (2, 0), (2, 1)]
        for (a, b), dato in zip(arcos, pasos[p, q], strict=True):
            if not estados[a] or not estados[b]:
                comprobar(not dato, p, q, a, b, dato)
                continue
            signos = (1,) if a == 2 else (-1,) if b == 2 else (1, -1)
            for signo, testigo in zip(signos, dato.split("/"), strict=True):
                cantidad += cortes(estados[a], estados[b], signo, testigo)
                transiciones += 1
    print("Especiales con cambio. Transiciones y cortes internos", transiciones, cantidad)


def familias(esp, b, c):
    m = min(b, c)
    h = (m-1)//2
    f = abs(b-c)//2
    especiales = esp[b-2*h-2*f*(b>c), c-2*h-2*f*(c>b)]
    for orden in permutations(range(h+f+1)):
        lista = []
        for s in range(m+1):
            t = min(s//2, h)
            partes = ["XX"]*t + ["LS"]*(h-t) + ["L" if b>c else "S"]*f
            partes.append(especiales[s-2*t])
            lista.append("".join(partes[i] for i in orden))
        yield lista


def verificar_entradas(esp, nucleos):
    entradas = cantidad = 0
    for (b, c, k), (r, lista, testigos) in nucleos.items():
        inventario(r, b-1, c, k, inferior=True)
        palabras = lista.split(" / ")
        comprobar(max(b, c) <= 5, "tamaño de núcleo", b, c)
        comprobar(palabras in familias(esp, b, c), "orden físico", b, c, k)
        for s, (w, testigo) in enumerate(zip(palabras, testigos.split(" / "), strict=True)):
            inventario(w, b, c, s)
            cantidad += cortes(r, w, 1, testigo)
            entradas += 1
            for t, u in enumerate(palabras):
                cortes(w, u, 1 if t <= s else -1)
    print("Núcleos, entradas y cortes internos", len(nucleos), entradas, cantidad)


def verificar_reducciones(nucleos):
    # Prueba complementaria de los cuatro esquemas para b+c <= 12.
    vistos = {}
    irreducibles = set()
    for suma in range(2, 13):
        for b in range(1, suma):
            c = suma-b
            m = min(b, c)
            for k in range(min(b-1, c)+1):
                clave = b, c, k
                if c >= b+2:
                    r, ps = vistos[b, c-2, k]
                    r, ps = r+"CC", [p+"S" for p in ps]
                elif b >= c+2 and b >= k+3:
                    r, ps = vistos[b-2, c, k]
                    r, ps = r+"BB", [p+"L" for p in ps]
                elif m >= 3 and (k >= 3 or (k == 2 and c % 2 == 0)):
                    r, ps = vistos[b-2, c-2, k-2]
                    r = "XX"+r
                    ps = ["LS"+p for p in ps[:2]] + ["XX"+p for p in ps]
                elif m >= 3 and b >= k+3 and c >= k+2:
                    r, ps = vistos[b-2, c-2, k]
                    r += "BBCC"
                    ps = [p+"LS" for p in ps[:2]] + [p+"XX" for p in ps]
                else:
                    irreducibles.add(clave)
                    r, lista, _ = nucleos[clave]
                    ps = lista.split(" / ")
                inventario(r, b-1, c, k, inferior=True)
                comprobar(len(ps) == m+1, clave, ps)
                for s, p in enumerate(ps):
                    inventario(p, b, c, s)
                    cortes(r, p, 1)
                for s, t in product(range(m+1), repeat=2):
                    cortes(ps[s], ps[t], 1 if t <= s else -1)
                vistos[clave] = r, ps
    comprobar(irreducibles == set(nucleos), "irreducibles", irreducibles)
    print("Prueba complementaria para b+c <= 12. Triples", len(vistos))


if __name__ == "__main__":
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("EXTERIORES_PESOS.md")
    especiales, cambios, entradas = tablas(destino)
    verificar_especiales(especiales, cambios)
    verificar_entradas(especiales, entradas)
    verificar_reducciones(entradas)
