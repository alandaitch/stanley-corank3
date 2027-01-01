# Contraste con programación lineal entera (HiGHS) de la Proposición O.
# 1) Redecide las instancias que z3 dejó sin decidir en prop_o.jsonl.
# 2) Barre las instancias de la hipótesis hasta n*m <= 154, modelo M0 sin bordes (como en la nota).
# Uso: python3 prop_o_ilp.py TOPE_SEG SALIDA [prop_o.jsonl]
import sys, signal, time, json
from ilp_m0 import m0_ilp
TOPE = int(sys.argv[1]); OUT = sys.argv[2]
Z3F = sys.argv[3] if len(sys.argv) > 3 else None
signal.alarm(TOPE + 60)
t0 = time.time()
f = open(OUT, 'w')
res = {}
def run(n, m, C, V3, w, a, tl, tag):
    st, msg = m0_ilp(n, m, w, a, C, V3, borders=False, time_limit=tl)
    key = {0: 'factible', 2: 'infactible'}.get(st, 'otro:%d' % st)
    res[tag + ':' + key] = res.get(tag + ':' + key, 0) + 1
    f.write(json.dumps(dict(n=n, m=m, C=C, V3=V3, w=w, a=a, tag=tag, res=key)) + '\n'); f.flush()
    return key
if Z3F:
    seen = set()
    for line in open(Z3F):
        r = json.loads(line)
        if r['res'] in ('unsat', 'imposible'): continue
        k = (r['n'], r['m'], r['C'], r['V3'], r['w'], r['a'])
        if k in seen: continue
        seen.add(k)
        print('z3 sin decidir', k, '->', run(*k, tl=600, tag='redecidir'), flush=True)
inst = []
for n in (1, 3, 5, 7, 9, 11):
    for m in (1, 2, 4, 5, 7, 8, 10, 11, 13, 14):
        if n * m > 154: continue
        for C in range(0, n * m // 4 + 1):
            r = n * m - 4 * C
            if r % 3 == 0: inst.append((n, m, C, r // 3))
inst.sort(key=lambda t: t[0] * t[1])
for (n, m, C, V3) in inst:
    for (w, a) in [(7, 2), (4, 1)]:
        if time.time() - t0 > TOPE: break
        run(n, m, C, V3, w, a, tl=120, tag='barrido')
print(json.dumps(res), 'instancias', len(inst), 'segundos', round(time.time() - t0, 1))
