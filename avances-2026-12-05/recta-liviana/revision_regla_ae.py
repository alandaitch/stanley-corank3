# Revision de regla_INFORME.md: Lema AE y Corolario AE1 (5.3). Programa propio.
# Uso: python3 revision_regla_ae.py SEMILLA
import random
import sys
from revision_regla_lib import *

SEM = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(SEM)


def buscar_omega(inst, rng, rondas=6, pasos=1500):
    """Busqueda local de un orden omega de lugares con el Lema 4 exacto (cuenta de cortes sin pareja)."""
    n = inst['n']
    for _ in range(rondas):
        om = list(range(n))
        rng.shuffle(om)
        cur = fallas4(inst, om)
        if cur == 0:
            return om
        for _ in range(pasos):
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i == j:
                continue
            x = om.pop(i)
            om.insert(j, x)
            f = fallas4(inst, om)
            if f <= cur:
                cur = f
                if f == 0:
                    return om
            else:
                om.insert(i, om.pop(j))
    return None


def construir_N(inst2, om2, a_e, b_pesos, privado=True, rev=False, fusion_con=None):
    """Arma N a partir de N2 (inst2, om2) agregando e al final de sigma.
    b_pesos[s-1] = peso del anfitrion de la recta (r_s, e); 0 = lugar virtual.
    fusion_con: dict s -> id de lugar de N2 con el que se fusiona la recta (r_s, e) (control negativo: e no privado)."""
    k2 = inst2['k']
    k = k2 + 1
    P2 = inst2['P']
    grupos = [[] for _ in range(P2)]
    for p, u in inst2['pp'].items():
        grupos[u].append(p)
    pg = list(inst2['w'][:P2])
    libres = list(inst2['w'][P2:])
    b_ids = []
    fusion_con = fusion_con or {}
    for s in range(1, k2 + 1):
        if s in fusion_con:
            u = fusion_con[s]
            grupos[u].append((s, k))
            b_ids.append(u)
        else:
            grupos.append([(s, k)])
            pg.append(b_pesos[s - 1])
            b_ids.append(len(grupos) - 1)
    inst = nueva(k, inst2['a'][1:] + [a_e], grupos, pg, libres)
    # ids: grupos viejos (0..P2-1) conservan id; nuevos van despues; libres se corren
    nuevos = len(grupos) - P2
    om_viejo = [u if u < P2 else u + nuevos for u in om2]
    b_orden = b_ids[::-1] if rev else b_ids
    bset = []
    for u in b_orden:
        if u not in bset and u >= P2:
            bset.append(u)
    # lugares fusionados (control negativo): el lugar viejo ya esta en om_viejo
    om = bset + om_viejo
    return inst, om


def generar_N2(rng, hip_liviana=True):
    k2 = rng.randint(3, 7)
    pf = rng.choice([0, 0.2, 0.4, 0.6])
    grupos, host = grupos_azar(k2, rng, pf, rng.choice([0.3, 0.6, 1.0]))
    reg = rng.choice(['chicos', 'medios', 'anchos', 'casi'])
    if reg == 'chicos':
        a = [rng.randint(2, 4) for _ in range(k2)]
    elif reg == 'medios':
        a = [rng.randint(3, 15) for _ in range(k2)]
    elif reg == 'anchos':
        a = [rng.randint(3, 60) for _ in range(k2)]
    else:
        b = rng.randint(10, 40)
        a = [b + rng.randint(0, 3) for _ in range(k2)]
    a = [a[0]] + sorted(a[1:], reverse=True)
    cota = min(a)
    if hip_liviana:
        pg = [rng.randint(1, cota) if h else 0 for h in host]
    else:
        pg = [rng.randint(1, 60) if h else 0 for h in host]
    nl = rng.randint(0, 3)
    libres = [rng.randint(1, 60) for _ in range(nl)]
    while sum(1 for x in pg if x > 0) + len(libres) < 2:
        libres.append(rng.randint(1, 60))
    return nueva(k2, a, grupos, pg, libres)


