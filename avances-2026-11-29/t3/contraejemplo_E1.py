"""Contraejemplos a 'E1 implica vivo' y a 'Em implica vivo' en AG(2,3). Dos programas.

E1: el bloque del punto mas pesado esta en una punta del primer piso.
Em: el bloque de masa maxima esta en una punta del primer piso.
Programa 1: pisos.Pisos.vivo (enumeracion con memoria). Programa 2: buscador.Busca.resolver.
Tambien confirma que el primer centro si admite pila con otro orden del primer piso.
"""
from base import Busca, ag23
from pisos import Pisos

m, R = ag23()
casos = [
    ("E1 con punto mas pesado unico", [72, 1328, 584, 1384, 351, 43, 1080, 1672, 138], 8, [[6, 7], [1, 3], [0, 4], [2, 5]]),
    ("Em", [3, 25, 15, 1, 23, 8, 6, 26, 19], 0, [[3, 6], [5, 7], [1, 2], [4, 8]]),
]
for nombre, a, p, orden in casos:
    P = Pisos(m, R, a)
    full = (1 << m) - 1
    Qn = full & ~(1 << p)
    bl = [sum(1 << x for x in b) for b in orden]
    assert sorted(bl) == sorted(P.bloques(full, p))
    c = P.cortes([P.masa(b) for b in bl])
    v1 = P.vivo(Qn, c)
    B = Busca(m, R, a, modo="A")
    v2 = B.resolver(Qn, c) is not None
    pts = P.puntos(Qn)
    pesado = max(pts, key=lambda x: a[x])
    masas = [P.masa(b) for b in bl]
    e, _ = Busca(m, R, a, modo="A").buscar(primero=p)
    vivos = sum(1 for o in P.ordenes_anidados(full, p, None) if P.vivo(Qn, P.cortes([P.masa(b) for b in o])))
    print(nombre)
    print("  pesos", a, "primer centro", p, "orden", orden)
    print("  punto mas pesado", pesado, "masas de bloques", masas)
    print("  vivo segun programa 1:", v1, " segun programa 2:", v2)
    print("  pila con ese primer centro y otro orden:", e, " ordenes vivos del primer piso:", vivos, "de 24")
