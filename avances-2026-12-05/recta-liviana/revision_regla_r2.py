# Revision de regla_INFORME.md: regla R2 (1 y 3), implementada solo desde el texto del informe.
# Programa propio. No lee ni importa ningun programa del autor.
# Uso:
#   python3 revision_regla_r2.py sistematico K VECES SEMILLA   # todas las configuraciones rotuladas de k, VECES vectores de pesos cada una
#   python3 revision_regla_r2.py azar K N SEMILLA              # configuraciones al azar con etiquetas permutadas y desempates al azar
#   python3 revision_regla_r2.py negativo SEMILLA              # controles negativos
import random
import sys
import itertools
from collections import defaultdict
from revision_regla_lib import nueva, lema4, lema4_transicion, composiciones, grupos_azar

# ---------------------------------------------------------------- la regla, desde el texto

def sigma_de(k, aw, r1, azar=None):
    """sigma = (r_1, resto del mas pesado al mas liviano). Empates: por indice (o por clave azar)."""
    resto = [i for i in range(k) if i != r1]
    if azar is None:
        resto.sort(key=lambda i: (-aw[i], i))
    else:
        resto.sort(key=lambda i: (-aw[i], azar[i]))
    return [r1] + resto


def instancia(cfg, aw, sig):
    """cfg: dict grupos (lista de listas de pares de etiquetas 0..k-1), pg (pesos de grupo, 0=virtual), libres.
    Devuelve la instancia con los puntos renombrados por su posicion 1..k en sigma."""
    k = len(aw)
    pos = {lab: p + 1 for p, lab in enumerate(sig)}
    grupos = [[tuple(sorted((pos[i], pos[j]))) for (i, j) in g] for g in cfg['grupos']]
    return nueva(k, [aw[l] for l in sig], grupos, cfg['pg'], cfg['libres'])


def representante(pares):
    """Par del lugar con la ficha que muere primero: menor t; entre esos, menor s."""
    return min(pares, key=lambda p: (p[1], p[0]))


def omega_regla(inst, regla):
    g = defaultdict(list)
    for p, u in inst['pp'].items():
        g[u].append(p)
    if regla == 'tmin':
        clave = lambda u: (lambda s, t: (-t, s))(*representante(g[u])[:2])
    elif regla == 'diag_tmin':
        clave = lambda u: (lambda s, t: (-(t - s), -t))(*representante(g[u]))
    elif regla == 'tmax':     # variante, solo para control negativo: representante = ficha que muere ultima
        clave = lambda u: (lambda s, t: (-t, s))(*max(g[u], key=lambda p: (p[1], p[0])))
    else:
        raise ValueError(regla)
    lugares = sorted(range(inst['P']), key=clave)
    assert len(set(clave(u) for u in range(inst['P']))) == inst['P'], 'empate de claves'
    libres = list(range(inst['P'], inst['n']))        # los libres van primero
    return libres + lugares


REGLAS = ('tmin', 'diag_tmin')


def probar(cfg, aw, r1_candidatos_por_rango, azar=None, reglas=REGLAS, nucleos=False):
    """Recorre los r_1 en orden de peso (rango 0 = el mas pesado) y devuelve el menor rango con construccion valida,
    o None. r1_candidatos_por_rango = cuantos rangos mirar."""
    k = len(aw)
    orden = sigma_de(k, aw, 0, azar)       # solo para listar los puntos por peso
    por_peso = sorted(range(k), key=lambda i: (-aw[i], i) if azar is None else (-aw[i], azar[i]))
    for rango, r1 in enumerate(por_peso[:r1_candidatos_por_rango]):
        sig = sigma_de(k, aw, r1, azar)
        inst = instancia(cfg, aw, sig)
        for rg in reglas:
            if lema4(inst, omega_regla(inst, rg), nucleos=nucleos):
                return rango, r1, rg
    return None


# ---------------------------------------------------------------- generadores

