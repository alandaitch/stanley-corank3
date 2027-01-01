# Biblioteca para buscar una regla explicita de pilas de recta fija con anfitriones livianos.
# Instancia: k puntos de R (0..k-1) en posicion general; lugares = anfitriones (con sus pares), virtuales (un par, peso 0)
# y puntos libres (sin pares). Pesos: wR[i] para R, wL[nombre] para los puntos de L.
# Pila de recta fija (sigma, omega): en la etapa s se borra sigma[s]; la ficha x (posterior en sigma) va en el lugar del
# par (sigma[s], x). Las clases de la etapa se ordenan por omega. Control: Lema 4 exacto entre etapas seguidas.
import itertools, random
from fractions import Fraction

class Inst:
    def __init__(self, k, anfitriones, libres=0):
        """anfitriones: lista de listas de pares (i, j). Los pares sin anfitrion llevan un lugar virtual."""
        self.k = k; self.lug = []      # (nombre, tipo, pares)
        cub = set()
        for n, pares in enumerate(anfitriones):
            ps = [tuple(sorted(p)) for p in pares]; self.lug.append(("u%d" % n, "u", ps)); cub |= set(ps)
        for p in itertools.combinations(range(k), 2):
            if p not in cub: self.lug.append(("v%d%d" % p, "v", [p]))
        for n in range(libres): self.lug.append(("f%d" % n, "f", []))
        self.nombres = [x[0] for x in self.lug]
        self.socio = {}                # (lugar, i) -> j
        for nom, _, ps in self.lug:
            for i, j in ps: self.socio[(nom, i)] = j; self.socio[(nom, j)] = i
        self.tipo = {x[0]: x[1] for x in self.lug}
        self.pares = {x[0]: x[2] for x in self.lug}
        self.lugar_de = {}
        for nom, _, ps in self.lug:
            for p in ps: self.lugar_de[p] = nom

def filas(I, sigma, omega, wR, wL):
    """Pesos de las clases de cada etapa, en el orden omega."""
    posicion = {x: n for n, x in enumerate(sigma)}; out = []
    for s, c in enumerate(sigma):
        fila = []
        for u in omega:
            t = I.tipo[u]; x = I.socio.get((u, c))
            fic = wR[x] if (x is not None and posicion[x] > s) else None
            if t == "v":
                if fic is not None: fila.append(fic)
            else:
                fila.append(wL[u] + (fic or 0))
        out.append(fila)
    return out

def cortes(fila):
    acc = list(itertools.accumulate(fila)); return acc[:-1]

def fallas(I, sigma, omega, wR, wL, primera=False):
    """Cantidad de cortes de la etapa s+1 sin pareja en la etapa s (Lema 4). 0 = pila anidada."""
    F = filas(I, sigma, omega, wR, wL); f = 0
    for s in range(len(sigma) - 1):
        d = wR[sigma[s + 1]]; C = cortes(F[s]); i = 0
        for lp in cortes(F[s + 1]):
            while i < len(C) and C[i] < lp: i += 1
            if i >= len(C) or C[i] > lp + d:
                f += 1
                if primera: return f
    return f

def sigmas_libre_dec(I, wR):
    """sigma = (r_1 libre; resto en peso decreciente). Empates por indice."""
    dec = sorted(range(I.k), key=lambda r: (-wR[r], r))
    return [[r1] + [r for r in dec if r != r1] for r1 in dec]

def etapas(I, sigma):
    """Para cada lugar: lista de (s, t) = (etapa, posicion de la ficha) de sus pares, en posiciones de sigma."""
    pos = {x: n for n, x in enumerate(sigma)}; out = {}
    for u in I.nombres:
        out[u] = sorted((min(pos[i], pos[j]), max(pos[i], pos[j])) for i, j in I.pares[u])
    return out

# ---------- instancias al azar ----------
def patron_al_azar(k, rng, pfus=0.8, maxbloque=3, pvirt=0.0):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bloques = []
    for e in pares:
        c = [b for b in bloques if len(b) < maxbloque and all(not (set(e) & set(f)) for f in b)]
        if c and rng.random() < pfus: rng.choice(c).append(e)
        else: bloques.append([e])
    # algunos bloques de un par pasan a virtuales
    return [b for b in bloques if not (len(b) == 1 and rng.random() < pvirt)]

def pesos_al_azar(I, rng, reg=None, cota="ultimo"):
    k = I.k; reg = rng.randrange(6) if reg is None else reg
    if reg == 0: wR = [rng.randint(1, 9) for _ in range(k)]
    elif reg == 1: wR = [rng.randint(1, 40) for _ in range(k)]
    elif reg == 2: wR = [20 + rng.randint(0, 3) for _ in range(k)]
    elif reg == 3: wR = [rng.choice([3, 7, 30]) for _ in range(k)]
    elif reg == 4: b = rng.randint(4, 12); wR = [b + rng.choice([0, 0, 1]) for _ in range(k)]
    else: wR = [rng.choice([6, 10, 11, 12, 20]) for _ in range(k)]
    o = sorted(wR, reverse=True); b = o[-1] if cota == "ultimo" else o[min(k - 1, {"segundo": 1, "tercero": 2}[cota])]
    modo = rng.choice(["azar", "tope", "mixto"]); wL = {}
    for nom, t, _ in I.lug:
        if t == "u": wL[nom] = b if modo == "tope" else rng.randint(1, b) if modo == "azar" else rng.choice([1, b, max(1, b - 1), rng.randint(1, b)])
        elif t == "f": wL[nom] = rng.randint(1, 3 * b)
        else: wL[nom] = 0
    return wR, wL
