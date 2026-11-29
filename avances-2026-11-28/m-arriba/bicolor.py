# D' bicolor sobre filas unitarias (exploración).
# Tablero: K filas unitarias de longitud x y dos de cada longitud 1..x-1.
# Una etiqueta ocupa dos filas unitarias. La base de una cadena par ocupa dos. La base de una cadena impar ocupa una.
# Dos procesos D': uno paga las rectas impares y otro las pares. La estrategia decide el orden de las rondas.
import sys
from bisect import bisect_left
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_h
from haz import anidan
from arena import pila_arena


class Proceso:
    def __init__(self, ms, impar, x):
        ms = [m for m in ms if m >= 2]
        self.impar = impar; self.x = x
        self.J = (max(ms) - 1) if ms else 0
        self.nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, self.J + 1)]
        self.p = self.J; self.cadenas = []

    def activo(self):
        return self.p >= 1 and any(self.nu[1:self.p + 1])

    def ronda(self, free):
        """Una ronda de D'. Devuelve None si sale bien, o un motivo de falla."""
        p, nu, x = self.p, self.nu, self.x
        b = 1 if self.impar else 2                    # filas unitarias de la base
        if len(free) < 2 * p + b: return "falta f_p"
        f = lambda i: free[-(2 * i + b)]              # fila fina del nivel i (i >= 1); f(0) es la base
        fp = f(p)
        o = [min(x, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= o[q + 1]: q += 1
        chain = []
        if q > 0:
            for i in range(1, q + 1):
                if o[i] > f(i): return "oferta mayor que fila"
                chain.append(o[i]); nu[i] -= o[i]
            del free[len(free) - (2 * q + b):]
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0): return "restos no decrecen"
            last = rho
            if rho == 0: continue
            if chain and not chain[-1] > rho: return "salida no baja"
            for _ in range(2 + (b if i == 1 else 0)):
                pos = bisect_left(free, rho)
                if pos == len(free): return "sin reserva"
                del free[pos]
            chain.append(rho); nu[i] = 0
        if chain: self.cadenas.append(chain)
        self.p = q
        return None


def sistema_bicolor(x, K, ms_imp, ms_par, estrategia, menos_imp1=0):
    """menos_imp1: cantidad de rectas impares que dan un paso fino en el nivel cinco.
    Cada una quita una aparición impar de tamaño tres: baja en uno la necesidad impar del nivel uno."""
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    PO = Proceso(ms_imp, True, x); PE = Proceso(ms_par, False, x)
    if menos_imp1:
        if PO.J < 1 or PO.nu[1] < menos_imp1: return None, "ajuste imposible"
        PO.nu[1] -= menos_imp1
        if PO.J >= 2 and PO.nu[1] < PO.nu[2]: return None, "ajuste rompe el descenso"
    turno = 0
    while PO.activo() or PE.activo():
        if estrategia == "OE": P = PO if PO.activo() else PE
        elif estrategia == "EO": P = PE if PE.activo() else PO
        elif estrategia == "alt":
            P = (PO if turno % 2 == 0 else PE)
            if not P.activo(): P = PE if P is PO else PO
        elif estrategia == "mayor":      # el proceso con mayor necesidad en el nivel uno
            a = PO.nu[1] if PO.activo() else -1; b = PE.nu[1] if PE.activo() else -1
            P = PO if a >= b else PE
        elif estrategia == "niveles":    # el proceso con más niveles activos
            a = PO.p if PO.activo() else -1; b = PE.p if PE.activo() else -1
            P = PO if a >= b else PE
        turno += 1
        r = P.ronda(free)
        if r is not None: return None, ("impar: " if P is PO else "par: ") + r
    if any(PO.nu[1:]) or any(PE.nu[1:]): return None, "demanda sin pagar"
    return (PO.cadenas, PE.cadenas), "ok"


def pila_bicolor(G, L0, estrategia):
    X = [p for p in G.pts if p not in L0]; x = len(X)
    sec = [L for L in G.lines if L != L0]
    imp = [L for L in sec if any(G.w[p] == 1 for p in L)]
    par = [L for L in sec if not any(G.w[p] == 1 for p in L)]
    sis, why = sistema_bicolor(x, G.wl(L0), [len(L) - 1 for L in imp], [len(L) - 1 for L in par], estrategia)
    if sis is None: return None, why
    co, ce = sis; cadenas = co + ce
    marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    pisos, why = pila_arena(G.n, G.wl(L0), x, cadenas, marca, len(imp), len(par))
    if pisos is None: return None, why
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    return pisos, "ok"


ESTRATEGIAS = ["OE", "EO", "alt", "mayor", "niveles"]

def mejor_bicolor(G, L0, estrategias=ESTRATEGIAS):
    motivos = []
    for e in estrategias:
        pisos, why = pila_bicolor(G, L0, e)
        if pisos is not None:
            if check_ideal(stack_ideal(pisos), target_h(G))[0]: return pisos, e
            why = "verificador"
        motivos.append(e + ":" + why)
    return None, " ".join(motivos)
