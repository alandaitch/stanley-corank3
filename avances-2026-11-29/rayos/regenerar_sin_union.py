"""Regenera los cuatro pares fuera de la union por tamano y les aplica el teorema M completo de `pared`.

Los pares salen del generador "plano2" de union_pared.py con las semillas 41, 42 y 43.
El generador es determinista. El programa busca cada perfil anotado en los registros.
Guarda los pares en registros/sin_union_plano2_formato_pared.json, con el formato de `pared`.
Despues corre `union_m_completo.py` de `pared` (todos los cortes de rayos) sobre ese archivo.
Uso: python3 regenerar_sin_union.py ITERACIONES SEGUNDOS_POR_CASO
"""
import functools
import json
import os
import subprocess
import sys
from random import Random

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import grandes as G
import union_pared as U

PARED = os.path.normpath(os.path.join(AQUI, "..", "pared"))

# El plano de cada orden se construye una sola vez. No usa el generador de azar.
G.plano_proyectivo = functools.lru_cache(maxsize=None)(G.plano_proyectivo)


def clave(rayos, exts):
    return (tuple(sorted(rayos, reverse=True)), tuple(sorted(exts, reverse=True)))


def expandir(d):
    return [x for x, c in d.items() for _ in range(c)]


BUSCADOS = {
    41: [clave(expandir({9: 4, 6: 3, 5: 1, 4: 1, 3: 1}), expandir({10: 3, 9: 8, 8: 26, 7: 25, 6: 15, 5: 3, 4: 1}))],
    42: [clave(expandir({8: 3, 6: 1, 5: 1, 4: 1, 3: 2, 2: 1}), expandir({9: 2, 8: 2, 7: 13, 6: 23, 5: 18, 4: 5, 3: 1}))],
    43: [clave(expandir({9: 3, 7: 1, 6: 1, 5: 1, 4: 3, 3: 1}), expandir({10: 2, 9: 2, 8: 18, 7: 22, 6: 21, 5: 14, 4: 2})),
         clave(expandir({9: 4, 6: 2, 5: 2, 3: 2}), expandir({10: 2, 9: 7, 8: 22, 7: 22, 6: 24, 5: 3, 4: 1}))],
}


def regenerar(iteraciones):
    hallados = []
    for semilla, claves in BUSCADOS.items():
        faltan = set(claves)
        rng = Random(semilla)
        for it in range(iteraciones):
            if not faltan:
                break
            m, rectas, p = U.generar(rng, "plano2")
            rayos = [len(L) - 1 for L in rectas if p in L]
            exts = [len(L) for L in rectas if p not in L]
            c = clave(rayos, exts)
            if c in faltan:
                faltan.discard(c)
                hallados.append({"m": m, "R": [list(L) for L in rectas], "p": p, "q": max(rayos)})
                print("semilla %d | iteracion %d | %d puntos | regenerado" % (semilla, it, m), flush=True)
        for c in faltan:
            print("semilla %d | perfil de %d puntos no regenerado" % (semilla, sum(c[0]) + 1), flush=True)
    return hallados


if __name__ == "__main__":
    iteraciones = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    pares = regenerar(iteraciones)
    nombre = os.path.join(AQUI, "registros", "sin_union_plano2_formato_pared.json")
    json.dump(pares, open(nombre, "w"))
    try:
        r = subprocess.run([sys.executable, "-B", "union_m_completo.py", str(tope), nombre], cwd=PARED,
                           capture_output=True, text=True, timeout=tope * len(pares) + 120)
        for linea in r.stdout.splitlines():
            print("M completo de `pared` | " + linea, flush=True)
        if r.returncode != 0:
            ultima = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "sin mensaje"
            print("el programa de `pared` fallo: %s" % ultima.split(":")[0])
    except subprocess.TimeoutExpired:
        print("el programa de `pared` no termino a tiempo")
