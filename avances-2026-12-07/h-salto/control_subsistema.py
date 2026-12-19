"""Prueba de la fórmula central por enumeración y numerador de incidencias.

Codex, a pedido de Alan Daitch. Ningún humano revisó este código.
"""
from collections import Counter
from itertools import accumulate, chain, permutations, product
from signal import alarm

from control_arco import ag, base, binario, controlar, exigir


def alturas(partes):
    resto = sum(partes)
    salida = []
    for m in partes:
        resto -= m
        salida.extend([resto] * m)
    return salida


def perfiles(punto, pesos, lineas):
    return sorted((sum(pesos.get(x, 0) for x in recta) for recta in lineas
                   if punto in recta and recta.intersection(pesos)), reverse=True)


def pila(pesos, lineas):
    """Busca un orden real con retroceso sólo en el núcleo de hasta 7 puntos."""
    def buscar(estado, anterior):
        if any(recta.issuperset(estado) for recta in lineas):
            return [], list(estado)
        for p in estado:
            nuevo = estado.copy()
            espesor = nuevo.pop(p)
            for partes in sorted(set(permutations(perfiles(p, nuevo, lineas)))):
                alturas_fila = alturas(partes)
                if anterior and any(h > a for a, h in zip(anterior, alturas_fila)):
                    continue
                cola = buscar(nuevo, alturas_fila)
                if cola is not None:
                    pisos, orden = cola
                    return [(espesor, alturas_fila)] + pisos, [p] + orden
        return None

    pisos, orden = buscar(pesos, None)
    G = set()
    inicio = 0
    for espesor, fila in pisos:
        G.update((x, y, z) for x, h in enumerate(fila) for y in range(h)
                 for z in range(inicio, inicio + espesor))
        inicio += espesor
    if pisos:
        controlar(G, pesos, lineas)
    return G, orden


def construir(t, gt, orden, q, w, lineas, tot):
    exterior = dict.fromkeys(q, w)
    partes = [perfiles(p, exterior, lineas) for p in orden]
    exigir(all(len(f.intersection(t)) < 2 or f.isdisjoint(q) for f in lineas), 'cerrado')
    E = [alturas(fila) for fila in partes]
    J = alturas([t[p] for p in orden])
    exigir(all(y < J[z] for x, y, z in gt), 'cara del núcleo')
    W, A = len(q) * w, len(J)
    longitudes = [len(f & q) for f in lineas if len(f & q) >= 2]
    gq = set()
    if max(longitudes) < len(q):
        # El índice de la pila queda en x. El extremo largo reduce la extensión en y.
        fondo = base(len(q), longitudes, 2, 1)
        gq = {(w*i+di, w*j+dj, w*k+dk) for j,k,i in fondo
              for di,dj,dk in product(range(w), repeat=3)}
        controlar(gq, exterior, lineas)
        exigir(all(y < E[-1][x] for x,y,z in gq), 'cara de la capa')
    h = list(chain.from_iterable([f] * t[p] for p, f in zip(orden, E)))
    central = {(x, y, z) for z in range(A) for x in range(W) for y in range(h[z][x]+J[z])}
    G = central | {(x+W,y,z) for x,y,z in gt} | {(x,y,z+A) for x,y,z in gq}
    pesos = t | exterior
    controlar(G, pesos, lineas)
    orden_extendido = orden + sorted(q)
    truncacion = alturas([pesos[p] for p in orden_extendido])
    exigir(all(y < truncacion[z] for x,y,z in G), 'herencia')
    tot['pegados'] += 1
    tot['monomios'] += len(G)
    if len({tuple(f) for f in partes}) > 1:
        tot['perfiles_distintos'] += 1
    if not gq:
        tot['capa_de_rango_dos'] += 1
    return pesos, G, orden_extendido


def main():
    alarm(65)
    tot = Counter()
    puntos, lineas, _ = binario(5)
    for n in (1, 3, 5, 6, 7):
        for i in range(3):
            t = {p: 1 + ((p*5 + i) % 7) for p in range(1, n+1)}
            gt, orden = pila(t, lineas)
            for d, w in [(3, 1+i%2), (4, 2-i%2)]:
                q = {p for p in puntos if 2**d <= p < 2**(d+1)}
                t, gt, orden = construir(t, gt, orden, q, w, lineas, tot)
    puntos, lineas, _ = ag(3,3)
    for n in (3, 6, 7):
        t = {p: 1 + ((p[0]+3*p[1]) % 5) for p in sorted(puntos)[:n]}
        gt, orden = pila(t, lineas)
        construir(t, gt, orden, set(sorted(puntos)[9:]), 2, lineas, tot)
    # Al recortar el exterior las masas de rayos pueden variar entre centros.
    puntos, lineas, _ = binario(4)
    for q in ({8,9,10,12,15}, {8,10,11,13,14,15}, {8,9,12}, {8,9}):
        for w in (1,2,4):
            t = {p: p+2 for p in (1,2,3)}
            orden = sorted(t, key=lambda p: perfiles(p, dict.fromkeys(q,1), lineas).count(2))
            construir(t, set(), orden, q, w, lineas, tot)
            t = {p: p+w for p in range(1,8)}
            gt, orden = pila(t, lineas)
            construir(t, gt, orden, q, w, lineas, tot)
    print(dict(tot))


if __name__ == '__main__':
    main()
