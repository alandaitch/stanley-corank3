# Criterio G0-B (RESULTADO.md, sección 9): unidades en L0, rectas por unidades de masa <= 5.
# S' = S - U (los dobles como puntos simples). D' de S' con unidades al final.
# Piso grueso j = dilatación del piso j de D'(S'), con s_j dos finales cambiados por tres,
# y u0 - s_j unos al final. Pide L0 - U recta máxima de S' y suma_j min(r_j, r_{j-1}, u0) >= E.
import sys
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, check_ideal, stack_ideal, target_h
from dprima import dprime_chains

def pisos_con_cola(n, K, chains, orden=False):
    """Sección 4 del informe. Quita primero unidades que no están en la cola final.
    Devuelve, por piso, la composición y la cantidad r de unidades de cola."""
    k = n - K
    bsize = lambda ch, s: 1 + sum(1 for l in ch if l >= s)
    idx = [i for i, ch in enumerate(chains) if ch and ch[0] >= 1]
    if orden:   # regla de orden: primera etiqueta decreciente (estable)
        idx.sort(key=lambda i: -chains[i][0])
    comp = [['b', i, bsize(chains[i], 1)] for i in idx]
    resto = (n - 1) - sum(c[2] for c in comp)
    if resto < 0: return None
    comp += [['u', None, 1] for _ in range(resto)]
    out = []
    def cola(c):
        r = 0
        for x in reversed(c):
            if x[0] == 'u': r += 1
            else: break
        return r
    out.append(([x[2] for x in comp], cola(comp)))
    for s in range(1, k):
        perd = [i for i, c in enumerate(comp) if c[0] == 'b' and s in chains[c[1]]]
        nuevo = []
        if perd:
            ult = perd[-1]
            for i, c in enumerate(comp):
                if i in perd:
                    t = c[2] - 1
                    nuevo.append(['u', None, 1] if t == 1 else ['b', c[1], t])
                    if i != ult: nuevo.append(['u', None, 1])
                else:
                    nuevo.append(c)
        else:
            r = cola(comp)
            medio = [i for i, c in enumerate(comp[:len(comp) - r]) if c[0] == 'u']
            j = medio[0] if medio else len(comp) - 1
            if comp[j][0] != 'u': return None
            nuevo = comp[:j] + comp[j+1:]
        comp = nuevo
        if sum(x[2] for x in comp) != n - 1 - s or len(comp) < 2: return None
        out.append(([x[2] for x in comp], cola(comp)))
    return out

def hipotesis(G):
    U = [p for p in G.pts if G.w[p] == 1]
    if not U: return None
    for L0 in G.lines:
        if not set(U) <= L0: continue
        if any(G.wl(L) > 5 for L in G.lines if L != L0 and L & set(U)): continue
        D0 = L0 - set(U)
        if len(D0) < 2: continue
        Sp = [p for p in G.pts if p not in U]
        Lp = [L - set(U) for L in G.lines if len(L - set(U)) >= 2]
        if max(len(L) for L in Lp) > len(D0): continue
        if any(set(Sp) <= L for L in Lp): continue
        return L0
    return None

def pila_G0B(G, L0):
    U = [p for p in L0 if G.w[p] == 1]; u0 = len(U)
    Lp = [L - set(U) for L in G.lines if len(L - set(U)) >= 2 and L != L0]
    Sp = [p for p in G.pts if p not in U]
    n1 = len(Sp); K1 = len(L0) - u0
    sec = [len(L) for L in Lp if len(L) >= 3]
    ch, why = dprime_chains(n1, K1, sec)
    if ch is None: return None, "D' " + why
    fl = pisos_con_cola(n1, K1, ch)
    if fl is None: return None, "cola"
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    pisos, resto, rprev = [], E, 10**9
    for comp, r in fl:
        sj = min(r, rprev, u0, resto); resto -= sj; rprev = r
        c = [2*x for x in comp]
        for i in range(sj): c[len(c) - 1 - i] = 3
        pisos.append((2, c + [1]*(u0 - sj)))
    if resto: return None, "faltan colas"
    return pisos, "ok"