def main():
    print('semilla', SEM)
    # ---------- Lema AE ----------
    # N2 con pila valida (hallada por busqueda local, no necesariamente (F)); a(e) <= a(r_i), 2<=i<=k-1.
    tot = skip = ok = 0
    ok_noF = 0
    neg_rev = neg_pesado = neg_nopriv = 0
    tot_rev = tot_pesado = tot_nopriv = 0
    virt = 0
    intentos = 0
    ejemplos = []
    while tot < 800 and intentos < 20000:
        intentos += 1
        inst2 = generar_N2(rng, hip_liviana=(rng.random() < 0.85))
        om2 = buscar_omega(inst2, rng)
        if om2 is None:
            skip += 1
            continue
        k2 = inst2['k']
        a_min = min(inst2['a'][2:]) if k2 >= 2 else 1
        a_e = rng.randint(1, a_min)
        b_pesos = [0 if rng.random() < 0.35 else rng.randint(1, 60) for _ in range(k2)]
        virt += sum(1 for x in b_pesos if x == 0)
        N, om = construir_N(inst2, om2, a_e, b_pesos)
        tot += 1
        good = lema4(N, om)
        ok += good
        if not good and len(ejemplos) < 3:
            ejemplos.append((inst2, om2, a_e, b_pesos))
        if good and not cond_F(N, om):
            ok_noF += 1
        # control negativo 1: bloque B al reves
        if any(b_pesos) or True:
            Nr, omr = construir_N(inst2, om2, a_e, b_pesos, rev=True)
            tot_rev += 1
            neg_rev += (not lema4(Nr, omr))
        # control negativo 2: e mas pesado que algun r_i (i>=2): a_e > a_min
        if k2 >= 3:
            a_e2 = rng.randint(a_min + 1, a_min + 40)
            Np, omp = construir_N(inst2, om2, a_e2, b_pesos)
            tot_pesado += 1
            neg_pesado += (not lema4(Np, omp))
        # control negativo 3: e no privado: la recta (r_s,e) se fusiona con un lugar de N2 con pares ajenos
        cand = []
        for s in range(1, k2 + 1):
            for u in range(inst2['P']):
                pares = [p for p, v in inst2['pp'].items() if v == u]
                if pares and all(s not in p for p in pares) and inst2['w'][u] > 0:
                    cand.append((s, u))
        if cand:
            s, u = rng.choice(cand)
            Nn, omn = construir_N(inst2, om2, a_e, b_pesos, fusion_con={s: u})
            tot_nopriv += 1
            neg_nopriv += (not lema4(Nn, omn))
    print('AE: instancias N2 con pila hallada y armadas:', tot, '(sorteos sin pila hallada:', skip, ')')
    print('AE: pilas armadas que pasan el Lema 4 directo:', ok, 'de', tot, '; fallas', tot - ok)
    print('AE: de las que pasan, cuantas NO cumplen (F) (o sea, pila exacta que no es de tipo (F)):', ok_noF)
    print('AE: lugares virtuales entre los b_s:', virt)
    print('AE negativo 1 (bloque B al reves): fallan', neg_rev, 'de', tot_rev)
    print('AE negativo 2 (a(e) mayor que algun a(r_i)): fallan', neg_pesado, 'de', tot_pesado)
    print('AE negativo 3 (e no privado, recta (r_s,e) fusionada con otro lugar): fallan', neg_nopriv, 'de', tot_nopriv)
    for e in ejemplos:
        print('  FALLA AE', e)

    # ---------- Corolario AE1 ----------
    tot = skip = ok = 0
    intentos = 0
    neg = tot_neg = 0
    ej1 = []
    while tot < 600 and intentos < 40000:
        intentos += 1
        k = rng.randint(4, 7)
        # e = k es privado y el mas liviano de R; anfitriones <= a(e)
        pf = rng.choice([0, 0.2, 0.4, 0.6])
        grupos, host = grupos_azar(k, rng, pf, rng.choice([0.3, 0.6, 1.0]))
        if any(len(g) > 1 and any(k in p for p in g) for g in grupos):
            continue
        reg = rng.choice(['chicos', 'medios', 'anchos', 'casi'])
        if reg == 'chicos':
            a = [rng.randint(2, 4) for _ in range(k)]
        elif reg == 'medios':
            a = [rng.randint(3, 15) for _ in range(k)]
        elif reg == 'anchos':
            a = [rng.randint(3, 60) for _ in range(k)]
        else:
            b = rng.randint(10, 40)
            a = [b + rng.randint(0, 3) for _ in range(k)]
        ae = min(a)
        resto = sorted([x for x in a], reverse=True)
        resto.remove(ae)
        # r_1 al azar entre los que quedan; e al final
        r1 = resto.pop(rng.randrange(len(resto)))
        a_sig = [r1] + resto + [ae]                # sigma = (r_1, resto decreciente, e)
        pg = [rng.randint(1, ae) if h else 0 for h in host]
        libres = [rng.randint(1, 60) for _ in range(rng.randint(0, 3))]
        # N2 = quitar e y los anfitriones de sus rectas
        P = len(grupos)
        con_e = [i for i, g in enumerate(grupos) if any(k in p for p in g)]
        sin_e = [i for i in range(P) if i not in con_e]
        grupos2 = [grupos[i] for i in sin_e]
        pg2 = [pg[i] for i in sin_e]
        L2 = sum(1 for x in pg2 if x > 0) + len(libres)
        if L2 < 2:
            continue
        inst2 = nueva(k - 1, a_sig[:-1], grupos2, pg2, libres)
        om2 = buscar_omega(inst2, rng)
        if om2 is None:
            skip += 1
            continue
        # N con los b_s: anfitrion de (r_s,e) = pg del grupo correspondiente
        b_pesos = []
        for s in range(1, k):
            for i in con_e:
                if any(p == (s, k) for p in grupos[i]):
                    b_pesos.append(pg[i])
        N, om = construir_N(inst2, om2, ae, b_pesos)
        tot += 1
        good = lema4(N, om)
        ok += good
        if not good and len(ej1) < 3:
            ej1.append((inst2, om2, ae, b_pesos))
        # control negativo: e no es el mas liviano: subir su peso
        if k >= 4:
            Nn, omn = construir_N(inst2, om2, ae + rng.randint(1, 30) + max(a_sig[1:-1]), b_pesos)
            tot_neg += 1
            neg += (not lema4(Nn, omn))
    print('AE1: instancias N (e privado, el mas liviano, anfitriones <= a(e)) con pila de N2 hallada:', tot,
          '(sorteos sin pila hallada para N2:', skip, ')')
    print('AE1: pilas de N armadas con AE que pasan el Lema 4 directo:', ok, 'de', tot, '; fallas', tot - ok)
    print('AE1 negativo (e mas pesado que los demas): fallan', neg, 'de', tot_neg)
    for e in ej1:
        print('  FALLA AE1', e)


if __name__ == '__main__':
    main()
