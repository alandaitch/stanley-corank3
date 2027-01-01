"""Reconstrucción directa de los ideales y recorrido del tablero del §3."""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Se requieren aserciones activas")


def entero(x):
    return type(x) is int and x >= 0


def comprobar_ideal(h, maximales):
    r = len(h) - 1
    assert r >= 1 and all(entero(x) and x > 0 for x in h)
    assert 1 <= len(maximales) == h[r] <= 6
    assert all(len(p) == 3 and all(map(entero, p)) and sum(p) == r for p in maximales)
    assert len(set(map(tuple, maximales))) == len(maximales)
    divisores = set()
    for p in maximales:
        divisores.update(product(*(range(a + 1) for a in p)))
    cuenta = Counter(map(sum, divisores))
    assert tuple(cuenta[d] for d in range(r + 1)) == h


def T(celdas):
    return (celdas | {(i - 1, j) for i, j in celdas if i}
            | {(i, j - 1) for i, j in celdas if j})


def comprobar_tablero(h):
    r = len(h) - 1
    g = [max(x - y, 0) for x, y in zip(h, (0,) + h[:-1])]
    q = max(d for d, x in enumerate(g) if x)
    B = {(i, j) for i in range(q + 1) for j in range(q + 1 - i) if i < g[i + j]}
    assert r - q >= 2 and T(B) == B and len(B) == h[q] <= 12
    probados = alcanzan = soluciones = 0
    for eleccion in combinations(sorted(B), h[r]):
        probados += 1
        s = set(eleccion)
        cantidades = [len(s)]
        for _ in range(r - q):
            s = T(s)
            cantidades.append(len(s))
        if s == B:
            alcanzan += 1
            if cantidades == list(reversed(h[q:])):
                soluciones += 1
    assert soluciones == 0, (h, soluciones)
    return len(B), probados, alcanzan, soluciones


archivo = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent.parent / "perfiles_166.json"
datos = json.loads(archivo.read_text(encoding="utf-8"))
assert len(datos) == 166
vistos = set()
por_grado = defaultdict(Counter)
mayor = 0
for perfil in datos:
    h = tuple(perfil["h"])
    assert h not in vistos, h
    vistos.add(h)
    comprobar_ideal(h, perfil["maximales"])
    tamano, pruebas, alcanzan, soluciones = comprobar_tablero(h)
    mayor = max(mayor, tamano)
    por_grado[len(h) - 1].update(perfiles=1, generadores=h[-1], subconjuntos=pruebas,
                               llegan_a_B=alcanzan, soluciones=soluciones,
                               perfiles_con_llegada=int(alcanzan > 0))

campos = ["perfiles", "generadores", "subconjuntos", "llegan_a_B", "soluciones", "perfiles_con_llegada"]
print("r", *campos)
suma = Counter()
for r in sorted(por_grado):
    cuenta = por_grado[r]
    print(r, *(cuenta[k] for k in campos))
    suma.update(cuenta)
print("total", *(suma[k] for k in campos))
print("minimo_maximales", min(h[-1] for h in vistos), "maximo_maximales", max(h[-1] for h in vistos))
print("perfiles_distintos", len(vistos), "ideales_comprobados", len(datos), "mayor_tablero", mayor)
