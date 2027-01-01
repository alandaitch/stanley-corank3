"""Disenos para tres pesados dentro del marco PC (tres.py) y certificado por terna.

Disenos (RESULTADO.md, secciones 3 y 4; F2 en fusion.py, seccion 5):
  colineales (recta M con los tres):
    MT3: L_0 = M. Sin cola. Teorema MT con r = 3.
    MA3: L_0 pasa por un pesado y no es M. Cola: los otros dos pesados (gruesos) y los unitarios de M.
    M0 : L_0 no pasa por pesados. Cola: los tres pesados y los unitarios de M fuera de L_0.
  no colineales (lados M_12, M_13, M_23):
    MTA: L_0 = un lado M_ij. Cola: v_k y los unitarios de los otros dos lados, en un orden de bloques.
    P1 : L_0 pasa por un solo pesado y no es un lado. Cola: los otros dos pesados y unitarios de los lados.
    TA3: L_0 no pasa por pesados. Cola: los tres pesados y unitarios de los lados.
Cada diseno prueba varios ordenes de cola (bloques: cada pesado fuera de L_0, los unitarios de cada lado)
y varios ordenes de las clases pesadas del primer piso de la cola.
mejor_certificado prueba en este orden: MT3, MTA, F2, MA3, P1, M0, TA3, y corta en el primer umbral 1."""
import itertools
from fusion import certificados_F2, verificar_F2
from tres import (Geo, datos_fase_A, buscar_cadenas, T_empates, fase_A, forma_parte, forma_masa,
                  ventana_simbolica, cola_pisos, control_cola, verificar_pila)

MAX_UMBRAL = 12


def colineales(G, H):
    R = G.recta(H[0], H[1])
    return R if H[2] in R else None


def conjunto_B(G, H, L0):
    M = colineales(G, H)
    B = set(L0)
    if M is not None:
        B |= set(M)
    else:
        for p, q in itertools.combinations(H, 2):
            B |= set(G.recta(p, q))
    return B


def nombre_diseno(G, H, L0):
    M = colineales(G, H)
    r = sum(1 for h in H if h in L0)
    if M is not None:
        return {3: 'MT3', 1: 'MA3', 0: 'M0'}[r]
    return {2: 'MTA', 1: 'P1', 0: 'TA3'}[r]


def bloques_cola(G, H, L0, B):
    """Bloques: cada pesado fuera de L_0; los unitarios fuera de L_0 de cada lado (o de M)."""
    pes = [h for h in H if h not in L0]
    M = colineales(G, H)
    lados = [M] if M is not None else [G.recta(p, q) for p, q in itertools.combinations(H, 2)]
    unis = []
    for R in lados:
        u = tuple(sorted(p for p in R if p not in H and p not in L0))
        if u and u not in unis:
            unis.append(u)
    resto = set(B) - set(L0) - set(pes) - set(p for u in unis for p in u)
    assert not resto, resto
    return [(h,) for h in pes], unis


def ordenes_cola(G, H, L0, B, tope=48):
    pes, unis = bloques_cola(G, H, L0, B)
    vistos = 0
    for perm in itertools.permutations(pes + unis):
        yield [p for b in perm for p in b]
        vistos += 1
        if vistos >= tope:
            return


def variantes_pos(G, H, L0, B, cola):
    """Ordenes globales de B para ordenar clases: singletes de L_0, otras clases unitarias, grupos pesados
    (todas sus permutaciones). Devuelve lista de (pos, grupos_pesados_en_orden)."""
    if not cola:
        return [({p: i for i, p in enumerate(sorted(B))}, ([], 0))]
    q = cola[0]
    cl = [c for c in _clases(G, B, q)]
    sing = sorted((c for c in cl if len(c) == 1 and c[0] in L0 and c[0] not in H), key=lambda c: c[0])
    pesadas = [c for c in cl if any(h in c for h in H)]
    otras = sorted((c for c in cl if c not in sing and c not in pesadas), key=min)
    out = []
    unid = [p for c in sing for p in c] + [p for c in otras for p in sorted(c)]
    for perm in itertools.permutations(pesadas):
        for r in range(len(perm) + 1):
            orden = []
            for c in perm[:r]:
                orden += sorted(c, key=lambda p: (p in H, p))
            orden += unid
            for c in perm[r:]:
                orden += sorted(c, key=lambda p: (p in H, p))
            orden.append(q)
            pos = {p: i for i, p in enumerate(orden)}
            grupos = [[h for h in c if h in H] for c in perm]
            out.append((pos, (grupos, r)))
    return out


def _clases(G, S, q):
    g = {}
    for p in S:
        if p != q:
            g.setdefault(G.recta(q, p), []).append(p)
    return [sorted(v) for v in g.values()]


