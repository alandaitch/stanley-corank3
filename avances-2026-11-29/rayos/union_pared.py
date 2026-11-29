"""Union de criterios: los de esta carpeta y los de la carpeta `pared`.

Genera subconjuntos de PG(2, q) que conservan enteras varias rectas por un punto p (modo "plano" de caza2.py).
Para cada uno aplica los criterios de esta carpeta. Si ninguno vale, aplica los de `pared`
(funcion `teoremas` de `pared/cobertura_total.py`). Informa que queda sin cubrir por la union.
Uso: python3 union_pared.py semilla cantidad [cuantos casos pasar a `pared`] [modo: plano, azar, td] [todos]
"""
import os
import sys
import time
from collections import Counter
from random import Random

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rayos as R
import grandes as G
import hueco_td as HT

PARED = os.path.normpath(os.path.join(AQUI, "..", "pared"))


def criterios_pared(casos, limite=240):
    """Teoremas de la carpeta `pared` que aplican a cada caso (m, rectas, p).

    Corre el codigo de esa carpeta en un proceso aparte, porque hay modulos con el mismo nombre.
    Devuelve una lista de listas de nombres, o None si el proceso no termina a tiempo.
    """
    import json
    import subprocess
    import tempfile
    guion = (
        "import json, sys\n"
        "sys.path.insert(0, '.')\n"
        "import cobertura_total as CT\n"
        "casos = json.load(open(sys.argv[1]))\n"
        "out = []\n"
        "for d in casos:\n"
        "    try:\n"
        "        out.append(sorted(CT.teoremas(d['m'], [tuple(L) for L in d['R']], d['p'])))\n"
        "    except Exception as ex:\n"
        "        out.append(['error ' + type(ex).__name__])\n"
        "print('RESULTADO ' + json.dumps(out))\n"
    )
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump([{"m": m, "R": [list(L) for L in rectas], "p": p} for m, rectas, p in casos], f)
        nombre = f.name
    try:
        res = subprocess.run([sys.executable, "-c", guion, nombre], cwd=PARED, capture_output=True, text=True, timeout=limite)
    except subprocess.TimeoutExpired:
        return None
    finally:
        os.remove(nombre)
    for linea in res.stdout.splitlines():
        if linea.startswith("RESULTADO "):
            return json.loads(linea[len("RESULTADO "):])
    return None


def generar(rng, modo="plano"):
    if modo == "azar":
        # subconjunto al azar de PG(2, q) y un punto p al azar
        q = rng.choice((7, 8, 9))
        m, rectas = G.plano_proyectivo(q)
        t = rng.randint(30, min(m, 60))
        m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
        return m2, r2, rng.randrange(m2)
    if modo == "plano2":
        # pocas rectas enteras por p y muchos puntos mas: exteriores mas largas que los rayos
        q = rng.choice((7, 8, 9))
        m, rectas = G.plano_proyectivo(q)
        por_centro = [L for L in rectas if 0 in L]
        enteras = rng.sample(por_centro, rng.randint(3, 5))
        puntos = set([0])
        for L in enteras:
            puntos |= set(L)
        resto = [x for x in range(m) if x not in puntos]
        puntos |= set(rng.sample(resto, rng.randint(13, min(len(resto), 40))))
        orden = sorted(puntos)
        m2, r2 = G.restringir(rectas, orden)
        return m2, r2, orden.index(0)
    if modo == "td":
        # diseno transversal con exteriores aisladas, recortado al azar
        g = rng.choice((7, 11))
        s0 = rng.randint(3, g - 3)
        c2 = rng.randint(0, (g - s0) // 2)
        c1 = rng.randint(max(c2, 1), g - s0 - c2)
        m, rectas = HT.construir(g, s0, c1, c2)
        quitar = rng.randint(0, m // 5)
        puntos = sorted(rng.sample(range(1, m), m - 1 - quitar)) + [0]
        m2, r2 = G.restringir(rectas, puntos)
        return m2, r2, sorted(puntos).index(0)
    q = rng.choice((5, 7, 8, 9))
    m, rectas = G.plano_proyectivo(q)
    por_centro = [L for L in rectas if 0 in L]
    enteras = rng.sample(por_centro, rng.randint(3, min(len(por_centro), 7)))
    puntos = set([0])
    for L in enteras:
        puntos |= set(L)
    resto = [x for x in range(m) if x not in puntos]
    puntos |= set(rng.sample(resto, rng.randint(0, min(len(resto), 12))))
    orden = sorted(puntos)
    m2, r2 = G.restringir(rectas, orden)
    return m2, r2, orden.index(0)


if __name__ == "__main__":
    semilla, cantidad = int(sys.argv[1]), int(sys.argv[2])
    maximo = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    modo = sys.argv[4] if len(sys.argv) > 4 else "plano"
    todos = len(sys.argv) > 5 and sys.argv[5] == "todos"
    rng = Random(semilla)
    vistos = set()
    cuenta = Counter()
    pendientes = []
    for it in range(cantidad):
        m, rectas, p = generar(rng, modo)
        if not G.no_colineal(m, rectas):
            continue
        rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
        if (rayos, exts) in vistos:
            continue
        vistos.add((rayos, exts))
        if max([x for x in rayos if x >= 2] + list(exts)) == sum(rayos):
            continue
        propios = HT.criterios(rayos, exts)
        if propios:
            cuenta["cubierto por esta carpeta"] += 1
        if not propios or todos:
            pendientes.append((m, rectas, p, rayos, exts, bool(propios)))
    pendientes.sort(key=lambda x: x[0])
    pendientes = pendientes[:maximo]
    otros = criterios_pared([(x[0], x[1], x[2]) for x in pendientes])
    print("semilla %d modo %s | perfiles %d | cubiertos por esta carpeta: %d | pasados a `pared` (los %d menores%s): %d" % (
        semilla, modo, len(vistos), cuenta["cubierto por esta carpeta"], maximo, ", todos" if todos else ", sin cubrir aqui", len(pendientes)))
    if otros is None:
        print("   el codigo de `pared` no termino a tiempo")
    else:
        res = Counter()
        for (m, rectas, p, rayos, exts, mio), ts in zip(pendientes, otros):
            T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
            res[("aqui si" if mio else "aqui no", "pared si" if ts else "pared no")] += 1
            if not ts and not mio:
                import json
                nombre = os.path.join(AQUI, "registros", "sin_union_%s_%d_%dpuntos.json" % (modo, semilla, m))
                json.dump({"m": m, "p": p, "rectas": [list(L) for L in rectas]}, open(nombre, "w"))
            if not ts or not mio:
                print("   %d puntos | rayos %s | exteriores %s | aqui: %s | pared: %s | algoritmo T termina: %s" % (
                    m, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True)), "si" if mio else "no", ",".join(ts) if ts else "ninguno", T))
        print("   resumen: %s" % dict(sorted(res.items())))
