"""Controles auxiliares de la cuarta ronda de Centros sobre dos ejes."""
from itertools import product


def cortes(palabra):
    c = [0]
    for peso in palabra:
        c.append(c[-1] + peso)
    return c


def escalera(palabra):
    return {(x, y) for q in cortes(palabra)[1:-1]
            for x in range(q) for y in range(sum(palabra)-q)}


def listas(d):
    for mascara in range(1 << (d-1)):
        v = [0] + [i for i in range(1, d) if mascara >> (i-1) & 1] + [d]
        yield tuple(y-x for x, y in zip(v, v[1:]))


def ventana(a, b, peso):
    return all(any(t <= p <= t+peso for p in cortes(b)) for t in cortes(a))


def verificar():
    pesos = [w for n in range(4) for w in product(range(1, 4), repeat=n)]
    nvent = nsec = 0
    for d in range(2, 7):
        palabras = list(listas(d))
        for a, b, w, h in product(palabras, palabras, range(1, 5), range(6)):
            s = (h,) if h else ()
            if ventana(a, b, w):
                if not escalera(a+s) <= escalera(b+(h+w,)):
                    raise AssertionError(("positivo", a, b, w, h))
                nvent += 1
            if ventana(a[::-1], b[::-1], w):
                if not escalera(s+a) <= escalera((h+w,)+b):
                    raise AssertionError(("negativo", a, b, w, h))
                nvent += 1
        # Para la identidad de la sección no hacen falta las ventanas.
        # Elegimos una composición reproducible de d para cada núcleo.
        for I, J in product(pesos, repeat=2):
            seccion = set()
            for i, a in enumerate(I):
                h = sum(I[:i])
                loc = palabras[(a+sum(J)+i) % len(palabras)]
                m = loc + ((h,) if h else ())
                t = {y for z, y in escalera(m) if z == d-1}
                anterior = {(x+a, y) for x, y in seccion}
                seccion = anterior | {(x, y) for y in t for x in range(a)}
            for j, b in enumerate(J):
                h = sum(I) + sum(J[:j])
                loc = palabras[(b+sum(I)+j) % len(palabras)]
                m = ((h,) if h else ()) + loc
                t = {x for x, z in escalera(m) if z == d-1}
                anterior = {(x, y+b) for x, y in seccion}
                seccion = anterior | {(x, y) for x in t for y in range(b)}
            if seccion != escalera(I[::-1]+J):
                raise AssertionError(("sección", d, I, J))
            nsec += 1
    print("Comparaciones de ventanas:", nvent)
    print("Secciones:", nsec)


if __name__ == "__main__":
    verificar()
