"""Diseno F2 (no colineales): MT + fusion (Teorema F) + cola MA.

L_0 = M_ij (lado por v_i y v_j). v_k fuera de L_0. U_ik: unitarios del lado M_ik (g_ik >= 1). U_jk: del lado M_jk.
Orden de referencia: A (puntos fuera de L_0 y de los lados), U_ik, v_k (grueso), U_jk.
Fase virtual: pisos 1..k, k = k_A + g_ik.
  - Torre T_j de v_j en los k pisos (rayos de v_j distintos de L_0 y M_jk).
  - Bloque [T_i][T_k] en la fase A (pisos 1..k_A), con unidades de bloque (Teorema F).
  - Fusion en la transicion k_A -> k_A + 1: el bloque pasa a F = a_i + a_k + (k - s).
  - Cadenas y arena fuera del bloque.
Cola geometrica: v_k (grosor a_k), despues U_jk (pisos finos)."""
from tres import (datos_fase_A, run_D_filas, filas_envolvente, T_empates, verifica_M1_M2, cadenas_exactas,
                  ancho_cadena, forma_masa, ventana_simbolica, cola_pisos, control_cola, capas_numericas,
                  control_capas, verifica, multicomplejo_rapido, hvec)
import itertools

MAX_UMBRAL = 12


def perfil(X, k):
    Xs = sorted(X, reverse=True)
    assert len(Xs) == k
    if any(Xs[i] - Xs[i + 1] > 1 for i in range(len(Xs) - 1)):
        return None
    return Xs


def datos_F2(G, H, i, j, k):
    """i, j, k: indices en H. Devuelve dict o None si no aplica."""
    vi, vj, vk = H[i], H[j], H[k]
    L0 = G.recta(vi, vj)
    if vk in L0:
        return None
    Mik, Mjk = G.recta(vi, vk), G.recta(vj, vk)
    Uik = sorted(p for p in Mik if p not in (vi, vk))
    Ujk = sorted(p for p in Mjk if p not in (vj, vk))
    if not Uik:
        return None
    Bc = set(L0) | set(Mjk)                     # conjunto de la cola (incluye v_k)
    A = sorted(p for p in range(G.m) if p not in Bc and p not in Uik)
    kA, gik = len(A), len(Uik)
    k = kA + gik
    Aset, Uset = set(A), set(Uik)
    # torres
    X = {vi: [], vj: [], vk: []}
    for v, borrables in ((vi, Aset), (vk, Aset), (vj, Aset | Uset)):
        for R in G.por_punto[v]:
            if R in (L0, Mik, Mjk):
                continue
            enA = [p for p in R if p in borrables]
            if not enA:
                continue
            assert not any(h in R for h in H if h != v)
            d = sum(1 for p in R if p in Bc and p != v)
            X[v] += list(range(d, d + len(enA)))
    xi, xk, xj = perfil(X[vi], kA), perfil(X[vk], kA), perfil(X[vj], k)
    if xi is None or xk is None or xj is None:
        return None
    # demandas: rectas sin pesados que tocan A u U_ik
    from collections import Counter
    partes = Counter()
    for R in G.L:
        if any(h in R for h in H):
            continue
        enA = [p for p in R if p in Aset or p in Uset]
        if not enA:
            continue
        b = len(R) - len(enA)
        for c in range(len(enA)):
            if b + c >= 2:
                partes[b + c] += 1
    J = max(partes) - 1 if partes else 0
    nu = [0] + [sum(c for w, c in partes.items() if w >= t + 1) for t in range(1, J + 1)] if J else [0]
    ei = xi[-1] if kA else 0
    ek = xk[-1] if kA else 0
    rho = gik - 1 - ei - ek
    return dict(vi=vi, vj=vj, vk=vk, L0=L0, Mik=Mik, Mjk=Mjk, Uik=Uik, Ujk=Ujk, Bc=Bc, A=A, kA=kA, k=k,
                xi=xi, xk=xk, xj=xj, nu=nu, ei=ei, ek=ek, rho=rho, m=G.m)


