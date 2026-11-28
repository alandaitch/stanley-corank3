"""Teorema B (puntas pesadas): construccion sin busqueda.

Un bloque del piso s es pesado si su masa es al menos el peso del centro siguiente mas 2.
Hipotesis: cada piso tiene a lo sumo dos bloques pesados.
La construccion pone los bloques pesados en las puntas de cada piso.
"""
from bloques import pisos_de_orden


def masa(a, b):
    return sum(a[x] for x in b)


def pesados_por_piso(m, rectas, a, orden):
    """Cantidad de bloques pesados de cada piso (el ultimo piso da 0)."""
    pisos = pisos_de_orden(m, rectas, orden)
    out = []
    for s, (j, bl, _) in enumerate(pisos):
        if s + 1 == len(pisos):
            out.append(0)
        else:
            t = a[pisos[s + 1][0]]
            out.append(sum(1 for b in bl if masa(a, b) >= t + 2))
    return out


def construir(m, rectas, a, orden):
    """Devuelve la pila [(centro, bloques ordenados)] o None si falla la hipotesis."""
    pisos = pisos_de_orden(m, rectas, orden)
    if pisos is None:
        return None
    k = len(pisos)
    pila = []
    f = [0, 0]  # exigencias de masa para el primer y el ultimo bloque
    for s, (j, bl, _) in enumerate(pisos):
        ultimo = s + 1 == k
        t2 = None if ultimo else a[pisos[s + 1][0]]
        pes = [] if ultimo else [b for b in bl if masa(a, b) >= t2 + 2]
        if len(pes) > 2:
            return None
        puntas = [None, None]
        if len(pes) == 2:
            puntas = [pes[0], pes[1]]
        elif len(pes) == 1:
            H = pes[0]
            exig = [i for i in (0, 1) if f[i] >= 2]
            if len(exig) <= 1:
                i = exig[0] if exig else 0
                puntas[i] = H
            else:
                E, i = None, None
                for i2 in (0, 1):
                    for b in bl:
                        if b != H and masa(a, b) >= f[i2]:
                            E, i = b, i2
                            break
                    if E is not None:
                        break
                assert E is not None, "el Teorema B garantiza este bloque"
                puntas[i] = E
                puntas[1 - i] = H
        else:
            exig = [i for i in (0, 1) if f[i] >= 2]
            if len(exig) == 1:
                i = exig[0]
                puntas[i] = max(bl, key=lambda b: masa(a, b))
            elif len(exig) == 2:
                hecho = False
                for E1 in bl:
                    if masa(a, E1) < f[0]:
                        continue
                    for E2 in bl:
                        if E2 != E1 and masa(a, E2) >= f[1]:
                            puntas = [E1, E2]
                            hecho = True
                            break
                    if hecho:
                        break
                assert hecho, "el Teorema B garantiza estos bloques"
        medio = [b for b in bl if b not in puntas]
        if puntas[0] is None:
            puntas[0] = medio.pop(0)
        if puntas[1] is None:
            puntas[1] = medio.pop()
        sec = [puntas[0]] + medio + [puntas[1]]
        assert masa(a, sec[0]) >= f[0] and masa(a, sec[-1]) >= f[1]
        pila.append((j, sec))
        if not ultimo:
            f = [max(masa(a, sec[0]) - t2, 0), max(masa(a, sec[-1]) - t2, 0)]
    return pila


def hipotesis_B(m, rectas, a, orden):
    """Hipotesis del Teorema B para cualquier espacio lineal.

    Cada piso tiene a lo sumo dos bloques pesados. Cada bloque pesado es fino.
    Un bloque pesado B es fino si masa(B) - tau <= a_z para todo z de B distinto de q.
    Aqui q es el centro siguiente y tau es su peso.
    """
    pisos = pisos_de_orden(m, rectas, orden)
    if pisos is None:
        return False
    for s, (j, bl, _) in enumerate(pisos[:-1]):
        q = pisos[s + 1][0]
        t = a[q]
        pes = [b for b in bl if masa(a, b) >= t + 2]
        if len(pes) > 2:
            return False
        for b in pes:
            if any(masa(a, b) - t > a[z] for z in b if z != q):
                return False
    return True
