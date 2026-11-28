"""Cadenas con pocos candidatos por piso.

Cada regla da una lista corta de ordenes candidatos por piso.
Una programacion dinamica decide si existe una cadena anidada de candidatos.
"""
from bloques import cortes, orden_r1, pisos_de_orden


def masa(a, b):
    return sum(a[x] for x in b)


def candidatos(regla, a, bloques, q):
    """Ordenes candidatos de un piso. q es el centro siguiente (None en el ultimo piso)."""
    por_masa = sorted(bloques, key=lambda b: (masa(a, b), b))
    if q is None:
        return [por_masa, por_masa[::-1]]
    G = [b for b in bloques if q in b][0]
    resto = [b for b in por_masa if b != G]
    if regla == "alt":  # G en una punta; el resto crece al alejarse de G
        return [[G] + resto, resto[::-1] + [G]]
    if regla == "alt_dec":  # G en una punta; el resto decrece al alejarse de G
        return [[G] + resto[::-1], resto + [G]]
    if regla == "alt_ambas":
        return [[G] + resto, resto[::-1] + [G], [G] + resto[::-1], resto + [G]]
    if regla == "orden":  # todo ordenado por masa
        return [por_masa, por_masa[::-1]]
    if regla == "valle":  # mas pesados en las puntas, alternando
        izq, der = [], []
        for i, b in enumerate(por_masa[::-1]):
            (izq if i % 2 == 0 else der).append(b)
        v = izq + der[::-1]
        return [v, v[::-1]]
    raise ValueError(regla)


def existe_cadena(m, rectas, a, orden, regla):
    """Devuelve la pila [(centro, orden de bloques)] o None."""
    pisos = pisos_de_orden(m, rectas, orden)
    if pisos is None:
        return None
    k = len(pisos)
    cands = []
    for s, (j, bl, _) in enumerate(pisos):
        q = pisos[s + 1][0] if s + 1 < k else None
        cands.append(candidatos(regla, a, bl, q))
    # hacia atras: vivos[s] = candidatos de s con continuacion
    sig = [dict() for _ in range(k)]
    vivos = [set() for _ in range(k)]
    vivos[k - 1] = set(range(len(cands[k - 1])))
    for s in range(k - 2, -1, -1):
        tau = a[pisos[s + 1][0]]
        for i, inf in enumerate(cands[s]):
            ci = cortes(a, inf)
            for i2 in vivos[s + 1]:
                cs = cortes(a, cands[s + 1][i2])
                if all(any(lp <= l <= lp + tau for l in ci) for lp in cs):
                    vivos[s].add(i)
                    sig[s][i] = i2
                    break
    if not vivos[0]:
        return None
    i = min(vivos[0])
    out = []
    for s in range(k):
        out.append((pisos[s][0], cands[s][i]))
        if s + 1 < k:
            i = sig[s][i]
    return out
