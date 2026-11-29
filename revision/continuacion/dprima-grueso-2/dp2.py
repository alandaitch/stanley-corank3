# D' propio de la revisión, escrito desde el informe del 27-11, secciones 2 y 4.
# No importa código del autor.
# Dos variantes de D':
#   "literal": p pasa a q y la ronda siguiente usa f_p aunque el nivel p tenga necesidad cero.
#   "recorte": antes de cada ronda se quitan los niveles de arriba con necesidad cero.
# Pisos finos (sección 4) con las reglas de orden del Teorema 9.1 y, opcional, la de la sección 10.3.
import bisect

def dprima(n, K, tam, variante="recorte"):
    """tam: tamaños de las rectas secundarias (todas, también las de dos puntos).
    Devuelve la lista de cadenas (etiquetas por nivel 1, 2, ...) o None."""
    k = n - K
    m = [t - 1 for t in tam]
    J = max(m, default=1) - 1
    if J <= 0:
        return []
    if J >= k or K < J + 2:
        return None
    R = [0] * (J + 1)
    for i in range(1, J + 1):
        R[i] = sum(max(x - i, 0) for x in m)
    nu = R[:]
    libres = sorted([k] * K + list(range(1, k)))  # ascendente
    p = J
    cadenas = []
    for _ in range(10 ** 6):
        if variante == "recorte":
            while p > 0 and nu[p] == 0:
                p -= 1
        if all(v == 0 for v in nu[1:]):
            return cadenas
        if p == 0:
            return None
        f = libres[::-1]
        if len(f) <= p:
            return None
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad.append(u[i])
            for r in f[:q + 1]:
                libres.remove(r)
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                lab = nu[i]; nu[i] = 0
                cad.append(lab)
                for _ in range(2 if i == 1 else 1):
                    j = bisect.bisect_left(libres, lab)
                    if j == len(libres):
                        return None
                    libres.pop(j)
        # los pagos del prefijo vienen primero y las salidas después: la cadena queda por nivel
        if cad:
            cadenas.append(cad)
        p = q
    return None

def pisos_finos(n, K, cadenas, orden10=False, quitar="primera"):
    """Sección 4. Ladrillos primero, unidades después. Si no hay perdedores, se quita una unidad
    del medio (la primera o la última del medio); si no hay, la última.
    orden10: ladrillos por primera etiqueta decreciente, estable.
    Devuelve lista de pisos: (composición, r = unidades de cola, U = unidades, perdedores)."""
    k = n - K
    tam = lambda c, s: 1 + sum(1 for l in c if l >= s)
    ids = list(range(len(cadenas)))
    if orden10:
        ids.sort(key=lambda i: -cadenas[i][0])
    comp = [("b", i, tam(cadenas[i], 1)) for i in ids if tam(cadenas[i], 1) >= 2]
    resto = n - 1 - sum(c[2] for c in comp)
    if resto < 0:
        return None
    comp += [("u", None, 1)] * resto
    def cola(c):
        r = 0
        for e in reversed(c):
            if e[0] == "u": r += 1
            else: break
        return r
    out = [([e[2] for e in comp], cola(comp), sum(1 for e in comp if e[0] == "u"), 0)]
    for s in range(1, k):
        perd = [i for i, e in enumerate(comp) if e[0] == "b" and s in cadenas[e[1]]]
        if perd:
            nuevo = []
            for i, e in enumerate(comp):
                if i in perd:
                    t = e[2] - 1
                    nuevo.append(("u", None, 1) if t == 1 else ("b", e[1], t))
                    if i != perd[-1]:
                        nuevo.append(("u", None, 1))
                else:
                    nuevo.append(e)
        else:
            r = cola(comp)
            medio = [i for i, e in enumerate(comp[:len(comp) - r]) if e[0] == "u"]
            if medio:
                j = medio[0] if quitar == "primera" else medio[-1]
            else:
                j = len(comp) - 1
                if comp[j][0] != "u":
                    return None
            nuevo = comp[:j] + comp[j + 1:]
        comp = nuevo
        if sum(e[2] for e in comp) != n - 1 - s or len(comp) < 2:
            return None
        out.append(([e[2] for e in comp], cola(comp), sum(1 for e in comp if e[0] == "u"), len(perd)))
    return out

def ventanas(pisos, tau=1):
    """Regla de ventanas entre pisos consecutivos de igual espesor tau."""
    prev = None
    for comp in pisos:
        cs = set(); a = 0
        for x in comp[:-1]:
            a += x; cs.add(a)
        if len(comp) < 2:
            return False
        if prev is not None and not all(any(c in prev for c in range(l, l + tau + 1)) for l in cs):
            return False
        prev = cs
    return True

def finos(n, K, tam, variante="recorte", orden10=False, quitar="primera"):
    ch = dprima(n, K, tam, variante)
    if ch is None:
        return None, None
    fl = pisos_finos(n, K, ch, orden10, quitar)
    return ch, fl

def chequeo_fino(n, K, tam, fl):
    """Control independiente de la pila fina: ventanas, totales y cuenta t_c de partes."""
    if fl is None or len(fl) != n - K:
        return False
    comps = [c for c, *_ in fl]
    if not ventanas(comps, 1):
        return False
    for j, c in enumerate(comps, 1):
        if sum(c) != n - j:
            return False
    from collections import Counter
    t = Counter(x for c in comps for x in c)
    for cc in range(1, max(tam, default=2) + 1):
        if t.get(cc, 0) != sum(1 for s in tam if s >= cc + 1):
            return False
    return all(v == 0 for cc, v in t.items() if cc > max(tam, default=2) - 1)
