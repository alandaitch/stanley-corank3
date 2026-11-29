# Cadenas con arena: pila toda gruesa sin anclas.
# Entrada: cadenas finas (listas de etiquetas) y una marca de paridad por (cadena, piso).
# Un ladrillo con j etiquetas vivas mide 2j+2 (par) o 2j+1 (impar).
# El resto de cada piso es arena: partes de tamaño 1 y 2, en bolsillos detrás de cada ladrillo.
# Sólo se exige: capacidad en cada piso, caídas de ladrillo en {0,1,2} y conteo de unos y doses.
import sys
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_h


def vivos(ch, s):
    return sum(1 for l in ch if l >= s)


def marcar(cadenas, gamma, x):
    """Elige las apariciones impares. gamma[j] = cantidad pedida con j etiquetas vivas (j >= 1).
    Regla: cadena por cadena; en cada tramo de j constante, un sufijo impar.
    Si el tramo anterior termina par, el primer piso del tramo queda par.
    Devuelve marca[t][s] en {0,1} para s = 1..x, o None si no alcanza."""
    resto = dict(gamma)
    marca = [[0] * (x + 2) for _ in cadenas]
    for t, ch in enumerate(cadenas):
        q = len(ch); previo_par = False; hay_previo = False
        for j in range(q, 0, -1):
            ini = (ch[j] if j < q else 0) + 1; fin = ch[j - 1]      # tramo de pisos con j etiquetas vivas
            largo = fin - ini + 1
            if largo <= 0: continue
            tope = largo - 1 if (hay_previo and previo_par) else largo
            lam = min(tope, resto.get(j, 0))
            for s in range(fin - lam + 1, fin + 1): marca[t][s] = 1
            resto[j] = resto.get(j, 0) - lam
            hay_previo = True; previo_par = (lam == 0)
    if any(v != 0 for v in resto.values()): return None
    return marca


