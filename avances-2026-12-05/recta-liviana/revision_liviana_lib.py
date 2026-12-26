# Biblioteca propia de la revision (no usa codigo del autor ni certificados).
# Geometria: espacio lineal de rango 3 con puntos de R (0..k-1) y puntos de L (k..). Lema 4 directo. Escaleras. Entrada del buscador en C++.
import itertools, subprocess, os
AQUI = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(AQUI, "revision_liviana_buscar.bin")

# tipos de R: (k, rectas largas de R). Las demas parejas de R son rectas de 2 puntos.
TIPOS = {"r1": (1, []), "gp2": (2, []), "gp3": (3, []), "c3": (3, [(0, 1, 2)]), "gp4": (4, []), "k1": (4, [(0, 1, 2)]),
         "c4r4": (4, [(0, 1, 2, 3)]), "gp5": (5, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]),
         "c4": (5, [(0, 1, 2, 3)]), "c5": (5, [(0, 1, 2, 3, 4)])}

def rectas_R(tipo):
    k, largas = TIPOS[tipo]; cub = set()
    for l in largas:
        for p in itertools.combinations(l, 2): cub.add(p)
    return [tuple(l) for l in largas] + [p for p in itertools.combinations(range(k), 2) if p not in cub]

class Geo:
    """tipo; grupos: lista de grupos, cada grupo es una lista de 1 o 2 rectas de R (tuplas) con el mismo anfitrion; nfree puntos libres."""
    def __init__(self, tipo, grupos, nfree):
        self.k = TIPOS[tipo][0]; k = self.k; self.rR = rectas_R(tipo)
        self.nh = len(grupos); self.nL = self.nh + nfree; assert self.nL >= 2
        self.np = k + self.nL; self.L = list(range(k, self.np)); self.hosts = list(range(k, k + self.nh))
        host_de = {}
        for j, g in enumerate(grupos):
            assert 1 <= len(g) <= 2
            if len(g) == 2: assert not set(g[0]) & set(g[1])
            for l in g: assert l in self.rR and l not in host_de; host_de[l] = k + j
        lineas = [frozenset(self.L)]; self.virtual = {}
        for l in self.rR:
            s = set(l)
            if l in host_de: s.add(host_de[l])
            else: self.virtual[l] = len(self.virtual)
            lineas.append(frozenset(s))
        cub = set()
        for b in lineas:
            for p in itertools.combinations(sorted(b), 2): cub.add(p)
        for p in itertools.combinations(range(self.np), 2):
            if p not in cub: lineas.append(frozenset(p))
        for l1, l2 in itertools.combinations(lineas, 2): assert len(l1 & l2) <= 1
        self.lineas = lineas; self.host_de = host_de; self.nplaces = self.nL + len(self.virtual)
        # lugar de cada recta: punto de L si lo tiene; si no, lugar virtual de la recta de R
        self.lugar_de_linea = {}
        for l in lineas:
            ls = l & set(self.L)
            if ls: self.lugar_de_linea[l] = next(iter(ls)) - k
            else:
                rs = tuple(sorted(l)); self.lugar_de_linea[l] = self.nL + self.virtual[rs]
        self.linea_de = {}
        for l in lineas:
            for p, q in itertools.permutations(sorted(l), 2): self.linea_de[(p, q)] = l
    def placeOf(self):
        if getattr(self, '_po', None) is None: self._po = self._placeOf()
        return self._po
    def _placeOf(self):
        return [[(-1 if q == i else self.lugar_de_linea[self.linea_de[(i, q)]]) for q in range(self.np)] for i in range(self.k)]
    def etapas(self, sigma, a):
        """Lista por etapa de {lugar: peso de la clase}, desde las definiciones: clases = rectas por r_s sin r_s ni borrados."""
        Q = set(range(self.np)); out = []
        for c in sigma:
            d = {}
            for l in self.lineas:
                if c in l:
                    cl = (l & Q) - {c}
                    if cl: d[self.lugar_de_linea[l]] = sum(a[q] for q in cl)
            out.append(d); Q.discard(c)
        return out

def cortes(pesos_en_orden):
    acc = 0; out = []
    for w in pesos_en_orden[:-1]:
        acc += w; out.append(acc)
    return out

def lema4(cortes_s, cortes_t, delta):
    """Lema 4: todo corte l' de la etapa s+1 tiene un corte l de la etapa s con l' <= l <= l' + delta."""
    return all(any(lp <= l <= lp + delta for l in cortes_s) for lp in cortes_t)

def pila_anidada(geo, sigma, omega, a):
    et = geo.etapas(sigma, a); rango = {p: i for i, p in enumerate(omega)}
    cs = [cortes([d[p] for p in sorted(d, key=lambda x: rango[x])]) for d in et]
    return all(lema4(cs[s], cs[s + 1], a[sigma[s + 1]]) for s in range(len(sigma) - 1)), et

def escalera(pesos):
    W = sum(pesos); pts = set(); l = 0
    for w in pesos[:-1]:
        l += w
        for u in range(W - l):
            for v in range(l): pts.add((u, v))
    return pts

def pila_anidada_por_escaleras(geo, sigma, omega, a):
    """Definicion: E_{s+1} contenido en E_s (puntos de N^2). Solo para pesos chicos."""
    et = geo.etapas(sigma, a); rango = {p: i for i, p in enumerate(omega)}
    E = [escalera([d[p] for p in sorted(d, key=lambda x: rango[x])]) for d in et]
    return all(E[s + 1] <= E[s] for s in range(len(sigma) - 1))

def texto_caso(i, geo, a):
    if getattr(geo, '_txt', None) is None: geo._txt = "\n".join(" ".join(map(str, f)) for f in geo.placeOf()) + "\n"
    return "%d %d %d %d\n" % (i, geo.k, geo.np, geo.nplaces) + " ".join(map(str, a)) + "\n" + geo._txt

def correr(casos, maxnodes=4000000000):
    """casos: lista de (geo, a). Devuelve lista de (estado, nodos, sigma, omega)."""
    entrada = "".join(texto_caso(i, g, a) for i, (g, a) in enumerate(casos))
    r = subprocess.run([BIN, str(maxnodes)], input=entrada, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    res = [None] * len(casos)
    for l in r.stdout.strip().split("\n"):
        t = l.split(); i = int(t[0])
        if t[1] == "FOUND":
            j = t.index("|"); res[i] = ("FOUND", int(t[2]), [int(x) for x in t[3:j]], [int(x) for x in t[j + 1:]])
        else: res[i] = (t[1], int(t[2]), None, None)
    return res

def fuerza_bruta(geo, a):
    """Busqueda completa lenta con el Lema 4 directo (para controlar el programa en C++ en casos chicos)."""
    n = geo.nplaces
    for sigma in itertools.permutations(range(geo.k)):
        for omega in itertools.permutations(range(n)):
            ok, _ = pila_anidada(geo, sigma, omega, a)
            if ok: return sigma, omega
    return None