def pesos_R(k, rng):
    reg = rng.choice(['iguales', 'chicos', 'medios', 'anchos', 'casi', 'geom', 'dos'])
    if reg == 'iguales':
        v = [rng.randint(1, 20)] * k
    elif reg == 'chicos':
        v = [rng.randint(1, 3) for _ in range(k)]
    elif reg == 'medios':
        v = [rng.randint(1, 12) for _ in range(k)]
    elif reg == 'anchos':
        v = [rng.randint(1, 60) for _ in range(k)]
    elif reg == 'casi':
        b = rng.randint(10, 40)
        v = [b + rng.randint(0, 3) for _ in range(k)]
    elif reg == 'geom':
        v = [max(1, int(2 ** rng.uniform(0, 6))) for _ in range(k)]
    else:
        a, b = rng.randint(1, 30), rng.randint(1, 30)
        v = [rng.choice([a, b]) for _ in range(k)]
    return v, reg


def pesos_L(rng, cfg_host, cota, k_libres_min=0, sobre=False):
    """pesos de anfitriones <= cota (o hasta 3*cota si sobre=True) y libres arbitrarios."""
    hi = 3 * cota if sobre else cota
    pg = []
    for h in cfg_host:
        if not h:
            pg.append(0)
            continue
        m = rng.choice(['cota', 'cota', 'azar', 'uno', 'azar'])
        if sobre:
            pg.append(rng.randint(cota + 1, hi) if rng.random() < 0.6 else rng.randint(1, cota))
        elif m == 'cota':
            pg.append(cota)
        elif m == 'uno':
            pg.append(1)
        else:
            pg.append(rng.randint(1, cota))
    libres = [rng.choice([rng.randint(1, 3), rng.randint(1, 3 * cota), 10 * cota]) for _ in range(rng.randint(0, 2))]
    nh = sum(1 for x in pg if x > 0)
    while nh + len(libres) < 2:
        libres.append(rng.choice([1, cota, 5 * cota]))
    return pg, libres


def cfg_azar(k, rng):
    pf = rng.choice([0, 0.1, 0.25, 0.4, 0.6, 0.8])
    ph = rng.choice([0.2, 0.5, 0.8, 1.0])
    grupos, host = grupos_azar(k, rng, pf, ph)
    grupos = [[(s - 1, t - 1) for (s, t) in g] for g in grupos]
    return grupos, host


def enumerar_cfg(k):
    """Todas las configuraciones rotuladas de k puntos: partes de pares en emparejamientos (bloques de 1 o mas pares
    disjuntos) con lugares anfitrion o virtual. Solo bloques de <=2 pares si k<=5 (con k>=6 hay bloques de 3).
    Devuelve (grupos, host)."""
    edges = [(i, j) for i in range(k) for j in range(i + 1, k)]
    # bloques de 2 pares disjuntos (para k<=5 no caben 3)
    blocks = [(e, f) for e, f in itertools.combinations(edges, 2) if not (set(e) & set(f))]
    res = []

    def rec(i, usados, elegidos):
        if i == len(blocks):
            libres = [e for e in edges if e not in usados]
            for mask in range(1 << len(libres)):
                grupos = [list(b) for b in elegidos]
                host = [True] * len(elegidos)
                for b, e in enumerate(libres):
                    grupos.append([e])
                    host.append(bool(mask >> b & 1))
                res.append((grupos, host))
            return
        rec(i + 1, usados, elegidos)
        e, f = blocks[i]
        if e not in usados and f not in usados:
            rec(i + 1, usados | {e, f}, elegidos + [blocks[i]])

    rec(0, frozenset(), [])
    return res


# ---------------------------------------------------------------- modos

