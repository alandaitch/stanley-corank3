# Construcción candidata: inserción de una cuádrupla fusionada en una fila insertable.
# Trabajo de una IA. Ningún humano lo revisó.
from disjuntas_ag_lib import ins

def rank_slot(sigma, e, a):
    j = 1
    while j < len(sigma) and a[sigma[j]] >= a[e]:
        j += 1
    return j

def roles(Q, a, partner):
    o = sorted(Q, key=lambda x: -a[x])  # al, be, ga, de (orden de peso)
    al, be, ga, de = o
    pa = partner[al]
    ty = o.index(pa)  # 1: {al,be},{ga,de}; 2: {al,ga},{be,de}; 3: {al,de},{be,ga}
    return al, be, ga, de, ty

def insert_quad(sig, om, pos, Q, a, partner):
    """Devuelve (sigma, omega, receta)."""
    al, be, ga, de, ty = roles(Q, a, partner)
    # ¿al y be quedarían consecutivos en sigma (con be presente)?
    s_tmp = list(sig)
    for e in (be,):
        s_tmp = s_tmp[:rank_slot(s_tmp, e, a)] + [e] + s_tmp[rank_slot(s_tmp, e, a):]
    j = rank_slot(s_tmp, al, a)
    adj = (j < len(s_tmp) and s_tmp[j] == be)
    if ty == 1 or not adj:
        # Receta R1: pe, r, ql con INS; al con INS, A queda donde está.
        r = partner[al]
        pe, ql = [x for x in (be, ga, de) if x != r]
        for e in (pe, r, ql):
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
        j = rank_slot(sig, al, a)
        n = len(sig)
        A = pos(pe, ql)
        B = [pos(al, sig[i]) for i in range(j)]
        before = {}
        if j < n:
            for t in range(j, n):
                before[pos(sig[j - 1], sig[t])] = pos(al, sig[t])
        new = [u for u in B if u != A]
        for u in om:
            if u in before and before[u] != A:
                new.append(before[u])
            new.append(u)
        return sig[:j] + [al] + sig[j:], new, ('R1', ty)
    # Receta R2: al, be, ga con INS (ga último: B_ga al frente); de con regla propia.
    for e in (al, be, ga):
        sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
    j = rank_slot(sig, de, a)
    n = len(sig)
    ia, ib = sig.index(al), sig.index(be)
    assert ib == ia + 1
    early = [pos(de, sig[i]) for i in range(ia)]
    late = [pos(de, sig[i]) for i in range(ib + 1, j)]
    before = {}
    if j < n:
        for t in range(j, n):
            before[pos(sig[j - 1], sig[t])] = pos(de, sig[t])
    A = pos(al, partner[al])
    if ty == 2:   # pareja de de = be; A = pos(al, ga); se inserta después de A
        anchor, block = A, late + early + [pos(de, al)]
    else:         # ty == 3: pareja de de = al; A = pos(be, ga); se inserta después de pos(al, ga)
        anchor, block = pos(al, ga), early + [pos(de, be)] + late
    new = []
    for u in om:
        if u in before:
            new.append(before[u])
        new.append(u)
        if u == anchor:
            new.extend(block)
    return sig[:j] + [de] + sig[j:], new, ('R2', ty)

def g1_row(Q, a, pos, partner):
    q = max(Q, key=lambda x: a[x])
    p = partner[q]
    r, s = sorted([x for x in Q if x not in (p, q)], key=lambda x: -a[x])
    return [p, q, r, s], [pos(p, s), pos(q, s), pos(p, q), pos(q, r), pos(p, r)]

def build(m, k, a, pos, quad_order=None, priv_first=True):
    """Fila completa: G1 para la cuádrupla 0, privados con INS, cuádruplas con insert_quad."""
    partner = {}
    for i in range(m):
        b = 4 * i
        partner.update({b: b + 1, b + 1: b, b + 2: b + 3, b + 3: b + 2})
    quads = [list(range(4 * i, 4 * i + 4)) for i in range(m)]
    sig, om = g1_row(quads[0], a, pos, partner)
    privs = list(range(4 * m, 4 * m + k))
    order = quad_order if quad_order is not None else list(range(1, m))
    recs = []
    if priv_first:
        for e in privs:
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
    for qi in order:
        sig, om, rec = insert_quad(sig, om, pos, quads[qi], a, partner)
        recs.append(rec)
    if not priv_first:
        for e in privs:
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
    return sig, om, recs
