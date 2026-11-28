# Pila gruesa con cadenas de haz.
# Caso: todas las unidades están en la recta terminal L0, de masa máxima.
# Cada unidad u recibe una cadena de haz: etiquetas R^u_c = suma de (m_L - c)^+ sobre las rectas por u.
# Las demás rectas se pagan con D' sobre las filas que quedan.
# La pila fina de S se dilata por dos. Cada pista de unidad resta uno.
import sys
from bisect import bisect_left
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_h


def dprima_filas(k, ms, free):
    """D' sobre una lista de filas libres dada. ms: valores m_L = |L|-1 de las rectas a pagar.
    Devuelve (cadenas, motivo). Modifica free."""
    ms = [m for m in ms if m >= 2]
    if not ms:
        return [], "ok"
    J = max(ms) - 1
    nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    chains = []
    p = J
    while p >= 1:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            break
        if len(free) < p + 1:
            return None, "falta f_p"
        fp = free[-1 - p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        chain = []
        if q > 0:
            for i in range(1, q + 1):
                if u[i] > free[-1 - i]:
                    return None, "oferta mayor que fila"
                chain.append(u[i]); nu[i] -= u[i]
            del free[len(free) - (q + 1):]
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0):
                return None, "restos no decrecen"
            last = rho
            if rho == 0:
                continue
            if chain and not chain[-1] > rho:
                return None, "salida no baja"
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, rho)
                if pos == len(free):
                    return None, "sin reserva"
                del free[pos]
            chain.append(rho); nu[i] = 0
        if chain:
            chains.append(chain)
        p = q
    if any(nu[1:]):
        return None, "demanda sin pagar"
    return chains, "ok"


def etiquetas_haz(ms):
    """Cadena de haz de una unidad: R_c = suma de (m - c)^+, c >= 1, sólo valores positivos."""
    out = []; c = 1
    while True:
        r = sum(max(0, m - c) for m in ms)
        if r == 0: break
        out.append(r); c += 1
    return out


def pisos_finos(nS, k, normales, especiales):
    """Arma los k pisos finos. Cada piso es una lista de [tamaño, tipo, id].
    tipo: 'n' ladrillo normal, 'e' pista especial, 'u' unidad suelta."""
    def tam(ch, s): return 1 + sum(1 for l in ch if l >= s)
    piso = []
    for i, ch in enumerate(normales):
        if ch and ch[0] >= 1: piso.append([tam(ch, 1), 'n', i])
    usado = sum(p[0] for p in piso) + sum(tam(ch, 1) for ch in especiales)
    if usado > nS - 1: return None, "capacidad piso 1"
    piso += [[1, 'u', -1] for _ in range(nS - 1 - usado)]
    for i, ch in enumerate(especiales): piso.append([tam(ch, 1), 'e', i])
    pisos = [piso]
    for s in range(1, k):
        nuevo = []; afect = []
        for j, (w, t, i) in enumerate(piso):
            if t == 'n' and tam(normales[i], s + 1) < w: afect.append(j)
            if t == 'e' and tam(especiales[i], s + 1) < w: afect.append(j)
        ult = afect[-1] if afect else None
        quitada = False
        for j, (w, t, i) in enumerate(piso):
            if j in afect:
                if t == 'n' and w - 1 == 1: nuevo.append([1, 'u', -1])
                else: nuevo.append([w - 1, t, i])
                if j != ult: nuevo.append([1, 'u', -1])
            elif t == 'u' and not afect and not quitada:
                quitada = True
            else:
                nuevo.append([w, t, i])
        if not afect and not quitada: return None, "sin unidad suelta en piso %d" % (s + 1)
        piso = nuevo; pisos.append(piso)
    return pisos, "ok"


def anidan(low, up, a):
    cl = set(); t = 0
    for w in low[:-1]: t += w; cl.add(t)
    t = 0
    for w in up[:-1]:
        t += w
        if not any(t + d in cl for d in range(a + 1)): return False
    return True


def pila_haz(G, L0=None, verbose=False):
    """Devuelve (pisos gruesos, motivo). Exige todas las unidades en L0."""
    if L0 is None:
        L0 = max(G.lines, key=lambda L: (G.wl(L), len(L)))
    U = [p for p in G.pts if G.w[p] == 1]
    if not set(U) <= L0: return None, "unidades fuera de L0"
    X = [p for p in G.pts if p not in L0]
    k = len(X); KS = len(L0); nS = len(G.pts)
    esp = []; pares = []
    for u in U:
        ms = [len(L) - 1 for L in G.lines if u in L and L != L0]
        esp.append(etiquetas_haz(ms))
    free = list(range(1, k)) + [k] * KS
    # cada pista especial ocupa una fila completa y una fila por etiqueta
    for ch in esp:
        free.pop()
    for l in sorted((l for ch in esp for l in ch), reverse=True):
        pos = bisect_left(free, l)
        if pos == len(free): return None, "sin fila para haz"
        del free[pos]
    ms = [len(L) - 1 for L in G.lines if L != L0 and not any(G.w[p] == 1 for p in L)]
    normales, why = dprima_filas(k, ms, free)
    if normales is None: return None, "D' resto: " + why
    pf, why = pisos_finos(nS, k, normales, esp)
    if pf is None: return None, why
    pisos = [(2, [2*w - (1 if t == 'e' else 0) for w, t, i in piso]) for piso in pf]
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    if any(len(c) < 2 for _, c in pisos): return None, "piso de una parte"
    return pisos, "ok"


def verificar(G, pisos):
    return check_ideal(stack_ideal(pisos), target_h(G))