def modo_sistematico(k, veces, sem):
    rng = random.Random(sem)
    cfgs = enumerar_cfg(k)
    print('k =', k, 'configuraciones rotuladas:', len(cfgs), '; vectores de pesos por configuracion:', veces)
    INF = 99
    rangos = []            # (indice de configuracion, menor rango con exito o INF, regla)
    ejemplos = []
    cruz = 0
    tot = 0
    for ci, (grupos, host) in enumerate(cfgs):
        for _ in range(veces):
            v, reg = pesos_R(k, rng)
            aw = sorted(v, reverse=True)           # la etiqueta es el orden de la camara
            cota = min(aw)
            pg, libres = pesos_L(rng, host, cota)
            cfg = dict(grupos=grupos, pg=pg, libres=libres)
            tot += 1
            r = probar(cfg, aw, k)
            if r is None:
                rangos.append((ci, INF, None))
                ejemplos.append((k, aw, grupos, host, pg, libres))
            else:
                rangos.append((ci, r[0], r[2]))
            if tot % 37 == 0:   # control cruzado de motores sobre la misma decision
                cruz += (probar(cfg, aw, k, nucleos=True) != r)
    print('instancias:', tot)
    print('R2 con r_1 cualquiera: sin construccion valida en', sum(1 for _, r, _ in rangos if r == INF))
    for j in (1, 2, 3, 4):
        malas = [(ci, r) for ci, r, _ in rangos if r >= j]
        print('R2 con r_1 entre los %d mas pesados: sin construccion valida en %d instancias (%d configuraciones de %d)' % (
            j, len(malas), len(set(ci for ci, _ in malas)), len(cfgs)))
    por_rango = defaultdict(int)
    for _, r, rg in rangos:
        por_rango[r] += 1
    print('menor rango de r_1 con construccion valida (0 = el mas pesado, 99 = ninguno):', dict(sorted(por_rango.items())))
    por_regla = defaultdict(int)
    for _, r, rg in rangos:
        por_regla[rg] += 1
    print('regla de la primera construccion valida (en orden de rango, tmin antes que diag_tmin):', dict(por_regla))
    print('control cruzado cortes vs nucleos (decisiones distintas):', cruz)
    for e in ejemplos[:3]:
        print('  EJEMPLO FALLA', e)


def modo_azar(k, N, sem):
    rng = random.Random(sem)
    tot = 0
    fallan_cualquiera = fallan_top4 = fallan_r1max = 0
    cruz = 0
    ej = []
    for _ in range(N):
        grupos, host = cfg_azar(k, rng)
        v, reg = pesos_R(k, rng)
        aw = list(v)
        cota = min(aw)
        pg, libres = pesos_L(rng, host, cota)
        cfg = dict(grupos=grupos, pg=pg, libres=libres)
        azar = [rng.random() for _ in range(k)] if rng.random() < 0.5 else None
        tot += 1
        r = probar(cfg, aw, k, azar)
        if r is None:
            fallan_cualquiera += 1
            ej.append((k, aw, grupos, host, pg, libres))
        elif r[0] >= 4:
            fallan_top4 += 1
        if r is None or r[0] >= 1:
            fallan_r1max += 1
        if tot % 41 == 0:
            cruz += (probar(cfg, aw, k, azar, nucleos=True) != r)
    print('k=%d instancias=%d (etiquetas permutadas, desempates al azar en la mitad)' % (k, tot))
    print('  falla R2 con r_1 cualquiera:', fallan_cualquiera)
    print('  falla R2 con r_1 entre los 4 mas pesados:', fallan_cualquiera + fallan_top4)
    print('  falla con r_1 = el mas pesado:', fallan_r1max)
    print('  cruce cortes/nucleos, discrepancias:', cruz)
    for e in ej[:2]:
        print('  EJEMPLO', e)


def modo_denso(k, N, sem):
    """Control negativo con patrones densos (muchas fusiones) y pesos casi iguales, con la hipotesis."""
    rng = random.Random(sem)
    tot = f_any = f_top4 = f_r1 = 0
    for _ in range(N):
        grupos, host = grupos_azar(k, rng, rng.choice([0.6, 0.9, 0.97]), rng.choice([0.5, 1.0]))
        grupos = [[(s - 1, t - 1) for (s, t) in g] for g in grupos]
        reg = tot % 4
        if reg == 0:
            v = [rng.randint(1, 9) for _ in range(k)]
        elif reg == 1:
            v = [rng.randint(1, 40) for _ in range(k)]
        elif reg == 2:
            v = [20 + rng.randint(0, 3) for _ in range(k)]
        else:
            v = [rng.choice([3, 7, 30]) for _ in range(k)]
        cota = min(v)
        pg, libres = pesos_L(rng, host, cota)
        cfg = dict(grupos=grupos, pg=pg, libres=libres)
        tot += 1
        r = probar(cfg, v, k)
        f_any += (r is None)
        f_top4 += (r is None or r[0] >= 4)
        f_r1 += (r is None or r[0] >= 1)
    print('DENSO k=%d: instancias %d; sin construccion con r_1 cualquiera: %d (%.1f%%); con r_1 en los 4 mas pesados: %d (%.1f%%); con r_1 el mas pesado: %d' % (
        k, tot, f_any, 100.0 * f_any / tot, f_top4, 100.0 * f_top4 / tot, f_r1))