def plan_F2(d):
    """Borrados en el bloque (Teorema F): codicioso con tope. Devuelve (u, borra, dentro_en_fusion) o None."""
    kA, xi, xk, rho = d['kA'], d['xi'], d['xk'], d['rho']
    saltos = [(xi[s - 1] - xi[s]) + (xk[s - 1] - xk[s]) for s in range(1, kA)]
    Jb = sum(saltos)

    def simula(tope):
        pend, hechos, u, borra = 0, 0, [None, 0], set()
        for s in range(1, kA):
            nj = saltos[s - 1]
            if hechos < tope and (nj >= 1 or pend > 0):
                borra.add(s)
                hechos += 1
                pend += nj - 1
            else:
                pend += nj
            u.append(pend)
        return u, borra, pend

    if kA == 0:
        # sin fase A: el bloque es solo a_i + a_k; F(1) = a_i + a_k + g_ik - 1
        return None if d['k'] < 1 else ([None], set(), None)
    _, _, P = simula(Jb)
    opciones = []
    if max(P, 0) <= rho <= Jb:
        opciones.append((rho, False))
    if max(P, 0) <= rho + 1 <= Jb and (rho + 1 >= 1 or d['ei'] + d['ek'] >= 1):
        opciones.append((rho + 1, True))
    if not opciones:
        return None
    t, dentro = opciones[0]
    u, borra, P2 = simula(Jb - t)
    assert P2 == t
    return u, borra, dentro


def perfil_C(d, plan):
    m, kA, k = d['m'], d['kA'], d['k']
    u = plan[0]
    C = [None]
    for s in range(1, k + 1):
        if s <= kA:
            C.append(m - 3 - s - d['xj'][s - 1] - d['xi'][s - 1] - d['xk'][s - 1] - u[s])
        else:
            C.append(m - 3 - k - d['xj'][s - 1])
    return C


def cadenas_F2(d, C, ple=False):
    k, nu = d['k'], d['nu']
    if len(nu) <= 1 or max(nu) == 0:
        return ([], 'vacio') if min(C[1:]) >= 0 else (None, 'capacidad')
    filas = filas_envolvente(C, k)
    mejor = None
    if filas is not None:
        ch = run_D_filas(filas, nu)
        if ch is not None and verifica_M1_M2(k, C, nu, ch):
            mejor = (ch, 'D')
            if T_empates(ch, k) <= 1:
                return mejor
    if ple:
        ch = cadenas_exactas(k, 0, [], nu, sin_empates=True, H=C)
        if ch is not None and verifica_M1_M2(k, C, nu, ch):
            return ch, 'PLE'
    return mejor if mejor else (None, 'D falla')


