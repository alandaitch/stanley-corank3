# Motor general de pelado (en construccion): validez de una sucesion CUALQUIERA de etapas en 3 ejes.
# Una etapa es (punto, eje d, (e, f), lista ordenada de clases), como en full_check_3axis de otra IA.
# La escalera de la etapa vive en el plano (e, f): el corte l da e < W - l, f < l.
# Validez = Teorema W1 en cada etapa: la proyeccion a lo largo de d_i de todo bloque posterior, corrida por los pesos
# de las etapas intermedias, cabe en la escalera de la etapa i. Alcanza con mirar j > i hasta la primera etapa del mismo eje, inclusive.
# Un bloque de otro eje se proyecta en un rectangulo; uno del mismo eje, en su escalera.
# valido_num: control numerico directo.  formula: la misma condicion como formula de z3 (lineal, con "y" y "o").
# Uso: python3 pelado_general.py control SEMILLA CANTIDAD      (compara valido_num con el ideal completo en sucesiones al azar)
import itertools, sys, os, random
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)

def _cortes(ws): return list(itertools.accumulate(ws))[:-1]

def condiciones(etapas):
    """Lista de (i, [rectangulos]) en forma simbolica: cada cota es una lista de puntos (su suma es la cota)."""
    out = []; m = len(etapas)
    for i in range(m):
        p_i, d_i, (e_i, f_i), cl_i = etapas[i]; o = {0: [], 1: [], 2: []}
        for j in range(i + 1, m):
            p_j, d_j, (e_j, f_j), cl_j = etapas[j]
            todo = [x for c in cl_j for x in sorted(c)]; rects = []
            if d_j == d_i:
                acc = []
                for c in cl_j[:-1]:
                    acc = acc + sorted(c); resto = [x for x in todo if x not in acc]
                    rects.append({e_j: list(resto), f_j: list(acc)})          # e < W - l, f < l
            elif len(cl_j) >= 2:
                c3 = 3 - d_i - d_j
                ext = [x for x in todo if x not in cl_j[0]] if c3 == e_j else [x for x in todo if x not in cl_j[-1]]
                rects.append({d_j: [p_j], c3: ext})
            for r in rects: out.append((i, {e_i: r[e_i] + o[e_i], f_i: r[f_i] + o[f_i]}))
            if d_j == d_i: break
            o[d_j] = o[d_j] + [p_j]
    return out

def valido_num(etapas, a):
    for st in etapas:
        if len(st[3]) < 2: return False
    for i, r in condiciones(etapas):
        p_i, d_i, (e_i, f_i), cl_i = etapas[i]; ws = [sum(a[x] for x in c) for c in cl_i]; W = sum(ws)
        be = sum(a[x] for x in r[e_i]); bf = sum(a[x] for x in r[f_i])
        if not any(be <= W - l and bf <= l for l in _cortes(ws)): return False
    return True

def formula(etapas, V):
    import z3
    S = lambda pts: z3.Sum([V[x] for x in pts]) if pts else z3.RealVal(0)
    conj = []
    for i, r in condiciones(etapas):
        p_i, d_i, (e_i, f_i), cl_i = etapas[i]; todo = [x for c in cl_i for x in sorted(c)]; be = S(r[e_i]); bf = S(r[f_i]); ops = []; acc = []
        for c in cl_i[:-1]:
            acc = acc + sorted(c); resto = [x for x in todo if x not in acc]
            ops.append(z3.And(be <= S(resto), bf <= S(acc)))
        conj.append(z3.Or(ops))
    return z3.And(conj) if conj else z3.BoolVal(True)

if __name__ == "__main__" and sys.argv[1] == "control":
    sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
    from gp5_4_ag_lib import full_check_3axis
    import cubrir_rl as C
    seed, cnt = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); acuerdos = validos = desac = 0
    tipos = [(4, []), (4, [(0, 1, 2)]), (5, []), (5, [(0, 1, 2)]), (5, [(0, 1, 2), (0, 3, 4)])]
    while acuerdos + desac < cnt:
        k, largas = rng.choice(tipos); rl = C.rectas_de_R(k, largas); rng.shuffle(rl); pos = []; usadas = set()
        for l in rl:
            if l in usadas or rng.random() < 0.35: continue
            grupo = [l]; usadas.add(l)
            if rng.random() < 0.4:
                for l2 in rl:
                    if l2 not in usadas and not set(l2) & set(l): grupo.append(l2); usadas.add(l2); break
            pos.append(grupo)
        if len(pos) < 2: continue
        g = C.GeoRL(k, largas, pos, rng.randint(0, 1)); a = {p: rng.randint(1, 4) for p in g.points}
        if sum(a.values()) > 34: continue
        # sucesion al azar: se borran puntos en orden al azar hasta que el resto sea colineal; ejes y ordenes de clases al azar
        orden = g.points[:]; rng.shuffle(orden); Q = set(g.points); etapas = []
        for p in orden:
            if not g.rank3(Q): break
            cl = g.classes(Q, p); rng.shuffle(cl); d = rng.randrange(3); ef = [x for x in range(3) if x != d]; rng.shuffle(ef)
            etapas.append((p, d, tuple(ef), cl)); Q.discard(p)
        if g.rank3(Q) or any(len(st[3]) < 2 for st in etapas): continue
        ok_ideal, msg = full_check_3axis(g, a, etapas); ok_num = valido_num(etapas, a)
        if ok_ideal == ok_num: acuerdos += 1; validos += ok_num
        else: desac += 1; print("DESACUERDO", a, etapas, ok_ideal, ok_num, msg, flush=True)
    print("control del motor general: %d sucesiones al azar; acuerdos con el ideal completo %d (validas %d); desacuerdos %d" % (cnt, acuerdos, validos, desac))
