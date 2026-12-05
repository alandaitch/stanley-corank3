# Repite la prueba exacta (regla_exacta.py) solo en las camaras que una corrida anterior no cubrio, con otra lista de reglas.
# Es valido porque agregar construcciones solo achica el conjunto de pesos sin cubrir: si la lista nueva contiene a la vieja,
# una camara 'unsat' con la vieja sigue 'unsat'.
# Uso: python3 regla_exacta_resto.py ANTERIOR.jsonl REGLAS K SALIDA.jsonl [R1] [TOPE_SEG]
import sys, os, json, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import regla_exacta as RX
if __name__ == "__main__":
    ant, reglas, K, sal = sys.argv[1], sys.argv[2].split(","), int(sys.argv[3]), sys.argv[4]
    r1modo = sys.argv[5] if len(sys.argv) > 5 else "todos"; tope = int(sys.argv[6]) if len(sys.argv) > 6 else 120
    t0 = time.time(); cuenta = {}; n = 0
    with open(sal, "w") as fh:
        for l in open(ant):
            d = json.loads(l)
            if d["estado"] == "unsat": continue
            M, S = d["conf"]; pos = [[e[0], e[1]] for e in M] + [[l_] for l_ in S]; nfree = max(0, 2 - len(pos))
            est, nc, pt = RX.camara(K, pos, nfree, d["orden"], reglas, r1modo, tope)
            cuenta[est] = cuenta.get(est, 0) + 1; n += 1
            fh.write(json.dumps({"ci": d["ci"], "orden": d["orden"], "estado": est, "n": nc, "punto": pt, "conf": d["conf"]}) + "\n")
    print("resto de %s con reglas %s, r1 %s: camaras %d; %s (%.0f s)" % (os.path.basename(ant), ",".join(reglas), r1modo, n, cuenta, time.time() - t0), flush=True)
