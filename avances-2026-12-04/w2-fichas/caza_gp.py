# Caza de contraejemplos a la Conjetura GP: instancias sin certificado CW y sin pila (P1), con busqueda terminada.
# Modos:
#   python3 caza_gp.py regimen NOMBRE CANTIDAD SEMILLA [TOPE_SEG]   corre un regimen y agrega al log
#   python3 caza_gp.py reintento TOPE_SEG                           repite con tope largo las instancias con tope del log
#   python3 caza_gp.py cordura SEMILLA                              controla 50 instancias chicas con los verificadores
#   python3 caza_gp.py resumen                                      agrega la linea TOTAL al log
# Regimenes: a4 a5 a6 (k=4,5,6), b5 b10 b20 (R todos iguales, k=4,5,6), c8 c15 (casi iguales), d4 d5 d6, e, f4 f5 f6
import random, sys, os, itertools, time, signal, json, re
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cadenas_w as CW
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import full_check_3axis, check_1axis
from gp5_4_ag_buscar import search

LOG = os.path.join(AQUI, "caza_gp.log")
class Tope(Exception): pass
def _al(sig, frm): raise Tope()

def log(s):
    with open(LOG, "a") as f: f.write(s + "\n")

def config_sin_fantasmas(rng, k):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares)
    pos = []; usados = set()
    for pr in pares:
        if pr in usados: continue
        grupo = [pr]; usados.add(pr)
        if rng.random() < 0.45:
            tam = rng.choice([2, 2, 3])
            for q in pares:
                if len(grupo) >= tam: break
                if q in usados: continue
                if all(not (set(q) & set(g)) for g in grupo): grupo.append(q); usados.add(q)
        pos.append(grupo)
    return pos

FANO = [[(0,1),(2,3)], [(0,2),(1,3)], [(0,3),(1,2)], [(0,4)], [(1,4)], [(2,4)], [(3,4)]]

def generar(reg, rng):
    """Devuelve (k, posiciones, nlibres, pesos_en_orden_R, pesos_en_orden_L) o None si hay que repetir."""
    t = reg[0]; k = int(reg[1:]) if reg[1:].isdigit() and t in "adf" else None
    if t == "a":
        pos = config_al_azar(rng, k); nl = rng.randint(0, 2)
        wR = [rng.randint(1, 20) for _ in range(k)]
    elif t == "b":
        w = int(reg[1:]); k = rng.choice([4, 5, 6]); pos = config_al_azar(rng, k); nl = rng.randint(0, 2)
        wR = [w] * k
    elif t == "c":
        w = int(reg[1:]); k = 5; pos = config_al_azar(rng, k); nl = rng.randint(0, 2)
        wR = [w, w, w + 1, w + 1, w + 2]; rng.shuffle(wR)
    elif t == "d":
        pos = config_sin_fantasmas(rng, k); nl = 0; wR = [rng.randint(1, 20) for _ in range(k)]
    elif t == "e":
        k = 5; pos = FANO; nl = 0; wR = [rng.randint(1, 12) for _ in range(k)]
    elif t == "f":
        pos = config_al_azar(rng, k); nl = rng.randint(0, 2); wR = [rng.randint(1, 20) for _ in range(k)]
    else: raise SystemExit("regimen desconocido")
    nL = len(pos) + nl
    if nL < 3: return None
    wL = [1] * nL
    if t == "d": wL = [rng.randint(2, 3) for _ in range(nL)]
    elif t == "e": wL = [rng.randint(2, 6) for _ in range(nL)]
    elif t == "f":
        n = rng.randint(3, min(7, nL)); idx = rng.sample(range(nL), n)
        bajo = [rng.random() < 0.5 for _ in idx]
        if all(bajo): bajo[0] = False
        if not any(bajo): bajo[0] = True
        for i, b in zip(idx, bajo): wL[i] = rng.randint(2, 4) if b else rng.randint(10, 60)
    else:
        n = rng.randint(3, min(7, nL)); idx = rng.sample(range(nL), n)
        for i in idx: wL[i] = rng.randint(2, 4)
    return k, pos, nl, wR, wL

def armar(k, pos, nl, wR, wL):
    g = GeoGen(k, pos, nl)
    a = {r: w for r, w in zip(g.R, wR)}
    for u, w in zip(g.L, wL): a[u] = w
    return g, a

def decidir(g, a, tope_cw, tope_p1):
    """Devuelve (clase, certificado). clase en CW, P1, sin_P1, tope."""
    try:
        signal.alarm(tope_cw); c = CW.certificado_cw(g, a); signal.alarm(0)
    except Tope:
        c = None
    if c is not None: return "CW", c
    try:
        signal.alarm(tope_p1); r = search(g, a); signal.alarm(0)
    except Tope:
        return "tope", None
    return ("P1", r) if r else ("sin_P1", None)

