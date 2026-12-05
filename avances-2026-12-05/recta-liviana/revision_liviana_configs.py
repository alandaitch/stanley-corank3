# Barrido propio, por configuracion (una por orbita, enumeradas por mi cuenta), con pesos chicos ENUMERADOS completos.
# Para cada configuracion: todos los vectores de pesos de R en {1..M}^k y, para cada uno, todos los pesos de anfitriones en {1..cota}^nh
# (si son mas de TOPE combinaciones, se sortean TOPE). Puntos libres: peso al azar. Busqueda completa en C++; la pila se controla en Python.
# Uso: python3 revision_liviana_configs.py HIPOTESIS TIPO M TOPE SEMILLA     HIPOTESIS: rl5 | rl4p | ter (extra: tercer mas pesado; la nota lo deja pendiente)
import sys, os, itertools, random, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_lib as B
import revision_liviana_cobertura_lib as CL

def main():
    hip, tipo, M, TOPE, semilla = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); rng = random.Random(semilla)
    k = B.TIPOS[tipo][0]; G = CL.aut(tipo); vistos = set(); reps = []
    for c in CL.configs_etiquetadas(tipo):
        if c in vistos: continue
        vistos |= set(CL.actuar(c, pm) for pm in G); reps.append(c)
    t0 = time.time(); tot = 0; sin = []; est = collections.Counter(); lote = []
    def vaciar():
        nonlocal lote
        if not lote: return
        res = B.correr([(g, a) for g, a in lote])
        for (g, a), (e, nod, sg, om) in zip(lote, res):
            est[e] += 1
            if e == "FOUND":
                ok, _ = B.pila_anidada(g, sg, om, a)
                if not ok: sin.append(("PILA INVALIDA", tipo, a))
            else: sin.append((e, tipo, a, [sorted(l) for l in g.rR], g.host_de))
        lote = []
    for conf in reps:
        Mf, S = conf; grupos = [[l, m] for l, m in Mf] + [[l] for l in S]; nh = len(grupos); nf = max(0, 2 - nh); g = B.Geo(tipo, grupos, nf)
        for aR in itertools.product(range(1, M + 1), repeat=k):
            srt = sorted(aR, reverse=True); cota = srt[-1] if hip == "rl5" else (srt[2] if hip == "ter" else srt[min(1, k - 1)])
            if cota ** nh <= TOPE: H = itertools.product(range(1, cota + 1), repeat=nh)
            else: H = (tuple(rng.randint(1, cota) if rng.random() < 0.5 else cota for _ in range(nh)) for _ in range(TOPE))
            for h in H:
                a = list(aR) + list(h) + [rng.choice([1, 2, cota, 3 * M]) for _ in range(nf)]
                lote.append((g, a)); tot += 1
                if len(lote) >= 20000: vaciar()
    vaciar()
    print("hipotesis %s tipo %s M=%d: configuraciones %d; casos %d; con pila %d; SIN pila %d; truncados %d; %.0f s" % (hip, tipo, M, len(reps), tot, est["FOUND"], est["NONE"], est["TRUNC"], time.time() - t0))
    for s in sin[:10]: print("  ", s)
main()
