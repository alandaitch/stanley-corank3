# Teorema 10.7 (criterio G0-C): unidades en L0, rectas de unidad de masa <= 5.
# Emparejamos las unidades: t = floor(u0/2) puntos virtuales en L0', eps = u0 - 2t.
# S° = S' + virtuales, con rectas {v, y} de dos puntos. D' de S° con recta principal L0°.
# Piso grueso j: dilatación del piso j; sus c_j últimas unidades (cola) y eps unos se rearman en
# s_j treses y o_j unos. Pide L0° máxima en S° y colas suficientes.
import sys
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, check_ideal, stack_ideal, target_h
from dprima import dprime_chains
from g0b import pisos_con_cola

def hipotesis_c(G):
    U = [p for p in G.pts if G.w[p] == 1]
    if not U: return None
    for L0 in G.lines:
        if not set(U) <= L0: continue
        if any(G.wl(L) > 5 for L in G.lines if L != L0 and L & set(U)): continue
        a0 = len(L0) - len(U); t = len(U) // 2
        if a0 + t < 2: continue
        Lp = [L - set(U) for L in G.lines if L != L0 and len(L - set(U)) >= 2]
        if Lp and max(len(L) for L in Lp) > a0 + t: continue
        X = [p for p in G.pts if p not in L0]
        if len(X) < 2: continue
        return L0
    return None

def pila_c(G, L0):
    U = [p for p in L0 if G.w[p] == 1]; u0 = len(U); t = u0 // 2; eps = u0 - 2*t
    X = [p for p in G.pts if p not in L0]; x = len(X); a0 = len(L0) - u0
    Lp = [L - set(U) for L in G.lines if L != L0 and len(L - set(U)) >= 2]
    # perfil de S°: L0° de tamaño a0 + t; rectas de S' y t*x rectas de dos puntos virtuales
    n1 = x + a0 + t; K1 = a0 + t
    sec = [len(L) for L in Lp if len(L) >= 3]
    ch, why = dprime_chains(n1, K1, sec)
    if ch is None: return None, "D' " + why
    fl = pisos_con_cola(n1, K1, ch, orden=True)
    if fl is None: return None, "cola"
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    Z = E + t*x
    rs = [r for c, r in fl]; v = [min(r, rp) for r, rp in zip(rs, [10**9] + rs[:-1])]
    # reparto de conversiones: programa dinámico que maximiza la capacidad de treses
    NEG = -10**9
    best = [0] + [NEG]*Z; elec = []
    for vj in v:
        nb = [NEG]*(Z + 1); ch_ = [0]*(Z + 1)
        for z in range(Z + 1):
            if best[z] == NEG: continue
            for cj in range(0, min(vj, Z - z) + 1):
                val = best[z] + (2*cj + eps)//3
                if val > nb[z + cj]: nb[z + cj] = val; ch_[z + cj] = cj
        best = nb; elec.append(ch_)
    if best[Z] == NEG: return None, "faltan colas"
    c = []; z = Z
    for ch_ in reversed(elec):
        cj = ch_[z]; c.append(cj); z -= cj
    c.reverse()
    s, restoE = [], E
    for cj in c:
        sj = min((2*cj + eps)//3, restoE); s.append(sj); restoE -= sj
    if restoE: return None, "faltan treses"
    pisos = []
    for (comp, r), cj, sj in zip(fl, c, s):
        base = [2*y for y in comp]
        base = base[:len(base) - cj] if cj else base
        oj = 2*cj + eps - 3*sj
        pisos.append((2, base + [3]*sj + [1]*oj))
    return pisos, "ok"
