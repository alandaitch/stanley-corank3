"""Control independiente de los contactos al compensar. Python 3."""
from collections import Counter


def rect(tab, x, y, w, h):
    for i in range(x, x+w):
        for j in range(y, y+h):
            assert (i, j) not in tab
            tab[i, j] = x+w-1-i+y+h-1-j


def insertar(old, x, y, u, v, corto, superior, solo=False):
    nueva = {(i, j+3) if i < x else (i+3, j): a
             for (i, j), a in old.items()}
    if solo:
        for i in range(x):
            rect(nueva, i, 0, 1, 3)
        for j in range(y):
            rect(nueva, x, j, 3, 1)
        return nueva
    h = {}
    left = int(y == 0)
    if left:
        rect(h, 0, 0, 1, 2)
        rect(h, 0, 2, 1, 1)
    assert not (x-u-corto-left) % 3
    for a in range(left, x-u-corto, 3):
        rect(h, a, 0, 3, 3)
    if corto:
        rect(h, x-u-corto, 0, corto, 3)
    for i in range(x-u, x):
        rect(h, i, 0, 1, 2)
    rect(h, x-u, 2, u, 1)
    b = 0
    while b < y:
        if v == 2 and b == 0:
            for a in range(x, x+3):
                rect(h, a, 0, 1, 2)
            b += 2
        elif v == 1 and b == (y-1 if superior else 3):
            rect(h, x, b, 2, 1)
            rect(h, x+2, b, 1, 1)
            b += 1
        else:
            rect(h, x, b, 3, 3)
            b += 3
    assert len(h) == 3*(x+y) and not set(nueva).intersection(h)
    nueva.update(h)
    cuenta = Counter(h.values())
    for w, alto, veces in [(2, 4, 1), (2, 2, 1), (1, 2, -6),
                           (3, corto, -1), (3, 3, -(x+y-corto)//3)]:
        for a in range(w):
            for b in range(alto):
                cuenta[a+b] += veces
    assert not any(cuenta.values())
    return nueva


def comprobar(tab):
    for (i, j), a in tab.items():
        if a:
            assert a == 1+min(tab.get((i+1, j), 100), tab.get((i, j+1), 100))
    return len(tab)


def prueba(x, y, u, v, corto, ordinaria, alto, giro):
    tab = {}
    for i in range(x-2):
        for j in range(0, y+6, 2):
            rect(tab, i, j, 1, 2)
    # La columna derecha tiene una base de edad tres lo más alta posible.
    top = max(0, (y-3)//4)*4 if alto else 0
    for j in range(0, top, 4):
        rect(tab, x-2, j, 2, 4)
    for j in range(top, y+6, 3):
        rect(tab, x-2, j, 2, 3)
    # Se da a la primera tira solo la protección que pide a la derecha.
    for j in range(y):
        protege = not ordinaria and (j >= (2 if v == 2 else 0)
                                     and (j-(2 if v == 2 else 0)) % 3 == 0
                                     and j+3 <= y)
        if protege:
            rect(tab, x, j, 2, 1)
        else:
            rect(tab, x, j, 1, 1)
            rect(tab, x+1, j, 1, 1)
    if ordinaria:
        tab = insertar(tab, x, y, 0, 0, 0, False, True)
    celdas = 0
    for k in range(4):
        tab = insertar(tab, x, y, u, v, corto, k == 0 and not ordinaria)
        celdas += comprobar(tab)
    if giro:
        # En el siguiente corte la base de H y V anteriores queda bajo treses.
        z = x+12
        techo = {(i, j+3) if i < z else (i+3, j): a
                 for (i, j), a in tab.items()}
        for i in range(0, z, 3):
            rect(techo, i, 0, min(z-i, 3), 3)
        for j in range(y):
            rect(techo, z, j, 3, 1)
        celdas += comprobar(techo)
    return celdas


if __name__ == "__main__":
    n = c = 0
    for x in [88, 92, 90]:
        for y in [0, 2, 4, 8, 10, 14, 16, 20, 22, 26, 28]:
            if not y and x != 90 or y and x == 90:
                continue
            u, v, corto = {(1, 2): (1, 2, 0), (2, 1): (2, 1, 0),
                           (1, 1): (2, 1, 2), (2, 2): (1, 2, 1),
                           (0, 0): (2, 0, 0)}[x % 3, y % 3]
            for ordinaria in [False, True]:
                for alto in [False, True]:
                    for giro in [False, True]:
                        if x == 90 and (giro or ordinaria):
                            continue
                        c += prueba(x, y, u, v, corto, ordinaria, alto, giro)
                        n += 1
    print("Pruebas de contacto", n, "celdas", c)