def pisos_F2(d, plan, ch, orden):
    """Pisos virtuales etiquetados. orden: items fuera del bloque, en orden, con ('S',) para la arena;
    el bloque [T_i][T_k] va al final. Etiquetas: ('T', v, x), ('C', i, w), ('S',), ('U',), ('F', c)."""
    kA, k = d['kA'], d['k']
    vi, vj, vk = d['vi'], d['vj'], d['vk']
    xs = {vi: d['xi'], vk: d['xk'], vj: d['xj']}
    u, borra, dentro = plan

    def x(v, s):
        if v == vj:
            return xs[v][s - 1]
        return xs[v][s - 1] if s <= kA else 0

    C1 = d['C'][1]
    usados = sum(ancho_cadena(c, 1) for c in ch)
    arena = C1 - usados
    if arena < 0:
        raise ValueError('capacidad del piso 1')
    piso = []
    for it in orden:
        if it[0] == 'S':
            piso += [('S',)] * arena
        elif it[0] == 'T':
            piso.append(('T', it[1], x(it[1], 1)))
        else:
            w = ancho_cadena(ch[it[1]], 1)
            if w > 0:
                piso.append(('C', it[1], w))
    if kA >= 1:
        piso += [('T', vi, x(vi, 1)), ('T', vk, x(vk, 1))]
    else:
        piso.append(('F', d['k'] - 1))
    pisos = [piso]
    for s in range(1, k):
        # items afectados fuera del bloque
        afect = set()
        for j2, c in enumerate(ch):
            if ancho_cadena(c, s) > ancho_cadena(c, s + 1):
                afect.add(('C', j2))
        if xs[vj][s - 1] > xs[vj][s]:
            afect.add(('T', vj))
        salta_blq = set()
        if s <= kA:
            for v in (vi, vk):
                if x(v, s) > x(v, s + 1):
                    salta_blq.add(v)
        # punto de borrado
        idx = {(p[0], p[1]): t for t, p in enumerate(piso) if p[0] in ('T', 'C')}
        idxF = [t for t, p in enumerate(piso) if p[0] == 'F']
        if s > kA:
            D = ('F', idxF[0])
        else:
            en_bloque = (s in borra) if s < kA else dentro
            if en_bloque:
                if salta_blq:
                    v = vk if vk in salta_blq else vi
                    D = ('T', idx[('T', v)])
                else:
                    us = [t for t, p in enumerate(piso) if p[0] == 'U']
                    if not us:
                        raise ValueError('sin unidad de bloque en %d' % s)
                    D = ('U', us[-1])
            else:
                af = [idx[it] for it in afect]
                if af:
                    D = ('item', max(af))
                else:
                    ar = [t for t, p in enumerate(piso) if p[0] == 'S']
                    if not ar:
                        raise ValueError('sin arena libre en %d' % s)
                    D = ('S', max(ar))
        nuevo = []
        for t, p in enumerate(piso):
            esD = (t == D[1])
            if p[0] in ('S', 'U'):
                if not esD:
                    nuevo.append(p)
                continue
            if p[0] == 'F':
                nuevo.append(('F', p[1] - 1) if esD else p)
                continue
            it = (p[0], p[1])
            if p[0] == 'T' and p[1] in (vi, vk):
                if p[1] not in salta_blq:
                    nuevo.append(p)
                    continue
                np_ = ('T', p[1], x(p[1], s + 1))
                if esD:
                    nuevo.append(np_)
                elif t < D[1]:
                    nuevo += [np_, ('U',)]
                else:
                    nuevo += [('U',), np_]
                continue
            if it not in afect:
                nuevo.append(p)
                continue
            if p[0] == 'T':
                np_ = ('T', p[1], x(p[1], s + 1))
            else:
                w1 = ancho_cadena(ch[p[1]], s + 1)
                np_ = ('C', p[1], w1) if w1 > 0 else ('S',)
            if esD:
                nuevo.append(np_)
            elif t < D[1]:
                nuevo += [np_, ('S',)]
            else:
                nuevo += [('S',), np_]
        if s == kA:
            t0 = len(nuevo)
            while t0 > 0 and (nuevo[t0 - 1][0] == 'U' or (nuevo[t0 - 1][0] == 'T' and nuevo[t0 - 1][1] in (vi, vk))):
                t0 -= 1
            tot = sum(1 if p[0] == 'U' else p[2] for p in nuevo[t0:])
            if tot != d['Uik'].__len__() - 1:
                raise ValueError('fusion: %d, se pide %d' % (tot, len(d['Uik']) - 1))
            nuevo = nuevo[:t0] + [('F', tot)]
        pisos.append(nuevo)
        piso = nuevo
    # control de masas: parte constante = m - 3 - s (F lleva a_i + a_k)
    for s, p in enumerate(pisos, 1):
        tot = sum(q[2] if q[0] in ('T', 'C') else (q[1] if q[0] == 'F' else 1) for q in p)
        assert tot == d['m'] - 3 - s, ('masa F2', s, tot)
    return pisos


def forma_F2(p, H, d):
    f = [0] * (1 + len(H))
    if p[0] == 'T':
        f[0] = p[2]
        f[1 + H.index(p[1])] = 1
    elif p[0] == 'F':
        f[0] = p[1]
        f[1 + H.index(d['vi'])] = 1
        f[1 + H.index(d['vk'])] = 1
    elif p[0] == 'C':
        f[0] = p[2]
    else:
        f[0] = 1
    return tuple(f)


