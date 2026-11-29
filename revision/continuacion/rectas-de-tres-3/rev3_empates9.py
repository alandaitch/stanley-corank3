"""Pesos casi iguales con empates en 9 puntos (catalogo propio): pila real para pi(p1, rango) con desempate por numero.
Prueba la parte "con empates" del Teorema D9 (Proposicion E, (iii) => (i)).
Uso: python3 rev3_empates9.py N semilla"""
import json, random, sys
from rev3_lib import Geo, buscar, compat_numerica, orden_borrado, pisos, verificar_ideal

N, sem = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(sem)
cat = json.load(open("catalogo_pts_9.json"))
ok = mal = idok = 0
for it in range(N):
    g = Geo(9, [tuple(t) for t in rnd.choice(cat)])
    D = rnd.choice([1, 1, 2, 3])
    e = [rnd.randint(0, D) for _ in range(9)]
    e = [x - min(e) for x in e]
    Dm = max(e)
    w0 = 7 * Dm + 1
    a = [w0 + x for x in e]
    rango = [0] * 9
    for k, x in enumerate(sorted(range(9), key=lambda x: (-a[x], x))):
        rango[x] = k
    hall = None
    for p1 in range(9):
        P = pisos(g, orden_borrado(g, p1, rango))
        st = buscar(P, compat_numerica(P, a))
        if st is not None:
            hall = (P, st)
            break
    if hall is None:
        mal += 1
        print("SIN PILA", g.ternas, a, flush=True)
        continue
    ok += 1
    v, _ = verificar_ideal(g, a, hall[0], hall[1], explicito_hasta=0)
    idok += v
print("instancias", N, "con pila", ok, "sin pila", mal, "ideales correctos", idok)
