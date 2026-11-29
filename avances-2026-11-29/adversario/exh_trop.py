"""Exhaustivo de la Conjetura T fuerte: todas las palabras de (N, pesos).

Recorre el árbol de prefijos. El estado es (cuentas, conjunto R de certificados alcanzables).
Dos prefijos con el mismo estado tienen el mismo futuro: se memoriza.
Una palabra tiene pila tropical si y solo si su conjunto final R no es vacío.
Uso: python3 exh_trop.py <m> <pesomax> [hora fin HH:MM]
Cuenta palabras con pila y sin pila. Registra cada prefijo muerto (R vacío).
"""
import itertools
import json
import os
import sys
import time
from math import factorial

from trop import Buscador, Geometria

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia"))
from geom import catalogo  # noqa: E402


def palabras_restantes(rest):
    n = sum(rest)
    r = factorial(n)
    for x in rest:
        r //= factorial(x)
    return r


_CACHE = {}


class Exh:
    def __init__(self, m, R, a):
        clave = (m, tuple(map(tuple, R)))
        if clave not in _CACHE:  # memoria compartida entre vectores de pesos de una geometría
            g = Geometria(m, R)
            _CACHE.clear()
            _CACHE[clave] = (g, Buscador(g), {}, {})
        self.g, self.B, self.suc, self.memo = _CACHE[clave]
        self.a = a
        self.m = m
        self.muertos = []
        self.nuevos = 0

    def sucesores(self, T, cuenta, p):
        k = (T, tuple(cuenta), p)
        if k not in self.suc:
            self.suc[k] = frozenset(self.B.pasos(T, cuenta, p))
        return self.suc[k]

    def explorar(self, cuenta, Rs, prefijo):
        """Devuelve (palabras con pila, palabras sin pila) desde este estado."""
        rest = [self.a[p] - cuenta[p] for p in range(self.m)]
        if sum(rest) == 0:
            return (1, 0) if Rs else (0, 1)
        if not Rs:
            n = palabras_restantes(rest)
            self.muertos.append((list(prefijo), n))
            return 0, n
        clave = (tuple(cuenta), tuple(rest), Rs)
        if clave in self.memo:
            return self.memo[clave]
        si = no = 0
        for p in range(self.m):
            if rest[p] == 0:
                continue
            R2 = set()
            for T in Rs:
                R2 |= self.sucesores(T, cuenta, p)
            c2 = list(cuenta)
            c2[p] += 1
            prefijo.append(p)
            s, n = self.explorar(c2, frozenset(R2), prefijo)
            prefijo.pop()
            si += s
            no += n
        self.memo[clave] = (si, no)
        self.nuevos += 1
        return si, no

    def todo(self):
        si = no = 0
        inicio = frozenset([frozenset([(0, 0, 0)])])
        for base in itertools.permutations(range(self.m), 3):
            if self.g.colineal(base):
                continue
            if any(self.a[p] < 1 for p in base):
                continue
            cuenta = [0] * self.m
            for p in base:
                cuenta[p] += 1
            s, n = self.explorar(cuenta, inicio, list(base))
            si += s
            no += n
        return si, no


def main():
    m, pmax = int(sys.argv[1]), int(sys.argv[2])
    fin = None
    if len(sys.argv) > 3:
        from adv import hora_fin
        fin = hora_fin(sys.argv[3])
    fo = open(os.path.join(AQUI, "registros", "trop_exh_%d_%d.jsonl" % (m, pmax)), "w")
    tot_si = tot_no = 0
    for R in catalogo(m):
        for a in itertools.product(range(1, pmax + 1), repeat=m):
            if fin and time.time() > fin:
                print("CORTADO por hora", flush=True)
                fo.write(json.dumps({"cortado": True}) + "\n")
                return
            t = time.time()
            E = Exh(m, R, list(a))
            si, no = E.todo()
            tot_si += si
            tot_no += no
            reg = {"R": R, "a": a, "palabras_con_pila": si, "palabras_sin_pila": no,
                   "estados_nuevos": E.nuevos, "segundos": round(time.time() - t, 2),
                   "muertos": E.muertos[:20]}
            fo.write(json.dumps(reg) + "\n")
            fo.flush()
            if no:
                print("SIN PILA", json.dumps(reg), flush=True)
    res = {"m": m, "pesomax": pmax, "palabras_con_pila": tot_si, "palabras_sin_pila": tot_no}
    fo.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
