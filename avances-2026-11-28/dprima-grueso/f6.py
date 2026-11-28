# Teorema F6: unidades sobre una recta L0 (al menos una), toda otra recta de masa <= 6,
# y (C): no hay rectas de masa 6, o lambda_4 + lambda_6 >= x (vale si L0 tiene dos dobles).
# Construcción explícita de la pila toda gruesa. Orden de cada piso: cuatros, doses, impares.
import sys
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_h

def hipotesis_F6(G, cota=6):
    U = [p for p in G.pts if G.w[p] == 1]
    if not U: return None
    for L0 in G.lines:
        if set(U) <= L0 and all(G.wl(L) <= cota for L in G.lines if L != L0):
            X = [p for p in G.pts if p not in L0]
            lam = lambda m: sum(1 for L in G.lines if L != L0 and G.wl(L) == m)
            if lam(6) == 0 or lam(4) + lam(6) >= len(X):
                return L0
    return None

def pila_F6(G, L0):
    U = [p for p in L0 if G.w[p] == 1]
    X = [p for p in G.pts if p not in L0]
    u0, a0, x = len(U), len(L0) - len(U), len(X)
    lam = lambda m: sum(1 for L in G.lines if L != L0 and G.wl(L) == m)
    E, F = lam(5), lam(6)
    R = {j: x - j + a0 for j in range(1, x + 1)}
    s, f, restE, restF = {}, {}, E, F
    for j in range(1, x + 1):
        b = min(u0, R[j], u0 + R[j] - 2)
        s[j] = min(b, restE); restE -= s[j]
    for j in range(1, x + 1):
        f[j] = min((R[j] - s[j]) // 2, restF); restF -= f[j]
    assert restE == 0 and restF == 0, "capacidad"
    pisos = []
    for j in range(1, x + 1):
        t = R[j] - s[j] - 2*f[j]
        comp = [4]*f[j] + [2]*t + [3]*s[j] + [1]*(u0 - s[j])
        assert sum(comp) == G.n - 2*j and len(comp) >= 2
        if j < x: assert s.get(j+1, 0) <= s[j] + t
        pisos.append((2, comp))
    return pisos

def sin_insercion(G):
    """Obstrucción para el Teorema I: toda clase tiene dos grupos de peso mayor que 3
    (una unidad: mayor que 2 si se compara con una unidad previa; usamos la cota 3, la más débil)."""
    for p in G.pts:
        grupos = sorted((G.wl(L) - G.w[p] for L in G.lines if p in L), reverse=True)
        if len(grupos) < 2 or grupos[1] <= 3:
            return False
    return True
