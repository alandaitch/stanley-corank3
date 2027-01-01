# Verifica con MI formula del Lema 4 y MI geometria (z3) TODOS los certificados de los paquetes: camara + hipotesis => alguna region.
# Uso: python3 revision_liviana_certs_todos.py I N     (certificados con indice = I mod N)
import sys, os, json, random, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_liviana_certs as C
if __name__ == "__main__":
    I, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(I)
    todos = list(C.leer(["certs_liviano_gp.jsonl.gz", "certs_liviano_rl.jsonl.gz"], "ultimo")); vistos = set(); unicos = []
    for c in todos:
        clave = (c["tipo"], json.dumps(c["conf"]), c["orden"])
        if clave in vistos: continue
        vistos.add(clave); unicos.append(c)
    unicos += list(C.leer(["certs_segundo_chicos.jsonl.gz"], "segundo"))
    mia = [c for i, c in enumerate(unicos) if i % N == I]
    t0 = time.time(); res = collections.Counter(); malos = []
    for j in range(0, len(mia), 50):
        r, m, _ = C.parteB(mia[j:j + 50]); res.update(r); malos += m
        tot, fal, esc, escfal, _ = C.parteA(mia[j:j + 50], rng, npuntos=3)
        if fal or escfal: malos.append(("parteA", fal, escfal))
        print("avance %d de %d; no unsat %d; %.0f s" % (j + 50, len(mia), len(malos), time.time() - t0), flush=True)
    print("FIN parte %d de %d: certificados %d; z3: %s; no unsat o fallas %d %s; %.0f s" % (I, N, len(mia), dict(sorted(res.items())), len(malos), malos[:5], time.time() - t0))