def orden_items(H, ch, kA, w, grupos, variante):
    """Orden de items de la fase A. w: primer pesado de la cola (o None).
    grupos = (lista de grupos pesados en orden, r): el bloque de resto va despues de los r primeros grupos."""
    grupos, r = grupos
    t = [T_empates([c], kA) if c and c[0] == kA else 0 for c in ch]
    ang = [('C', i) for i in range(len(ch)) if t[i] <= 1]
    anc = [('C', i) for i in range(len(ch)) if t[i] >= 2]
    izq = [('T', v) for g in grupos[:r] for v in g]
    der = [('T', v) for g in grupos[r:] for v in g]
    tw = [('T', w)] if w is not None else []
    libres = [('T', v) for v in H if ('T', v) not in izq + der and v != w]
    if variante == 0:
        resto = tw + ang + [('S',)] + anc + libres
    else:
        resto = ang + [('S',)] + tw + anc + libres
    return izq + resto + der


def umbral_union(fa, H, ch, cp, orden, zona_z, w):
    """Menor t <= MAX_UMBRAL tal que la union (ultimo piso fino -> primer piso de cola) y la cola valen
    para todo peso con a_w >= t (y los demas >= 1). None si ninguno."""
    pisos = fase_A(fa, H, ch, orden, zona_z)
    if not cp:
        return 1, pisos
    ultimo = [forma_parte(p, H) for p in pisos[-1]] if pisos else None
    q0, c0 = cp[0]
    nuevo = [forma_masa(c, H) for c in c0]
    tau = forma_masa([q0], H)
    for t in range(1, MAX_UMBRAL + 1):
        lo = [1, 1, 1]
        if w is not None:
            lo[H.index(w)] = t
        if not control_cola(cp, H, lo):
            continue
        if ultimo is None or ventana_simbolica(ultimo, nuevo, tau, lo):
            return t, pisos
        if w is None:
            break
    return None, pisos


def lineas_L0(G, H):
    M = colineales(G, H)
    for R in G.L:
        if len(R) == G.m:
            continue
        yield R


def certificados(G, H, ple=False, todos=False, solo=None):
    """Genera certificados (dict) para la terna H. Con todos=False corta en el primero de umbral 1.
    Orden: MT3, MTA, MA3, P1, M0, TA3; dentro, rectas L_0 mas largas primero."""
    prioridad = {'MT3': 0, 'MTA': 1, 'MA3': 2, 'P1': 3, 'M0': 4, 'TA3': 5}
    Ls = sorted(lineas_L0(G, H), key=lambda R: (prioridad[nombre_diseno(G, H, R)], -len(R), R))
    for usar_ple in ((False, True) if ple else (False,)):
        for L0 in Ls:
            nom = nombre_diseno(G, H, L0)
            if solo is not None and nom not in solo:
                continue
            B = conjunto_B(G, H, L0)
            fa = datos_fase_A(G, H, B)
            if fa is None:
                continue
            ch, metodo = buscar_cadenas(fa, ple=usar_ple)
            if ch is None:
                continue
            if usar_ple and metodo != 'PLE':
                continue
            for cola in ordenes_cola(G, H, L0, B):
                w = cola[0] if cola and cola[0] in H else None
                for pos, grupos in variantes_pos(G, H, L0, B, cola):
                    cp = cola_pisos(G, B, cola, pos)
                    if not control_cola(cp, H, [MAX_UMBRAL] * 3):
                        continue
                    zona_z = [v for g in grupos[0] for v in g]
                    for var in (0, 1):
                        orden = orden_items(H, ch, fa['kA'], w, grupos, var)
                        try:
                            t, pisos = umbral_union(fa, H, ch, cp, orden, zona_z, w)
                        except ValueError:
                            continue
                        if t is None:
                            continue
                        cert = dict(diseno=nom, L0=L0, B=B, cola=cola, pos=pos, grupos=grupos, w=w,
                                    umbral=t, metodo=metodo, ch=ch, fa=fa, orden=orden, zona_z=zona_z,
                                    pisosA=pisos, cp=cp, T=T_empates(ch, fa['kA']))
                        yield cert
                        if not todos and t == 1:
                            return
                    if not cola:
                        break


def todos_los_disenos(G, H, ple=False, solo=None):
    """Certificados PC y F2, en orden de prioridad (F2 despues de MTA)."""
    yield from certificados(G, H, ple=ple, solo=solo or ('MT3', 'MTA'))
    if colineales(G, H) is None and (solo is None or 'F2' in solo):
        yield from certificados_F2(G, H, ple=ple)
    if solo is None:
        yield from certificados(G, H, ple=ple, solo=('MA3', 'P1', 'M0', 'TA3'))


def mejor_certificado(G, H, ple=False, solo=None):
    mejor = None
    for c in todos_los_disenos(G, H, ple=ple, solo=solo):
        if mejor is None or c['umbral'] < mejor['umbral']:
            mejor = c
        if mejor['umbral'] == 1:
            break
    return mejor


def verificar_cert(G, H, cert, pesos):
    """pesos: (a1, a2, a3) para H. Devuelve 'ok', 'bajo umbral' o la razon de la falla."""
    if cert['diseno'] == 'F2':
        return verificar_F2(G, H, cert, pesos)
    if cert['w'] is not None and pesos[H.index(cert['w'])] < cert['umbral']:
        return 'bajo umbral'
    a = [1] * G.m
    for h, x in zip(H, pesos):
        a[h] = x
    return verificar_pila(G, cert['pisosA'], cert['cp'], a)
