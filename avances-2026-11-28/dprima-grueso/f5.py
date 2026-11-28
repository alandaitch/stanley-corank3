# Teorema F5: unidades sobre una recta L0 y toda otra recta de masa <= 5.
# Construcción explícita de la pila toda gruesa (RESULTADO.md, sección 4).
import sys, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, check_ideal, stack_ideal, target_h

def hipotesis_F5(G):
    """Devuelve L0 si todas las unidades están en L0 y las demás rectas pesan <= 5."""
    U = [p for p in G.pts if G.w[p] == 1]
    for L0 in G.lines:
        if set(U) <= L0 and all(G.wl(L) <= 5 for L in G.lines if L != L0):
            return L0
    return None

def pila_F5(G, L0):
    U = [p for p in L0 if G.w[p] == 1]
    X = [p for p in G.pts if p not in L0]
    u0, a0, x = len(U), len(L0) - len(U), len(X)
    n = G.n
    assert n == 2*x + 2*a0 + u0
    # E: secantes por unidades (rectas {x, x', u}).
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    # t_j: treses del piso j. Cota b_j = min(u0, a0+i, u0+a0+i-2), i = x - j.
    t, rest = [], E
    for j in range(1, x + 1):
        i = x - j
        b = min(u0, a0 + i, u0 + a0 + i - 2)
        tj = min(b, rest); t.append(tj); rest -= tj
    assert rest == 0, "capacidad insuficiente"
    pisos = []
    for j in range(1, x + 1):
        tj = t[j-1]
        comp = [3]*tj + [1]*(u0 - tj) + [2]*(x - j + a0 - tj)
        assert sum(comp) == n - 2*j and len(comp) >= 2
        pisos.append((2, comp))
    return pisos

def verificar(G):
    L0 = hipotesis_F5(G)
    if L0 is None: return None
    fl = pila_F5(G, L0)
    return check_ideal(stack_ideal(fl), target_h(G))