def numerica_F2(piso, a, d):
    out = []
    for p in piso:
        if p[0] == 'T':
            out.append(a[p[1]] + p[2])
        elif p[0] == 'F':
            out.append(a[d['vi']] + a[d['vk']] + p[1])
        elif p[0] == 'C':
            out.append(p[2])
        else:
            out.append(1)
    return out


def variantes_pos_F2(G, H, d):
    """Orden de clases del piso grueso de v_k: grupos {v_j} u U_jk, {v_i} y el bloque de singletes de L_0."""
    vi, vj, vk = d['vi'], d['vj'], d['vk']
    sing = sorted(p for p in d['L0'] if p not in H)
    gj = sorted(d['Ujk']) + [vj]
    gi = [vi]
    out = []
    for perm in itertools.permutations(['R', 'j', 'i']):
        orden = []
        for e in perm:
            orden += {'R': sing, 'j': gj, 'i': gi}[e]
        orden.append(vk)
        out.append(({p: t for t, p in enumerate(orden)}, perm))
    return out


def certificados_F2(G, H, ple=False, todos=False):
    for i, j, k in itertools.permutations(range(3)):
        d = datos_F2(G, H, i, j, k)
        if d is None:
            continue
        plan = plan_F2(d)
        if plan is None:
            continue
        if d['kA'] == 0:
            continue
        C = perfil_C(d, plan)
        d['C'] = C
        ch, metodo = cadenas_F2(d, C, ple=ple)
        if ch is None:
            continue
        vi, vj, vk = d['vi'], d['vj'], d['vk']
        cola = [vk] + list(d['Ujk'])
        for pos, perm in variantes_pos_F2(G, H, d):
            cp = cola_pisos(G, d['Bc'], cola, pos)
            if not control_cola(cp, H, [MAX_UMBRAL] * 3):
                continue
            if perm[-1] != 'i':
                continue                     # F (que contiene a v_i) va al final del piso virtual
            # items fuera del bloque, en el orden de perm sin 'i'
            t = [T_empates([c], d['k']) if c and c[0] == d['k'] else 0 for c in ch]
            ang = [('C', q) for q in range(len(ch)) if t[q] <= 1]
            anc = [('C', q) for q in range(len(ch)) if t[q] >= 2]
            orden = []
            for e in perm[:-1]:
                orden += (ang + [('S',)] + anc) if e == 'R' else [('T', vj)]
            try:
                pisos = pisos_F2(d, plan, ch, orden)
            except ValueError:
                continue
            ultimo = [forma_F2(p, H, d) for p in pisos[-1]]
            q0, c0 = cp[0]
            nuevo = [forma_masa(c, H) for c in c0]
            tau = forma_masa([q0], H)
            umbral = None
            for tt in range(1, MAX_UMBRAL + 1):
                lo = [1, 1, 1]
                lo[H.index(vk)] = tt
                if control_cola(cp, H, lo) and ventana_simbolica(ultimo, nuevo, tau, lo):
                    umbral = tt
                    break
            if umbral is None:
                continue
            cert = dict(diseno='F2', L0=d['L0'], B=d['Bc'], cola=cola, pos=pos, grupos=perm, w=vk, umbral=umbral,
                        metodo=metodo, ch=ch, fa=d, orden=orden, pisosA=pisos, cp=cp,
                        T=T_empates(ch, d['k']), plan=plan)
            yield cert
            if not todos and umbral == 1:
                return


def verificar_F2(G, H, cert, pesos):
    d = cert['fa']
    if pesos[H.index(cert['w'])] < cert['umbral']:
        return 'bajo umbral'
    a = [1] * G.m
    for h, x in zip(H, pesos):
        a[h] = x
    capas = [(numerica_F2(p, a, d), 1) for p in cert['pisosA']]
    for q, cl in cert['cp']:
        capas.append(([sum(a[p] for p in c) for c in cl], a[q]))
    if not control_capas(capas):
        return 'anidamiento'
    return verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a))