def pila_arena(n, K, x, cadenas, marca, bO, bE, bols0=None, regla="busqueda"):
    """Arma los x pisos gruesos. Devuelve (pisos, motivo)."""
    # tamaño del ladrillo t en el piso s; None si ya es arena
    def tam(t, s):
        ch = cadenas[t]; j = vivos(ch, s)
        if j >= 1: return 2 * j + 2 - marca[t][s]
        # Un ladrillo par muere con tamaño 4. Deja un dos en su lugar durante un piso.
        # Un ladrillo impar muere con tamaño 3. No prohíbe cortes: pasa entero a la arena.
        if s >= 1 and vivos(ch, s - 1) >= 1 and marca[t][s - 1] == 0: return 2   # una etiqueta 0 da un dos en el piso 1
        return None
    pisos_items = []
    items = [t for t in range(len(cadenas)) if tam(t, 1) is not None]
    W = n - 2
    usado = sum(tam(t, 1) for t in items)
    if usado > W: return None, "capacidad piso 1"
    if bols0 is not None and isinstance(bols0, tuple):            # orden y bolsillos dados por quien llama
        items, bols = list(bols0[0]), list(bols0[1])
        if sum(bols) + usado != W or min(bols) < 0: return None, "capacidad piso 1 (inicio dado)"
    else:
        bols = [0] * (len(items) + 1)                             # bolsillo 0 antes del primer ladrillo
        if bols0 is not None:                                     # bolsillos pedidos tras los primeros ítems
            for i, m in enumerate(bols0): bols[i + 1] = m
            if sum(bols) > W - usado: return None, "capacidad piso 1 (bolsillos)"
        bols[-1] += W - usado - sum(bols)
    registro = [(list(items), list(bols))]
    for s in range(1, x):
        W2 = n - 2 * (s + 1)
        nuevos = []; q = [bols[0]]; deltas = []
        for i, t in enumerate(items):
            a = tam(t, s); b = tam(t, s + 1)
            if b is None:                       # se disuelve en el bolsillo que sigue
                q[-1] += a + bols[i + 1]
            else:
                d = a - b
                if d < 0 or d > 2: return None, "caida %d" % d
                nuevos.append(t); q.append(bols[i + 1] + d); deltas.append(d)
        # q[i] = bolsillo i con los depósitos (antes de quitar). deltas[i] = caída del ladrillo i (1..r).
        # Elegimos corrimientos D_i en [0, 2 - delta_i], con D_0 = 0 y D_final = 2.
        # Bolsillo nuevo i = q[i] + D_i - D_{i+1} >= 0. Minimizamos la cantidad de bolsillos impares.
        if sum(q) < 2: return None, "capacidad piso %d" % (s + 1)
        r = len(nuevos); INF = 10 ** 9
        if regla == "derecha":                     # la regla de la prueba del Teorema P'': quitar 2 desde la derecha
            quitar = 2; i = len(q) - 1
            while quitar > 0:
                c = min(q[i], quitar); q[i] -= c; quitar -= c; i -= 1
            # control de los corrimientos: D_t + caída <= 2
            D = 0; antes = [bols[0]] if False else None
            items, bols = nuevos, q
            registro.append((list(items), list(bols)))
            continue
        mejor = {0: (0, [])}                      # estado: D antes del bolsillo actual
        for i in range(r + 1):
            sig = {}
            if i < r:
                opciones = range(0, 3 - deltas[i])   # D del ladrillo que sigue al bolsillo i
            else:
                opciones = [2]
            for D, (costo, tray) in mejor.items():
                for D2 in opciones:
                    m = q[i] + D - D2
                    if m < 0: continue
                    c = costo + (m % 2)
                    if D2 not in sig or c < sig[D2][0]: sig[D2] = (c, tray + [m])
            mejor = sig
            if not mejor: return None, "sin corrimientos en piso %d" % (s + 1)
        q = mejor[2][1]
        items, bols = nuevos, q
        assert sum(tam(t, s + 1) for t in items) + sum(bols) == W2
        registro.append((list(items), list(bols)))
    # conteo de unos y doses
    lo = []; hi = []
    for s, (its, bs) in enumerate(registro, start=1):
        f1 = sum(1 for t in its if tam(t, s) == 1)
        lo.append(f1 + sum(b % 2 for b in bs)); hi.append(f1 + sum(bs))
    if sum(lo) > bO: return None, "sobran unos forzados: %d > %d" % (sum(lo), bO)
    if sum(hi) < bO or (bO - sum(lo)) % 2: return None, "conteo de unos"
    unos = list(lo); falta = bO - sum(lo)
    for s in range(len(unos)):
        c = min(falta, hi[s] - lo[s]); c -= c % 2; unos[s] += c; falta -= c
    if falta: return None, "conteo de unos (reparto)"
    pisos = []
    for s, (its, bs) in enumerate(registro, start=1):
        f1 = sum(1 for t in its if tam(t, s) == 1)
        libres = unos[s - 1] - f1 - sum(b % 2 for b in bs)     # unos por encima de los forzados, en pares
        assert libres >= 0 and libres % 2 == 0
        comp = []
        def arena(m):
            nonlocal libres
            k1 = m % 2
            add = min(libres, m - k1); add -= add % 2
            k1 += add; libres -= add
            return [1] * k1 + [2] * ((m - k1) // 2)
        comp += arena(bs[0])
        for i, t in enumerate(its):
            comp.append(tam(t, s)); comp += arena(bs[i + 1])
        assert libres == 0 and sum(comp) == n - 2 * s
        if len(comp) < 2: return None, "piso de una parte"
        pisos.append((2, comp))
    if sum(c.count(2) for _, c in pisos) != bE: return None, "conteo de doses"
    return pisos, "ok"


def datos_arena(G, L0):
    """Datos del perfil para una recta terminal L0 que contiene a todas las unidades."""
    X = [p for p in G.pts if p not in L0]
    sec = [L for L in G.lines if L != L0]
    imp = [L for L in sec if any(G.w[p] == 1 for p in L)]
    par = [L for L in sec if not any(G.w[p] == 1 for p in L)]
    Jmax = max(len(L) for L in sec) - 2
    gamma = {j: sum(1 for L in imp if len(L) - 1 >= j + 1) for j in range(1, Jmax + 2)}
    return dict(n=G.n, K=G.wl(L0), x=len(X), ms=[len(L) - 1 for L in sec], gamma=gamma, bO=len(imp), bE=len(par))
