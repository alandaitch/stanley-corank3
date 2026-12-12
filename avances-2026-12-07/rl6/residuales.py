"""Cubre cámaras residuales de RL6 mediante núcleos, con reanudación.
Codex, 7 de diciembre de 2026. Ningún humano revisó este texto.
"""
import ctypes as ct
from functools import cache
from itertools import accumulate, combinations, permutations
import json
from math import lcm
from pathlib import Path
import signal
import sys
import time
import z3


def pila_variable(n, anfitrion, pesos):
    """Propaga los cortes alcanzables y guarda la primera pila que los da."""
    ordenes = list(permutations(range(n)))
    for sigma in permutations(range(6)):
        alcanzadas = {}
        for s, pivote in enumerate(sigma):
            fila = pesos[6:].copy()
            for t in sigma[s+1:]:
                fila[anfitrion[pivote, t]] += pesos[t]
            actuales = {}
            ventana = pesos[pivote]
            for orden in ordenes:
                cortes = tuple(accumulate(fila[i] for i in orden))[:-1]
                if cortes in actuales:
                    continue
                if s == 0:
                    actuales[cortes] = [orden]
                    continue
                for anteriores, camino in alcanzadas.items():
                    if all(any(b <= a <= b+ventana for a in anteriores) for b in cortes):
                        actuales[cortes] = camino + [orden]
                        break
            if not actuales:
                break
            alcanzadas = actuales
        else:
            return sigma, next(iter(alcanzadas.values()))
    raise RuntimeError("Sin pila variable para el punto")


def resolver(patron, proponer, tope):
    n = len(set(patron))
    assert len(patron) == 15 and set(patron) == set("abcdefghijklmno"[:n])
    anfitrion = {}
    for (i, j), letra in zip(combinations(range(6), 2), patron, strict=True):
        anfitrion[i, j] = anfitrion[j, i] = ord(letra) - ord("a")
    x = z3.Reals("x0 x1 x2 x3 x4 x5")
    h = [z3.Real(f"h{i}") for i in range(n)]
    variables = x + h
    solver = z3.SolverFor("QF_LRA")
    solver.add(x[5] == 1)
    for i in range(5):
        solver.add(x[i] >= x[i+1])
    for y in h:
        solver.add(y >= 0, y <= 1)

    @cache
    def suma(mask):
        return z3.Sum([w for i, w in enumerate(variables) if mask & (1 << i)])

    @cache
    def menor(a, b):
        p, q = a & ~b, b & ~a
        if not p:
            return z3.BoolVal(True)
        if not q and p & 63:
            return z3.BoolVal(False)
        return suma(p) <= suma(q)

    def bordes(sigma, omega, s):
        clases = [1 << (6+i) for i in range(n)]
        for t in sigma[s+1:]:
            clases[anfitrion[sigma[s], t]] |= 1 << t
        limites = [0]
        for u in omega:
            limites.append(limites[-1] | clases[u])
        return limites

    construcciones = []
    while time.monotonic() < tope:
        solver.set(timeout=max(1, int(1000*(tope-time.monotonic()))))
        res = solver.check()
        if res == z3.unsat:
            return "unsat", construcciones
        if res != z3.sat:
            break
        modelo = solver.model()
        pesos = [modelo.eval(v, model_completion=True).as_fraction() for v in variables]
        escala = lcm(*(v.denominator for v in pesos))
        valores = [int(v * escala) for v in pesos]
        assert 0 < sum(valores) < 2**62
        entrada = (ct.c_int64 * len(valores))(*valores)
        salida = (ct.c_int * (6 + 2*n))()
        if proponer(patron.encode("ascii"), entrada, salida):
            sigma = salida[:6]
            omega = salida[6:6+n]
            faltas = salida[6+n:]
            ordenes = [omega] * 6
            opcion = {"omega": [f"u{i}" for i in omega]}
        else:
            sigma, ordenes = pila_variable(n, anfitrion, valores)
            faltas = [31] * n
            opcion = {"filas": [[f"u{i}" for i in fila] for fila in ordenes]}
        opcion["sigma"] = [f"r{i}" for i in sigma]
        filas = [bordes(sigma, ordenes[s], s) for s in range(6)]
        condiciones = []
        for j, mascara in enumerate(faltas):
            for s in range(5):
                if not mascara & (1 << s):
                    continue
                izq, der = filas[s][j:j+2]
                delta = 1 << sigma[s+1]
                # Ningún corte interior de la fila nueva entra en el núcleo.
                for corte in filas[s+1][1:-1]:
                    condiciones.append(z3.Or(menor(corte, izq), menor(der, corte | delta)))
        region = z3.And(*condiciones)
        assert z3.is_true(modelo.eval(region, model_completion=True))
        solver.add(z3.Not(region))
        construcciones.append(opcion)
    return "tope", construcciones


def barrer(biblioteca, entrada, destino, segundos, cantidad):
    inicio = time.monotonic()
    proponer = ct.CDLL(str(biblioteca.resolve())).proponer
    proponer.argtypes = [ct.c_char_p, ct.POINTER(ct.c_int64), ct.POINTER(ct.c_int)]
    proponer.restype = ct.c_int
    destino.mkdir(parents=True, exist_ok=True)
    cerrados = total = 0
    signal.alarm(segundos + 50)
    for patron in entrada.read_text().splitlines():
        archivo = destino / (patron + ".json")
        if archivo.exists():
            continue
        if time.monotonic()-inicio > segundos or total >= cantidad:
            break
        t0 = time.monotonic()
        estado, cons = resolver(patron, proponer, t0 + 40)
        total += 1
        if estado == "unsat":
            temporal = archivo.with_suffix(".tmp")
            temporal.write_text(json.dumps(cons, separators=(",", ":")) + "\n")
            temporal.replace(archivo)
            cerrados += 1
        if estado != "unsat" or total % 50 == 0:
            print(total, patron, estado, len(cons), round(time.monotonic()-t0, 3), flush=True)
    print("cerrados", cerrados, "de", total, "segundos", round(time.monotonic()-inicio, 2))


if __name__ == "__main__":
    barrer(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
