"""Tarea 5: muestra al azar de (N, a) con masa n (10 u 11), sesgada a geometrias densas."""
import json, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, load_cat
from buscar import climb
HERE = os.path.dirname(os.path.abspath(__file__))
n, K, seg, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
random.seed(seed)
f = open(os.path.join(HERE, "muestra_%d.jsonl" % n), "w")
hall = 0
for k in range(K):
    m = random.choice([7, 8, 9, 9, 10]) if n >= 10 else 7
    m = min(m, n)
    cat = load_cat(m)
    cat = sorted(cat, key=lambda b: -sum(len(x) * (len(x) - 1) for x in b))[:max(3, len(cat) // 10)]
    big = random.choice(cat)
    w = [1] * m
    for _ in range(n - m):
        w[random.randrange(m)] += 1
    h = hvec(m, big, w)
    t0 = time.time()
    arr, ev = climb(h, n, seg, seed=k, G=8)
    hall += arr is not None
    r = {"m": m, "big": big, "w": w, "h": h, "arreglo": arr, "evaluados": ev, "segundos": round(time.time() - t0, 1)}
    f.write(json.dumps(r) + "\n"); f.flush()
print("n", n, "objetivos", K, "hallados", hall)
