# Experimento 4: receta "no adyacente" para insertar una cuádrupla.
# Q en orden de peso: al (más pesado), r = pareja de al; otro par {pe, ql} (pe antes que ql).
# Orden de inserción: pe, r, ql con INS en su rango; al último con INS, dejando A donde está.
import random, sys
from disjuntas_ag_lib import config, check_sym, ins
from disjuntas_ag_e1 import g1_row, rank_slot, ins_last

def quad_roles(Q, a):
    b = Q[0]
    partner = {b: b + 1, b + 1: b, b + 2: b + 3, b + 3: b + 2}
    o = sorted(Q, key=lambda x: -a[x])
    al = o[0]; r = partner[al]
    other = [x for x in o if x not in (al, r)]
    pe, ql = other  # pe más pesado
    ty = o.index(r)
    return al, r, pe, ql, ty

def insert_quad(sig, om, pos, Q, a):
    al, r, pe, ql, ty = quad_roles(Q, a)
    for e in (pe, r, ql):
        sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
    j = rank_slot(sig, al, a)
    adj = (j < len(sig) and sig[j] == pe)
    sig, om = ins_last(sig, om, pos, al, j, 'leave')
    return sig, om, ty, adj

def run(T, seed):
    rng = random.Random(seed)
    stats = {}
    for _ in range(T):
        m = rng.randint(2, 4); k = rng.randint(0, 3)
        pts, pos = config(m, k)
        fam = rng.randint(0, 2)
        if fam == 0: a = {x: rng.random() for x in pts}
        elif fam == 1: a = {x: rng.randint(1, 4) for x in pts}
        else: a = {x: 2 ** rng.randint(0, 6) for x in pts}
        # orden estricto que refina los pesos (el chequeo simbólico cubre la cámara cerrada)
        a = {x: a[x] + 1e-9 * rng.random() for x in pts}
        quads = [pts[4 * i:4 * i + 4] for i in range(m)]
        sig, om = g1_row(quads[0], a, pos)
        privs = pts[4 * m:]
        for e in privs:
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
        order = quads[1:]; rng.shuffle(order)
        for Q in order:
            sig, om, ty, adj = insert_quad(sig, om, pos, Q, a)
            res = check_sym(sig, om, pos) if False else None
            # chequeo simbólico en la cámara del orden estricto que usa sigma
            ok = check_sym(sig, om, pos) is None
            key = (ty, adj)
            stats.setdefault(key, [0, 0]); stats[key][0] += ok; stats[key][1] += 1
            if not ok:
                break
    return stats

if __name__ == '__main__':
    st = run(int(sys.argv[1]), int(sys.argv[2]))
    for k_ in sorted(st): print('tipo, adyacente', k_, 'bien/total', st[k_])
