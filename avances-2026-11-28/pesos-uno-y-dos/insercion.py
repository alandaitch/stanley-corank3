# Construcción por inserción con coordenada corta (teoremas I, U y D de RESULTADO.md).
# Base: certificado con una coordenada acotada por |N0|-K0-1.
# Inserción de p (peso a): escalera E_P de su contracción con el grupo designado al final;
# pegado (15) del informe. La primera inserción apila en una coordenada no corta de la base;
# las siguientes apilan siempre en la coordenada de apilado anterior.
from nucleo import *
from dprima import profile, dprime_floors

class Cert:
    """Ideal con coordenadas nombradas: s = corta, z = apilado actual, x = la otra."""
    def __init__(self, mons, short, stack):
        self.mons = set(mons)     # tuplas (c0,c1,c2)
        self.short = short        # índice de la coordenada corta
        self.stack = stack        # índice de apilado (None si aún no hubo inserción)

def sub_geo(G, pts):
    """Restricción de G a pts (puede ser de rango dos: se devuelven rectas sin chequeo)."""
    S = set(pts)
    lines = [L & S for L in G.lines if len(L & S) >= 2]
    return lines

def base_dprime(G, pts):
    """Base con D' (pesos 1 o C6). Coordenada corta = piso (índice 2)."""
    lines = sub_geo(G, pts)
    H = Geo(pts, lines, {p: G.w[p] for p in pts})
    n, K, sec = profile(H)
    fl, why = dprime_floors(n, K, sec)
    if fl is None:
        return None
    return Cert(stack_ideal(fl), 2, None), H

def base_dilated(G, pts, b=2):
    """Base con todos los pesos iguales a b: dilatación del certificado D' del simple."""
    lines = sub_geo(G, pts)
    S = Geo(pts, lines, {p: 1 for p in pts})
    n, K, sec = profile(S)
    fl, why = dprime_floors(n, K, sec)
    if fl is None:
        return None
    I = stack_ideal(fl)
    D = set()
    for u in I:
        for v0 in range(b):
            for v1 in range(b):
                for v2 in range(b):
                    D.add((b*u[0]+v0, b*u[1]+v1, b*u[2]+v2))
    return Cert(D, 2, None)

def groups_at(G, cur, p):
    """Grupos de la contracción en p dentro de cur (lista de pesos y conjuntos)."""
    out = []
    cs = set(cur)
    for L in G.lines:
        if p in L:
            g = (L - {p}) & cs
            if g:
                out.append(g)
    return out

def insert(cert, G, cur, p, wsmall_ok=None, first_stack=None, desc=False):
    """Pega la clase p sobre el certificado de cur. Devuelve el nuevo certificado o None."""
    a = G.w[p]
    W = sum(G.w[x] for x in cur)
    grs = groups_at(G, cur, p)
    ws = sorted((sum(G.w[x] for x in g) for g in grs))
    # designado = el más pesado, al final; los demás en orden creciente
    comp = (sorted(ws[:-1], reverse=True) if desc else ws[:-1]) + [ws[-1]]
    E = staircase(comp)
    s = cert.short
    if cert.stack is None:
        st = first_stack if first_stack is not None else [i for i in range(3) if i != s][0]
    else:
        st = cert.stack
    o = [i for i in range(3) if i not in (s, st)][0]
    # sección en el plano st = 0, con coordenadas (x=o, y=s)
    sec = {(m[o], m[s]) for m in cert.mons if m[st] == 0}
    if not sec <= E:
        return None
    new = set()
    for (x, y) in E:
        for z in range(a):
            new.add((x, y, z))
    for m in cert.mons:
        new.add((m[o], m[s], m[st] + a))
    return Cert(new, 1, 2)

def build(G, base_pts, order, base_kind):
    if base_kind == "dprime":
        r = base_dprime(G, base_pts)
        if r is None:
            return None, "base"
        cert = r[0]
    elif base_kind == "dilated":
        cert = base_dilated(G, base_pts)
        if cert is None:
            return None, "base"
    elif base_kind == "rank2":
        # base = recta m (lista ordenada) + ápice: base_pts = (m_pts, apex)
        m_pts, apex = base_pts
        a = G.w[apex]
        comp = [G.w[x] for x in m_pts]
        cert = Cert({(x, y, z) for (x, y) in staircase(comp) for z in range(a)}, 2, None)
        base_pts = list(m_pts) + [apex]
    cur = list(base_pts)
    for p in order:
        cert = insert(cert, G, cur, p)
        if cert is None:
            return None, "seccion en %s" % p
        cur.append(p)
    return cert, "ok"
