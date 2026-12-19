"""Tabla de ESTRELLAS.md, Python 3.10+. Ningún humano revisó este texto."""
from collections import Counter
from functools import cache
from itertools import permutations

PASO = dict(B=(1, 1), C=(1, 0), L=(2, 2), S=(2, 0), X=(2, 1))


@cache
def cortes(w):
    n = d = 0
    resultado = [(0, 0)]
    for letra in w:
        i, j = PASO[letra]
        n += i
        d += j
        resultado.append((n, d))
    return tuple(resultado)


@cache
def sirve(v, w, signo=1):
    abiertos = v.replace("L", "BB").replace("S", "CC")
    return all(any(a-n in (0, signo) and b-d in (0, signo)
                   for a, b in cortes(w)) for n, d in cortes(abiertos))


@cache
def palabras(p, r, j):
    """Máximas parejas puras en el resto. No se impone aún el contacto."""
    b, c = p-j, r-j
    if min(b, c, j) < 0:
        return ()
    letras = "X"*j + "L"*(b//2) + "S"*(c//2) + "B"*(b % 2) + "C"*(c % 2)
    return tuple(sorted({"".join(a) for a in permutations(letras)}))


def contacto(v):
    return "CX" in v or "XC" in v


@cache
def corta(p, r, k, w):
    for v in palabras(p-1, r, k):
        if k and "C" in v and not contacto(v):
            continue
        if sirve(v, w):
            return v
    if k == 0 and w in ("CLC", "CLCL", "CLCS"):
        v = "CBC" + w[3:]
        if cortes(v)[-1] == (p-1+r, p-1) and sirve(v, w):
            return v
    return None


@cache
def larga(p, r, j, w, z):
    for a in (0, 1):  # Desfase de longitud en la marca.
        for l in range(j+1):
            for v in palabras(p, r-a, l):
                for u in palabras(1, 2+a, j-l):
                    if (v+u).count("B") > 1 or (v+u).count("C") > 1:
                        continue
                    if "C" in v+u and not (contacto(v) or contacto(u)):
                        continue
                    if sirve(v+u, w+z):
                        return v, u
    return None


def lista(p, r, color, fin, signo, prefijo=()):
    """Signo de las subidas, excepto 0 a 1 que exige ambos."""
    j = len(prefijo)
    if j > fin:
        yield prefijo
        return
    for t in palabras(p-(color == "B"), r-(color == "C"), j):
        w = color + t
        signos = (-1, 1) if j == 1 else (signo,)
        if all(sirve(v, w, s) and sirve(w, v, -s) for v in prefijo for s in signos):
            yield from lista(p, r, color, fin, signo, prefijo+(w,))


def entradas(p, r, w, extensa):
    m = min(p, r)
    if extensa:
        return [larga(p, r, j, w, z) for j in (m, m+1) for z in ("XX", "LS")]
    return [corta(p, r, j, w) for j in range(m + (r == 1 < p))]


def prueba(p, r, color, estrella, extensa):
    fin = min(p-(color == "B"), r-(color == "C"), max(1, estrella))
    for primera in lista(p, r, color, fin, -1):
        datos = [v for w in primera for v in entradas(p, r, w, extensa)]
        if None in datos:
            continue
        for segunda in lista(p, r, color, fin, 1):
            if primera[estrella] == segunda[estrella]:
                return primera, segunda, datos
    raise ValueError((p, r, color, estrella, extensa))


def main():
    cuenta = Counter()
    for p in range(1, 6):
        for r in range(1, 6):
            if abs(p-r) > 2 or min(p, r) > 3:
                continue
            cuenta["inventarios"] += 1
            for color in "BC":
                tope = min(p-(color == "B"), r-(color == "C"))
                for estrella in range(tope+1):
                    for extensa in range(1 + (min(p, r) >= 2)):
                        a, d, datos = prueba(p, r, color, estrella, extensa)
                        modo = "larga" if extensa else "corta"
                        print(p, r, color, estrella, modo, ",".join(a), ",".join(d))
                        cuenta["casos "+modo] += 1
                        cuenta["entradas "+modo] += len(datos)
    for k in sorted(cuenta):
        print(k, cuenta[k])


if __name__ == "__main__":
    main()
