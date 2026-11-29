"""Verificacion por fuerza bruta de los Lemas 1 y 1' en transiciones abstractas.

Una transicion abstracta: pesos, bloques inferiores, centro q y bloques superiores.
Lema 1: un par inferior como maximo, y contiene a q. Todo orden superior anida en algun orden inferior.
Lema 1': dos pares inferiores P1 = {x1, y1} y P2 = {x2, y2}, el resto bloques de un punto.
  Hipotesis: a(x2), a(y2) <= a(x1) y max(a(x2), a(y2)) >= a(y1). Centro q = x1.
  Conclusion: todo orden superior anida en algun orden inferior.
Variante del Lema 1': G = {q} suelto, q de peso maximo, y un solo par inferior.
Tambien cuenta los casos que violan la hipotesis del Lema 1' y fallan (la hipotesis no sobra).
Uso: python3 verif_lemas.py pruebas semilla
"""
import itertools
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))


def cortes(orden, a):
    out, s = [], 0
    for b in orden[:-1]:
        s += sum(a[x] for x in b)
        out.append(s)
    return out


def anida(sup, inf, tau):
    return all(any(lp <= l <= lp + tau for l in inf) for lp in sup)


def cubre_todo(a, inferiores, superiores, tau):
    """Todo orden superior anida en algun orden inferior."""
    cortes_inf = [cortes(o, a) for o in itertools.permutations(inferiores)]
    for os_ in itertools.permutations(superiores):
        cs = cortes(os_, a)
        if not any(anida(cs, ci, tau) for ci in cortes_inf):
            return False
    return True


def particion_superior(rng, puntos, prohibidos):
    """Particion al azar en bloques de 1 o 2 puntos, sin los pares prohibidos."""
    while True:
        pts = list(puntos)
        rng.shuffle(pts)
        bl = []
        while pts:
            if len(pts) >= 2 and rng.random() < 0.5:
                bl.append((pts.pop(), pts.pop()))
            else:
                bl.append((pts.pop(),))
        if not any(set(b) in prohibidos for b in bl):
            return bl


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    cnt = {"lema1": [0, 0], "lema1p_con_hipotesis": [0, 0], "lema1p_sin_hipotesis": [0, 0], "variante_G_suelto": [0, 0]}
    for _ in range(pruebas):
        # puntos: 0 = q, 1 = y1 (o no existe), 2 = x2, 3 = y2, 4.. = bloques de un punto
        k = rng.randint(0, 3)
        tope = rng.choice([3, 6, 12, 40])
        # Lema 1
        n = 2 + k + rng.randint(1, 2)
        a = [rng.randint(1, tope) for _ in range(n)]
        con_x0 = rng.random() < 0.6
        resto = list(range(2, n))
        if con_x0:
            inf = [(0, 1)] + [(z,) for z in resto]
            sup = [(1,)] + particion_superior(rng, resto, [])
        else:
            inf = [(0,)] + [(z,) for z in [1] + resto]
            sup = particion_superior(rng, [1] + resto, [])
        if len(sup) >= 2:
            cnt["lema1"][0] += 1
            cnt["lema1"][1] += cubre_todo(a, inf, sup, a[0])
        # Lema 1'
        n = 4 + k
        a = [rng.randint(1, tope) for _ in range(n)]
        inf = [(0, 1), (2, 3)] + [(z,) for z in range(4, n)]
        sup = [(1,)] + particion_superior(rng, range(2, n), [{2, 3}])
        hip = a[2] <= a[0] and a[3] <= a[0] and max(a[2], a[3]) >= a[1]
        ok = cubre_todo(a, inf, sup, a[0])
        clave = "lema1p_con_hipotesis" if hip else "lema1p_sin_hipotesis"
        cnt[clave][0] += 1
        cnt[clave][1] += ok
        # variante: G = {0} suelto con peso maximo, un par (1, 2), sueltos 3..
        n = 3 + k + rng.randint(0, 1)
        a = [rng.randint(1, tope) for _ in range(n)]
        a[0] = max(a)
        inf = [(0,), (1, 2)] + [(z,) for z in range(3, n)]
        sup = particion_superior(rng, range(1, n), [{1, 2}])
        if len(sup) >= 2:
            cnt["variante_G_suelto"][0] += 1
            cnt["variante_G_suelto"][1] += cubre_todo(a, inf, sup, a[0])
    out = {"pruebas": pruebas, "semilla": semilla, "casos_y_exitos": cnt}
    json.dump(out, open(os.path.join(AQUI, "registros", "verif_lemas_%d.json" % semilla), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
