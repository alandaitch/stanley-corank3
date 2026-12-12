# Teorema U1 y U1+ (prueba_HI2_INFORME.md §3).
# U1: si en cada sitio termina a lo sumo un tramo de los conjuntos de la familia, la familia se dispara.
# U1+: si los finales de tramo se pueden correr a la derecha (sin juntar tramos de un mismo conjunto) hasta quedar
#      todos distintos, la familia se dispara. Es un problema de asignacion de intervalos a puntos (Hall).
# Este programa: (1) controla U1 y U1+ contra la busqueda completa reducido(); (2) controla la realizacion explicita
# de la prueba de U1 (induccion que borra el sitio 1) construyendo la secuencia y validandola paso a paso;
# (3) mide cuanto cubren U1 y U1+ en patrones de grado fusionado <= 2.
# Uso: python3 prueba_HI2_u1.py SEGUNDOS SEMILLA
import sys, random, time, itertools
from prueba_HI2_lib import *

def tramos(S):
    S = sorted(S); out = []; i = 0
    while i < len(S):
        j = i
        while j + 1 < len(S) and S[j + 1] == S[j] + 1: j += 1
        out.append((S[i], S[j])); i = j + 1
    return out

def cumple_U1(k, Ss):
    fin = {}
    for S in Ss:
        for p, q in tramos(S):
            fin[q] = fin.get(q, 0) + 1
            if fin[q] > 1: return False
    return True

def intervalos_U1mas(k, Ss):
    iv = []
    for S in Ss:
        tr = tramos(S)
        for i, (p, q) in enumerate(tr):
            lim = (tr[i + 1][0] - 2) if i + 1 < len(tr) else (k - 1)
            iv.append((q, lim))
    return iv

def asignar(iv):
    """Asignacion de puntos distintos a intervalos [a, b] (primero el que vence antes). Devuelve lista o None."""
    import heapq
    # barrido por puntos: en cada punto x, asignar x al intervalo disponible de menor fin
    out = [None] * len(iv)
    if not iv: return []
    por_ini = {}
    for i, (a, b) in enumerate(iv):
        if a > b: return None
        por_ini.setdefault(a, []).append(i)
    heap = []
    for x in range(min(a for a, b in iv), max(b for a, b in iv) + 1):
        for i in por_ini.get(x, []): heapq.heappush(heap, (iv[i][1], i))
        if heap and heap[0][0] < x: return None
        if heap:
            b, i = heapq.heappop(heap); out[i] = x
    if heap or any(o is None for o in out): return None
    return out

def cumple_U1mas(k, Ss):
    return asignar(intervalos_U1mas(k, Ss)) is not None

def extender(k, Ss):
    """Familia extendida de U1+: cada final de tramo corrido a su punto asignado."""
    iv = intervalos_U1mas(k, Ss); a = asignar(iv)
    if a is None: return None
    out = []; idx = 0
    for S in Ss:
        T = set(S)
        for p, q in tramos(S):
            for x in range(q + 1, a[idx] + 1): T.add(x)
            idx += 1
        out.append(sorted(T))
    return out

# --- realizacion explicita de la prueba de U1: secuencia de alturas, validada paso a paso ---
def secuencia_U1(n, Ss):
    """Familia en sitios 1..n que cumple U1. Devuelve lista de eventos ('libre', s) o ('fuego', i) cuya
    ejecucion desde alturas 0 es legal y dispara todo. Sigue la induccion que borra el sitio 1."""
    if not Ss: return []
    # familia vieja: quitar el 1 y correr
    viejos = []; mapa = []
    for i, S in enumerate(Ss):
        T = [s - 1 for s in S if s != 1]
        if T: viejos.append(T); mapa.append(i)
    sub = secuencia_U1(n - 1, viejos)
    productores = [i for i, S in enumerate(Ss) if 1 in S and 2 not in S]
    assert len(productores) <= 1
    puros = [i for i in productores if Ss[i] == [1]]   # productor sin parte vieja
    delta = 0; out = []
    def consumir():
        nonlocal delta
        if delta == 0: out.append(("libre", 1)); delta = 1
        delta = 0
    for ev in sub:
        if ev[0] == "libre":
            s = ev[1]
            if s == 1: consumir()
            out.append(("libre", s + 1))
        else:
            i = mapa[ev[1]]; S = Ss[i]
            if 1 not in S:
                if 2 in S: consumir()
            elif 2 not in S:  # productor
                assert delta == 0; delta = 1
            out.append(("fuego", i))
    for i in puros:
        assert delta == 0; out.append(("fuego", i)); delta = 1
    return out

def ejecutar(n, Ss, evs):
    k = n + 1; h = [0] * (k + 2); hechos = set()
    for ev in evs:
        if ev[0] == "libre": h[ev[1]] += 1
        else:
            i = ev[1]
            if i in hechos: return False
            hechos.add(i)
            for s in Ss[i]: h[s] += 1
        if not es_escalera(h, k): return False
    return hechos == set(range(len(Ss)))

def familia(k, rng, maxlen=4):
    return [sorted(rng.sample(range(1, k), rng.randint(1, min(k - 1, maxlen)))) for _ in range(rng.randint(1, 2 * k))]

if __name__ == "__main__":
    seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    c = {"u1": 0, "u1_falla": 0, "u1_seq_ok": 0, "u1mas": 0, "u1mas_falla": 0, "ext_falla": 0}
    while time.time() - t0 < seg / 2:
        k = rng.choice([3, 4, 5, 6, 7, 8, 9]); Ss = familia(k, rng)
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        if any(f[s] > k - s for s in range(1, k)): continue
        if cumple_U1(k, Ss):
            c["u1"] += 1
            if reducido(k, Ss) is None: c["u1_falla"] += 1; print("FALLA U1", k, Ss)
            if ejecutar(k - 1, Ss, secuencia_U1(k - 1, Ss)): c["u1_seq_ok"] += 1
            else: print("SECUENCIA U1 MAL", k, Ss)
        if cumple_U1mas(k, Ss):
            c["u1mas"] += 1
            E = extender(k, Ss)
            if not cumple_U1(k, E): c["ext_falla"] += 1; print("EXTENSION NO CUMPLE U1", k, Ss, E)
            if reducido(k, Ss) is None: c["u1mas_falla"] += 1; print("FALLA U1+", k, Ss)
    print("familias puras:", c, flush=True)
    # cobertura en patrones de grado fusionado <= 2 y en patrones libres
    for nombre, gen in (("grado fusionado <= 2", lambda k: patron_grado(k, 2, rng)), ("libres, bloques <= 3", lambda k: patron_libre(k, rng, 0.8, 3))):
        tot = cu1 = cu1m = val = 0
        t1 = time.time()
        while time.time() - t1 < seg / 4:
            k = rng.choice([6, 7, 8, 9, 10, 12]); bl = gen(k); sigma = rng.sample(range(k), k)
            Ss = fusionados(k, bl, sigma); tot += 1
            a = cumple_U1(k, Ss); b = cumple_U1mas(k, Ss); cu1 += a; cu1m += b
            if b: assert completo(k, bl, sigma)
        print("%s: casos (patron, sigma al azar) %d; cumplen U1 %d; cumplen U1+ %d" % (nombre, tot, cu1, cu1m), flush=True)
    print("(%.0f s)" % (time.time() - t0))