def rp_aplica(g, a):
    aR = sum(a[r] for r in g.R); mx = max(a[r] for r in g.R)
    libres = [u for u in g.L if u[0] == "f"]
    return sum(1 for u in g.L if u not in libres and a[u] < aR - mx) <= 1

def regimen(reg, cnt, seed, tope):
    rng = random.Random(seed); res = {"CW": 0, "P1": 0, "sin_P1": 0, "tope": 0}; hechas = 0; t0 = time.time(); rp_tope = 0
    tcw = 1 if (reg[0] == 'd' and reg[1:] in ('5', '6')) else 5   # tope de CW: si se corta, se sigue con la busqueda de pila
    while hechas < cnt:
        d = generar(reg, rng)
        if d is None: continue
        k, pos, nl, wR, wL = d
        g, a = armar(*d); hechas += 1
        cl, _ = decidir(g, a, tcw, tope)
        res[cl] += 1
        if cl in ("sin_P1", "tope"):
            rp = rp_aplica(g, a); rp_tope += (cl == "tope" and rp)
            log("INST %s %s %s" % (reg, cl, json.dumps({"k": k, "pos": pos, "nl": nl, "wR": wR, "wL": wL, "semilla": seed, "RP_aplica": rp})))
    log("REGIMEN %s semilla %d: total %d, CW %d, P1 %d, sin_P1 %d, tope %d (tope P1 %d s, tope CW %d s; de los tope, %d con Teorema RP aplicable) [%.0f s]"
        % (reg, seed, hechas, res["CW"], res["P1"], res["sin_P1"], res["tope"], tope, tcw, rp_tope, time.time() - t0))

def reintento(tope):
    lineas = [l for l in open(LOG) if l.startswith("INST ") and l.split()[2] == "tope"]
    for l in lineas:
        _, reg, _, js = l.rstrip("\n").split(" ", 3); d = json.loads(js)
        g, a = armar(d["k"], d["pos"], d["nl"], d["wR"], d["wL"]); t0 = time.time()
        cl, _ = decidir(g, a, 60, tope)
        log("REINTENTO %s %s [%.0f s] %s" % (reg, cl, time.time() - t0, js))

def cordura(seed):
    rng = random.Random(seed); ok_cw = ok_p1 = malos = n = 0; regs = ["a4", "a5", "b5", "c8", "d4", "e", "f4", "a6"]
    while n < 50:
        d = generar(rng.choice(regs), rng)
        if d is None: continue
        g, a = armar(*d)
        if sum(a.values()) > 56: continue
        n += 1
        c = CW.certificado_cw(g, a)
        if c is not None:
            ok, msg = full_check_3axis(g, a, CW.etapas(g, a, c))
            ok_cw += ok; malos += (not ok)
            if not ok: log("CORDURA MALO CW %s" % msg)
            continue
        signal.alarm(60)
        try: r = search(g, a)
        except Tope: signal.alarm(0); continue
        signal.alarm(0)
        if r:
            ok, msg = check_1axis(g, a, r[0][1]); ok_p1 += ok; malos += (not ok)
            if not ok: log("CORDURA MALO P1 %s" % msg)
    log("CORDURA semilla %d: 50 instancias con masa <= 56; CW verificados %d; pilas P1 verificadas %d; malos %d" % (seed, ok_cw, ok_p1, malos))

def resumen():
    tot = {"CW": 0, "P1": 0, "sin_P1": 0, "tope": 0, "total": 0}
    for l in open(LOG):
        m = re.match(r"REGIMEN (\S+) semilla \d+: total (\d+), CW (\d+), P1 (\d+), sin_P1 (\d+), tope (\d+)", l)
        if m:
            for key, v in zip(["total", "CW", "P1", "sin_P1", "tope"], m.groups()[1:]): tot[key] += int(v)
    # los reintentos resueltos pasan de tope a P1/sin_P1/CW
    tope_final = tot["tope"]
    for l in open(LOG):
        m = re.match(r"REINTENTO \S+ (\S+) ", l)
        if m and m.group(1) != "tope":
            tope_final -= 1; tot[m.group(1)] += 1; tot["tope"] -= 1
    log("TOTAL instancias %d; CW %d; P1 %d; sin_P1 %d; tope_final %d" % (tot["total"], tot["CW"], tot["P1"], tot["sin_P1"], tope_final))

if __name__ == "__main__":
    signal.signal(signal.SIGALRM, _al)
    m = sys.argv[1]
    if m == "regimen": regimen(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 60)
    elif m == "reintento": reintento(int(sys.argv[2]))
    elif m == "cordura": cordura(int(sys.argv[2]))
    elif m == "resumen": resumen()
