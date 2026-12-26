# Control directo del enunciado con geometrias y pesos al azar. Programa propio: no usa programas ni certificados del autor.
# Uso: python3 revision_liviana_azar.py MODO N SEMILLA
#   MODO rl5   : |R| de 1 a 5, anfitriones <= el punto mas liviano de R (hipotesis de RL5)
#   MODO rl4p  : |R| de 1 a 4 (cualquier tipo) o |R| = 5 de tipo c4 o c5; anfitriones <= segundo punto mas pesado de R (RL4+)
#   MODO libre : control extra: |R| <= 4 SIN hipotesis (anfitriones hasta 3 veces el mas pesado)
#   MODO ter   : control extra: gp5/c3a/c3b con anfitriones <= tercer punto mas pesado de R (la nota lo deja pendiente: TER)
#   MODO neg   : control negativo: gp5/c3a/c3b con anfitriones <= segundo mas pesado (el teorema NO lo afirma; deberian aparecer casos sin pila)
# Para cada caso: busqueda COMPLETA (todos los sigma, todos los omega) en C++; toda pila hallada se vuelve a controlar en Python con el Lema 4 directo.
import random, sys, collections, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_lib as B

DURO = False
def geo_azar(tipo, rng):
    rR = B.rectas_R(tipo); l_ = list(rR); rng.shuffle(l_); ph = rng.choice([0.0, 0.3, 0.6, 1.0, 1.0]); pf = rng.choice([0.0, 0.3, 0.7, 1.0])
    if DURO: ph = rng.choice([0.8, 1.0, 1.0]); pf = rng.choice([0.7, 1.0, 1.0])
    grupos = []; asign = set()
    for l in l_:
        if l in asign: continue
        asign.add(l)
        if rng.random() < ph:
            par = [m for m in l_ if m not in asign and not set(m) & set(l)]
            if par and rng.random() < pf:
                m = rng.choice(par); asign.add(m); grupos.append([l, m])
            else: grupos.append([l])
    nf = rng.choices([0, 1, 2, 3], [40, 25, 20, 15])[0]; nf = max(nf, 2 - len(grupos))
    return B.Geo(tipo, grupos, nf), len(grupos)

def pesos_R(k, rng):
    e = rng.randint(1, 11)
    if DURO:
        e = rng.choice([2, 3, 3, 4, 4, 5, 8, 9, 10, 11, 11, 12])
        if e == 12: b = rng.randint(2, 20); return [b * rng.randint(1, 3) + rng.randint(0, 2) for _ in range(k)]
    if e == 1: w = rng.choice([1, 2, 3, 5, 10]); return [w] * k
    if e == 2: return [rng.randint(1, 3) for _ in range(k)]
    if e == 3: return [rng.randint(1, 6) for _ in range(k)]
    if e == 4: return [rng.randint(1, 12) for _ in range(k)]
    if e == 5: return [rng.randint(1, 30) for _ in range(k)]
    if e == 6: return [rng.randint(1, 100) for _ in range(k)]
    if e == 7: return [rng.randint(1, 1000) for _ in range(k)]
    if e == 8: b = rng.randint(20, 100); return [b + rng.randint(0, 3) for _ in range(k)]
    if e == 9: m = rng.randint(1, 6); return [m * 2 ** rng.randint(0, 5) for _ in range(k)]
    if e == 10: m = rng.randint(2, 9); return [m * rng.randint(1, 5) for _ in range(k)]
    vals = [rng.randint(1, 40) for _ in range(rng.randint(2, 3))]; return [rng.choice(vals) for _ in range(k)]

def pesos_L(g, aR, cota, rng):
    esq = rng.randint(1, 5); out = []
    if DURO: esq = rng.choice([1, 1, 1, 3, 5, 2])
    for j in range(g.nL):
        if j < g.nh:
            if esq == 1: x = cota
            elif esq == 2: x = rng.randint(1, cota)
            elif esq == 3: x = rng.choice([cota, 1, rng.randint(1, cota)])
            elif esq == 4: x = max(1, cota - rng.randint(0, 1))
            else: x = rng.choice([cota, cota, rng.randint(max(1, cota // 2), cota)])
        else:
            x = rng.choice([1, cota, rng.randint(1, max(aR) * 2), rng.randint(1, 10 * sum(aR)), max(aR)])
        out.append(max(1, x))
    return out

def hosts_def(g):
    """anfitriones segun la definicion del enunciado: puntos de L sobre una recta con dos o mas puntos de R."""
    return sorted(set(q for l in g.lineas for q in l if q >= g.k and len(l & set(range(g.k))) >= 2))

def main():
    global DURO
    modo, N, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(semilla); DURO = len(sys.argv) > 4 and sys.argv[4] == "duro"
    t0 = time.time(); casos = []; meta = []
    while len(casos) < N:
        if modo == "rl5":
            tipo = rng.choice(["gp5", "gp5", "c3a", "c3a", "c3b", "c4", "c5", "gp4", "k1", "c4r4", "gp3", "c3", "gp2", "r1", "gp5", "c3a"])
        elif modo == "rl4p":
            tipo = rng.choice(["gp4", "k1", "c4r4", "gp3", "c3", "gp2", "r1", "gp4", "k1", "c4", "c5", "gp4"])
        elif modo == "libre": tipo = rng.choice(["gp2", "gp3", "c3", "gp4", "k1", "c4r4"])
        elif modo == "ter": tipo = rng.choice(["gp5", "gp5", "c3a", "c3b"])
        else: tipo = rng.choice(["gp5", "c3a", "c3b"])
        g, nh = geo_azar(tipo, rng); k = g.k
        if k == 5 and modo != "neg" and rng.random() < 0.0: continue
        aR = pesos_R(k, rng); srt = sorted(aR, reverse=True)
        cota = (3 * srt[0] if modo == "libre" else srt[-1]) if modo in ("rl5", "libre") else (srt[2] if modo == "ter" else srt[min(1, k - 1)])
        aL = pesos_L(g, aR, cota, rng); a = aR + aL
        hs = hosts_def(g); assert hs == g.hosts
        # control de la hipotesis desde la definicion
        assert all(a[u] <= cota for u in hs)
        casos.append((g, a)); meta.append((tipo, nh))
    res = B.correr(casos)
    est = collections.Counter(); por = collections.Counter(); sin = []; malos = 0; fus = collections.Counter()
    for (g, a), (tipo, nh), (e, nod, sg, om) in zip(casos, meta, res):
        por[(tipo, e)] += 1; est[e] += 1
        if e == "FOUND":
            ok, _ = B.pila_anidada(g, sg, om, a)
            if not ok: malos += 1; print("PILA INVALIDA", tipo, a, sg, om)
        else: sin.append((tipo, a, [sorted(l) for l in g.rR], g.host_de, e))
    print("modo %s%s semilla %d: casos %d; con pila %d; SIN pila %d; truncados %d; pilas invalidas al controlar %d; %.0f s" % (modo, " (duro)" if DURO else "", semilla, N, est["FOUND"], est["NONE"], est["TRUNC"], malos, time.time() - t0))
    print("por tipo:", ", ".join("%s %s %d" % (t, e, v) for (t, e), v in sorted(por.items())))
    kk = collections.Counter(g.k for g, _ in casos); print("por |R|:", dict(sorted(kk.items())))
    for s in sin[:10]: print("SIN PILA:", s)
main()