def modo_negativo(sem):
    rng = random.Random(sem)
    # N1: fuera de la hipotesis, k=5: anfitriones hasta 3*cota
    for k, sobre, etiqueta in ((5, True, 'k=5, anfitriones hasta 3x el punto mas liviano de R (fuera de hipotesis)'),
                               (4, True, 'k=4, anfitriones hasta 3x (fuera de hipotesis)')):
        tot = f = 0
        for _ in range(4000):
            grupos, host = cfg_azar(k, rng)
            v, reg = pesos_R(k, rng)
            cota = min(v)
            pg, libres = pesos_L(rng, host, cota, sobre=sobre)
            cfg = dict(grupos=grupos, pg=pg, libres=libres)
            tot += 1
            f += (probar(cfg, v, k) is None)
        print('N1', etiqueta, ': instancias', tot, 'sin construccion de R2:', f)
    # N2: con la hipotesis, k=6,7 (el informe dice que a veces falla)
    for k in (6, 7):
        tot = f = f4 = 0
        for _ in range(1500):
            grupos, host = cfg_azar(k, rng)
            v, reg = pesos_R(k, rng)
            cota = min(v)
            pg, libres = pesos_L(rng, host, cota)
            cfg = dict(grupos=grupos, pg=pg, libres=libres)
            tot += 1
            r = probar(cfg, v, k)
            f += (r is None)
            f4 += (r is None or r[0] >= 4)
        print('N2 con la hipotesis, k=%d: instancias %d, sin construccion (r_1 cualquiera) %d, (r_1 en los 4 mas pesados) %d' % (k, tot, f, f4))
    # N3: regla saboteada
    for rg_sab in (('tmax',), ('tmin_alreves',), ('azar',)):
        tot = f = 0
        for _ in range(2000):
            k = 5
            grupos, host = cfg_azar(k, rng)
            v, reg = pesos_R(k, rng)
            cota = min(v)
            pg, libres = pesos_L(rng, host, cota)
            cfg = dict(grupos=grupos, pg=pg, libres=libres)
            tot += 1
            ok = False
            for r1 in range(k):
                sig = sigma_de(k, v, r1)
                inst = instancia(cfg, v, sig)
                if rg_sab[0] == 'tmax':
                    om = omega_regla(inst, 'tmax')
                elif rg_sab[0] == 'tmin_alreves':
                    om = list(reversed(omega_regla(inst, 'tmin')))
                else:
                    om = list(range(inst['n']))
                    rng.shuffle(om)
                if lema4(inst, om):
                    ok = True
                    break
            f += (not ok)
        print('N3 regla saboteada', rg_sab[0], ': k=5, instancias', tot, 'sin construccion valida (r_1 cualquiera)', f)
    # N4: r_1 siempre el mas pesado
    tot = f = 0
    for _ in range(4000):
        k = 5
        grupos, host = cfg_azar(k, rng)
        v, reg = pesos_R(k, rng)
        cota = min(v)
        pg, libres = pesos_L(rng, host, cota)
        cfg = dict(grupos=grupos, pg=pg, libres=libres)
        tot += 1
        f += (probar(cfg, v, 1) is None)
    print('N4 r_1 fijo = el mas pesado, k=5: instancias', tot, 'sin construccion', f)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'sistematico':
        modo_sistematico(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'azar':
        modo_azar(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'denso':
        modo_denso(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif modo == 'negativo':
        modo_negativo(int(sys.argv[2]))
