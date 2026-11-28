"""Descarta perfiles secundarios insuficientes mediante aritmética entera de Z3."""
from math import comb
from pathlib import Path
import sys
import z3

SEMILLAS = (
    "012010123", "012301201", "010123012", "012301012", "01230123", "0120123012",
    "0123012301", "0120123", "0123010123", "01230120123", "0123012010123",
    "01230120101230101201230101201", "0123012010123012",
)
ARCHIVO = Path(__file__).with_name("palabras_prefijo_cinco.cert")


def palabras(k):
    adicionales = [w for fila in ARCHIVO.read_text().splitlines()
                   for n, w in [fila.split()] if int(n) == k]
    assert all(len(w) == k for w in adicionales)
    for base in (*SEMILLAS, *adicionales):
        w = (base * (k // len(base) + 1))[:k]
        assert w[0] == "0" and all(b == "0" or int(b) == int(a) + 1
                                  for a, b in zip(w, w[1:]))
        yield w


def verificar(k):
    grupos = list(range(1, k + 2))
    cuentas = z3.IntVector("grupos", k + 1)
    K, e, t, f, p = z3.Ints("K ordinarias triples cuadruples quintuples")
    s = sum(cuentas)
    area = comb(k, 2) + k*K - sum(comb(g, 2)*z for g, z in zip(grupos, cuentas))
    restricciones = z3.Solver()
    restricciones.add(*(z >= 0 for z in [*cuentas, e, t, f, p]), p >= 1,
        K >= 5, K <= k+5, s >= K, sum(g*z for g,z in zip(grupos, cuentas)) == k+K,
        e+3*t+6*f+10*p == area, e+t+f+p+1 >= s,
        t+3*f+6*p+sum(comb(g-1, 2)*z for g,z in zip(grupos, cuentas)) <= comb(k, 2))
    for g, z in zip(grupos, cuentas):
        restricciones.add(z3.Implies(z > 0, g*(k+K-g) <= K-1+e+2*t+3*f+4*p))
        restricciones.add(z3.Implies(z > 0, f+3*p <= comb(k-g+1, 2)))
    demandas = (t+2*f+3*p, f+2*p, p)
    for w in palabras(k):
        faltas = []
        for j, demanda in enumerate(demandas, 1):
            indices = [i for i, c in enumerate(w) if c == str(j)]
            T = [0, 0]
            for c in w:
                T.append(2*T[-1]-T[-2]+(c == str(j)))
            capacidad = len(indices)*(k+K)-sum(i+1 for i in indices)
            capacidad -= sum(T[g]*z for g,z in zip(grupos, cuentas) if T[g])
            faltas.append(capacidad < demanda)
        restricciones.add(z3.Or(*faltas))
    resultado = restricciones.check()
    if resultado != z3.unsat:
        raise ValueError((k, resultado, restricciones.model() if resultado == z3.sat else None))


if __name__ == "__main__":
    casos = list(map(int, sys.argv[1:])) if sys.argv[1:] else list(range(4, 210))
    for k in casos:
        verificar(k)
        print(k, "imposibilidad verificada", flush=True)
