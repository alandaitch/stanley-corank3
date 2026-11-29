# M↑ con H impar: un piso fino real abajo (contracción por una unidad exterior z, con doses partidos)
# y pisos gruesos arriba. Las rectas por z reciben cadenas propias en escalera. El resto lo paga el D' bicolor.
import sys
from bisect import bisect_left
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, check_ideal, stack_ideal, target_h
from haz import anidan
from arena import pila_arena
from bicolor import Proceso


def borrar(G, z):
    pts = [p for p in G.pts if p != z]
    return Geo(pts, [L - {z} for L in G.lines if len(L - {z}) >= 2], {p: G.w[p] for p in pts})


def sigma_geo(G, L0):
    U = [p for p in G.pts if G.w[p] == 1]
    Ue = sum(1 for u in U if u not in L0)
    return sum(sum(1 for p in L if G.w[p] == 1) // 2 for L in G.lines if L != L0) - Ue // 2


def tomar(free, v, cuantas):
    for _ in range(cuantas):
        pos = bisect_left(free, v)
        if pos == len(free): return False
        del free[pos]
    return True


def pila_impar(G, L0, z, estrategia="OE"):
    n, K = G.n, G.wl(L0); H = n - K
    if H % 2 == 0 or G.w[z] != 1 or z in L0: return None, "no aplica"
    x = (H - 1) // 2
    G1 = borrar(G, z); L01 = [L for L in G1.lines if L == L0][0]
    s1 = sigma_geo(G1, L01)
    if s1 < 0 or s1 % 2: return None, "sigma'"
    haz = sorted(((G.wl(L) - 1, L) for L in G.lines if z in L), key=lambda t: -t[0])
    doses = sum(1 for c, L in haz if c == 2)
    if doses < s1 // 2: return None, "faltan doses para partir"
    grandes = [(c, L) for c, L in haz if c >= 4]
    chicos = [c for c, L in haz if c < 4]
    fino = [c for c, L in grandes]; partir = s1 // 2
    for c in chicos:
        if c == 2 and partir > 0: fino += [1, 1]; partir -= 1
        else: fino.append(c)
    # tablero grueso
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    cadenas = []; marca = []
    for c, L in grandes:                      # cadena propia en escalera
        impar = c % 2 == 1; m = (c - 1) // 2 if impar else c // 2 - 1
        labs = list(range(m - 1, 0, -1))
        if labs:
            if not tomar(free, labs[0], 1 if impar else 2): return None, "sin fila para base de z"
            for v in labs:
                if not tomar(free, v, 2): return None, "sin fila para etiqueta de z"
        else:
            labs = [0]                         # sólo un dos en el piso 1 (masa 4 en G-z)
            if impar: return None, "caso imposible"
        cadenas.append(labs); marca.append([1 if impar else 0] * (x + 2))
    usadas = set(L - {z} for c, L in grandes)
    sec = [L for L in G1.lines if L != L01]
    resto = [L for L in sec if L not in usadas]
    imp = [(G1.wl(L) - 1) // 2 for L in resto if G1.wl(L) % 2 == 1]
    par = [G1.wl(L) // 2 - 1 for L in resto if G1.wl(L) % 2 == 0]
    PO = Proceso(imp, True, x); PE = Proceso(par, False, x)
    orden = [PO, PE] if estrategia == "OE" else [PE, PO]
    for P in orden:
        while P.activo():
            r = P.ronda(free)
            if r is not None: return None, ("impar: " if P is PO else "par: ") + r
    cadenas += PO.cadenas + PE.cadenas
    marca += [[1] * (x + 2) for _ in PO.cadenas] + [[0] * (x + 2) for _ in PE.cadenas]
    bO = sum(1 for L in sec if G1.wl(L) % 2 == 1 and G1.wl(L) >= 3) + s1 // 2
    bE = sum(1 for L in sec if G1.wl(L) % 2 == 0 and G1.wl(L) >= 4)
    # Piso grueso 1: ladrillo propio i, después un hueco. Los huecos intermedios llevan dos de arena u otro ladrillo.
    def tam1(t):
        j = sum(1 for l in cadenas[t] if l >= 1)
        return (2 * j + 2 - marca[t][1]) if j >= 1 else 2
    r = len(grandes); propios = list(range(r)); otros = sorted(range(r, len(cadenas)), key=lambda t: -tam1(t))
    otros = [t for t in otros if sum(1 for l in cadenas[t] if l >= 1) >= 1]
    arena1 = (n - 3) - sum(tam1(t) for t in propios) - sum(tam1(t) for t in otros)
    if arena1 < 0: return None, "capacidad piso 1"
    orden = []; bols = [0]; relleno = []            # relleno[i] = masa fina chica bajo el hueco i
    chicos_f = [c for c in fino[r:]]
    def sacar(suma):                                 # partes finas chicas con esa suma, de mayor a menor
        tomadas = []
        for c in sorted(chicos_f, reverse=True):
            if c <= suma: tomadas.append(c); suma -= c
        if suma: return None
        for c in tomadas: chicos_f.remove(c)
        return tomadas
    fino_ord = []
    for i in range(r):
        orden.append(propios[i]); fino_ord.append(fino[i])
        if i == r - 1: bols.append(0); break
        if arena1 >= 2:
            bols.append(2); arena1 -= 2
        elif otros:
            t = otros.pop(0); abajo = sacar(tam1(t) - 2)
            if abajo is None: return None, "sin partes chicas para alinear"
            bols.append(0); orden.append(t); bols.append(0); fino_ord += abajo
        else:
            return None, "sin relleno entre ladrillos propios"
    if r == 0: bols = [0]
    for t in otros: orden.append(t); bols.append(0)
    bols[-1] += arena1
    fino = fino_ord + chicos_f
    gruesos, why = pila_arena(n - 1, K, x, cadenas, marca, bO, bE, (orden, bols))
    if gruesos is None: return None, why
    pisos = [(1, fino)] + gruesos
    if not anidan(fino, gruesos[0][1], 2): return None, "no anida fino-grueso"
    for a, b in zip(gruesos, gruesos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    return pisos, "ok"


def mejor_impar(G):
    K = max(G.wl(L) for L in G.lines); motivos = []
    for L0 in [L for L in G.lines if G.wl(L) == K]:
        for z in [p for p in G.pts if G.w[p] == 1 and p not in L0]:
            for e in ("OE", "EO"):
                pisos, why = pila_impar(G, L0, z, e)
                if pisos is not None:
                    if check_ideal(stack_ideal(pisos), target_h(G))[0]: return pisos, (z, e)
                    why = "verificador"
                motivos.append(why)
    return None, motivos
