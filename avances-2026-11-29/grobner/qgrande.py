"""Configuraciones enteras chicas (sobre Q, mod 32003), m = 9 y 10, pesos 1. Salida Qgrande_K.jsonl."""
import json, random, sys, time
from grob import Campo, matroide, normal
from medir import analizar
F = Campo(32003); rng = random.Random(int(sys.argv[1])); T0 = time.time()
tipo = sys.argv[2] if len(sys.argv) > 2 else "K"
for m in (9, 10, 9, 10, 9, 10):
    if time.time() - T0 > 140: break
    while True:
        vecs = list({normal(F, tuple(x % 32003 for x in (rng.randint(-2, 2) for _ in range(3)))) for _ in range(60)} - {None})
        rng.shuffle(vecs); vecs = vecs[:m]
        if len(vecs) == m: break
    reg = analizar(F, vecs, [1] * m, tipo, rng, "Qgrande_m%d_w1" % m, max_lin=20, n_azar=4)
    reg["vecs"] = [list(v) for v in vecs]
    open("Qgrande_%s.jsonl" % tipo, "a").write(json.dumps(reg) + "\n")
    print(reg["nombre"], reg["n"], reg["hil_ok"], sum(1 for x in reg["marcos"] if x[2]), len(reg["marcos"]), sorted(len(L) for L in reg["big"]), flush=True)
