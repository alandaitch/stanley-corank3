"""Revisión propia de local/recta_nueve.cert.gz (nueve clases, recta A de cuatro).

A. Completitud: compara los representantes con mi enumeración desde geometrias_9.txt.
B. Estructura y conos: reconstruye grupos, ventanas y cobertura de todos los órdenes.
C. Muestras: elige la pila que el certificado promete, construye el ideal y lo verifica.
Uso: python3 rev_recta_nueve.py [muestras]
"""
import random
import sys
import time
from itertools import permutations
from pathlib import Path

import numpy as np

from certificados import leer, rectas_de, validar_estructura, Conos, generadores_parcial, le_parcial
from nucleo import completar, h_por_definicion, construir_pila, verificar_ideal

AQUI = Path(__file__).parent
BASE = AQUI.parents[2] / "continuacion-ponderada" / "local"
A = 480


def leer_geometrias(n):
    out = []
    for s in open(AQUI / f"geometrias_{n}.txt"):
        out.append([tuple(int(c) for c in t) for t in s.split()])
    return out


def mascaras(largas, etiqueta):
    return sorted(sum(1 << etiqueta[p] for p in l) for l in largas)


def canon_A(lineas):
    """Mínimo sobre las 24 permutaciones de las clases de A."""
    mejor = None
    for pi in permutations(range(4)):
        t = []
        for l in lineas:
            m = l & 31
            for j in range(4):
                if (l >> (5 + j)) & 1:
                    m |= 1 << (5 + pi[j])
            t.append(m)
        t = tuple(sorted(t))
        if mejor is None or t < mejor:
            mejor = t
    return mejor


def main():
    muestras = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    t0 = time.time()
    geos = leer(BASE / "recta_nueve.cert.gz")
    print("representantes en el certificado:", len(geos))
    # ---- A. completitud
    suyo = {}
    for g in geos:
        k = canon_A(g["largas"])
        assert k not in suyo, "representante repetido"
        suyo[k] = g
    mio = set()
    instancias = []  # (geometria, A) para las muestras
    for largas in leer_geometrias(9):
        if max((len(l) for l in largas), default=2) > 9:
            continue
        for Al in [l for l in largas if len(l) == 4]:
            ext = [p for p in range(9) if p not in Al]
            instancias.append((largas, Al))
            for perm in permutations(ext):
                et = {p: i for i, p in enumerate(perm)}
                for j, p in enumerate(Al):
                    et[p] = 5 + j
                mio.add(canon_A(mascaras(largas, et)))
    print("mis representantes:", len(mio), "coinciden:", mio == set(suyo))
    if mio != set(suyo):
        print("  faltan en el certificado:", len(mio - set(suyo)), "sobran:", len(set(suyo) - mio))
    # ---- B. estructura y conos
    gens = generadores_parcial(9, 5)
    conos = Conos(9, 5)
    print("órdenes totales por representante:", len(conos.ords))
    nS = nT = 0
    sin_S = 0
    conos_ok = 0
    for g in geos:
        rs = rectas_de(g["largas"], 9)
        g["rs"] = rs
        algun_S = False
        cubre = np.zeros(len(conos.ords), dtype=bool)
        for p in g["pilas"]:
            datos, usados, vent = validar_estructura(p, rs, 9)
            assert usados == 511
            p["datos"] = datos
            p["vent"] = vent
            if p["tipo"] == "S":
                nS += 1
                ok = all(any(le_parcial(lo, c, gens) and le_parcial(c, hi, gens) for c in cand) for lo, hi, cand in vent)
                assert ok, "pila S falla en el cono parcial"
                algun_S = True
            else:
                nT += 1
                cubre |= conos.ventanas_ok(vent)
        if not algun_S:
            sin_S += 1
            if not cubre.all():
                print("CONO SIN CUBRIR", g["cat"], g["idx"], int((~cubre).sum()))
            conos_ok += int(cubre.sum())
    print(f"pilas S {nS}, T {nT}; representantes sin S {sin_S}; conos cubiertos {conos_ok}")
    print("tiempo", round(time.time() - t0, 1))
    # ---- C. muestras
    rng = random.Random(20261128)
    indice = {frozenset(g["largas"]): g for g in geos}
    fallas = 0
    hechos = 0
    for it in range(muestras):
        largas, Al = rng.choice(instancias)
        modo = it % 3
        if modo == 0:
            w = [rng.randint(1, 12) for _ in range(9)]
        elif modo == 1:
            w = [rng.choice([1, 1, 2, 40, 3, 25]) for _ in range(9)]
        else:
            w = [rng.randint(1, 3) for _ in range(9)]
        ext = [p for p in range(9) if p not in Al]
        rng.shuffle(ext)
        ext.sort(key=lambda p: -w[p])  # desempate al azar
        g = None
        for pi in permutations(range(4)):
            et = {p: i for i, p in enumerate(ext)}
            for j, p in enumerate(Al):
                et[p] = 5 + pi[j]
            key = frozenset(mascaras(largas, et))
            if key in indice:
                g = indice[key]
                break
        assert g is not None, "sin representante"
        wr = [0] * 9
        for p, e in et.items():
            wr[e] = w[p]
        # pila prometida: S si existe; si no, la T que cubre el orden total
        elegida = next((p for p in g["pilas"] if p["tipo"] == "S"), None)
        if elegida is None:
            resto = list(range(5, 9))
            rng.shuffle(resto)
            orden = sorted(range(9), key=lambda e: (-wr[e], e if e < 5 else 5))
            # orden compatible con exteriores 0>1>..>4; los empates del resto quedan al azar
            orden = sorted(range(9), key=lambda e: (-wr[e], e if e < 5 else 5 + resto.index(e)))
            k = conos.ords.index(tuple(orden))
            for p in g["pilas"]:
                if p["tipo"] == "T" and conos.ventanas_ok(p["vent"])[k]:
                    elegida = p
                    break
        assert elegida is not None
        semilla = [e for e in range(9) if (elegida["semilla"] >> e) & 1]
        filas = []
        for q, cortes, usados in elegida["datos"]:
            gr = []
            acc = 0
            for c in cortes + [usados]:
                gr.append(frozenset(e for e in range(9) if ((c ^ acc) >> e) & 1))
                acc = c
            filas.append((q, gr))
        a = construir_pila(wr, semilla, filas)
        rs = completar(9, [[e for e in range(9) if (l >> e) & 1] for l in g["largas"]])
        h = h_por_definicion(9, rs, wr)
        ok, mot = verificar_ideal(a, h)
        hechos += 1
        if not ok:
            fallas += 1
            print("IDEAL INCORRECTO", g["cat"], g["idx"], wr, mot)
    print(f"muestras {hechos}, ideales incorrectos {fallas}; tiempo {round(time.time() - t0, 1)}")


if __name__ == "__main__":
    main()
