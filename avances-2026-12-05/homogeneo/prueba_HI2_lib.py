# Biblioteca de prueba_HI2. Notacion de RESULTADO.md.
# Etapas 1..k. Una "escalera" es h[1..k] con h[k] = 0 y h[s] - h[s+1] en {0, 1}.
# Lema R (prueba_HI2_INFORME.md): sigma sirve si y solo si los lugares fusionados se pueden disparar en algun
# orden en el proceso libre (alturas que solo suben, siempre escalera).
import itertools, random
from particulas import saltos, secuenciable, tipos, control_F, etapas_de

def etapas(k, bloques, sigma):
    return etapas_de(k, bloques, sigma)

def es_escalera(h, k):
    if h[k] != 0: return False
    return all(h[s] - h[s + 1] in (0, 1) for s in range(1, k))

def minima(g, S, k):
    """Menor escalera h >= g tal que h + 1_S es escalera. None si no existe. g, h: listas de largo k+2 (indices 1..k)."""
    Sset = set(S); h = list(g)
    reglas = []  # (x, y, c): h[x] >= h[y] + c
    for s in range(1, k):
        reglas.append((s, s + 1, 0)); reglas.append((s + 1, s, -1))
    for s in Sset:
        if s - 1 >= 1 and (s - 1) not in Sset: reglas.append((s - 1, s, 1))   # sitio s-1 ocupado
        if (s + 1) not in Sset: reglas.append((s + 1, s, 0))                  # sitio s vacio
    cambio = True
    while cambio:
        cambio = False
        for x, y, c in reglas:
            if h[x] < h[y] + c:
                h[x] = h[y] + c; cambio = True
                if x == k and h[k] > 0: return None
                if h[x] > k - x: return None
    return h

def fusionados(k, bloques, sigma):
    """Conjuntos de etapas de los lugares con 2 pares o mas."""
    return [S for S, b in zip(etapas(k, bloques, sigma), bloques) if len(b) >= 2]

def reducido(k, Ss):
    """Decide la forma reducida: hay orden de los conjuntos Ss y escaleras h^j con la cadena del Lema R.
    Busqueda completa con memoria sobre (conjunto disparado, altura minima). Devuelve el orden o None."""
    m = len(Ss); vistos = set()
    def rec(hecho, h):
        if hecho == (1 << m) - 1: return []
        key = (hecho, tuple(h))
        if key in vistos: return None
        vistos.add(key)
        for i in range(m):
            if hecho >> i & 1: continue
            hh = minima(h, Ss[i], k)
            if hh is None: continue
            for s in Ss[i]: hh[s] += 1
            r = rec(hecho | 1 << i, hh)
            if r is not None: return [i] + r
        return None
    return rec(0, [0] * (k + 2))

def completo(k, bloques, sigma):
    return secuenciable(tipos(k, bloques, sigma)) is not None

def grado_fusionado(k, bloques):
    fd = [0] * k
    for b in bloques:
        if len(b) >= 2:
            for x, y in b: fd[x] += 1; fd[y] += 1
    return fd

def patron_grado(k, G, rng, pf=0.95):
    """Patron al azar con grado fusionado <= G (misma idea que prueba_HI_grado2.py, codigo propio)."""
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bl = []; fd = [0] * k
    for e in pares:
        cand = []
        for b in bl:
            if any(set(e) & set(f) for f in b): continue
            nuevos = list(e) + (list(b[0]) if len(b) == 1 else [])
            if all(fd[x] + nuevos.count(x) <= G for x in set(nuevos)): cand.append(b)
        if cand and rng.random() < pf:
            b = rng.choice(cand)
            if len(b) == 1:
                for x in b[0]: fd[x] += 1
            b.append(e)
            for x in e: fd[x] += 1
        else: bl.append([e])
    return bl

def patron_libre(k, rng, pf=0.8, maxb=4):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bl = []
    for e in pares:
        c = [b for b in bl if len(b) < maxb and all(not (set(e) & set(f)) for f in b)]
        if c and rng.random() < pf: rng.choice(c).append(e)
        else: bl.append([e])
    return bl
