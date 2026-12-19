# Resume los registros de recorrido.py: perfiles, corridas, fallas y cruces con lib_seg.
# Cuenta también los perfiles distintos de los recorridos completos (cota y sin cota).
# Uso: python3 resumen.py   (desde revision_p_mas/)
import re, json, math, os, sys
from collections import Counter, defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
jobs = {
    'todo_n2': (2, 'cota', 'todo', 1), 'todo_n4_p0': (4, 'cota', 'todo', 50), 'todo_n4_p1': (4, 'cota', 'todo', 50),
    'todo_n4_p2': (4, 'cota', 'todo', 50), 'todo_n6_p0': (6, 'cota', 'todo', 50), 'todo_n6_p1': (6, 'cota', 'todo', 50),
    'todo_n8_p0': (8, 'cota', 'todo', 50), 'todo_n8_p1': (8, 'cota', 'todo', 50), 'todo_n8_p2': (8, 'cota', 'todo', 50),
    'todo_n10': (10, 'cota', 'todo', 50),
    'sincota_n2': (2, 'sin', 'todo', 10), 'sincota_n4_p0': (4, 'sin', 'todo', 50), 'sincota_n4_p1': (4, 'sin', 'todo', 50),
    'sincota_n6': (6, 'sin', 'todo', 50),
    'variantes_n4': (4, 'cota', 'var', 100), 'variantes_n6': (6, 'cota', 'var', 100), 'variantes_n8': (8, 'cota', 'var', 100),
    'todas_n4': (4, 'cota', 'todas', 200), 'todas_n6': (6, 'cota', 'todas', 200), 'todas_n8': (8, 'cota', 'todas', 200),
    'xmax_n2': (2, 'cota', 'xmax', 50), 'xmax_n4': (4, 'cota', 'xmax', 50), 'xmax_n6': (6, 'cota', 'xmax', 50),
    'xmax_n8': (8, 'cota', 'xmax', 50), 'xmax_n10': (10, 'cota', 'xmax', 50),
    'azar': (None, 'cota', 'azar', 20), 'sesgado': (None, 'cota', 'sesgado', 20),
}
grupo = defaultdict(lambda: defaultdict(int))   # (n, cota, modo) -> m -> perfiles
corr = Counter(); fall = Counter(); perf = Counter(); cruz = Counter(); mr = {}
evtot = Counter()
for j, (n, cota, modo, K) in jobs.items():
    lines = open(j + '.log').read().splitlines()
    tot = [l for l in lines if l.startswith('TOTAL')]
    assert tot, j
    m_ = re.match(r'TOTAL perfiles (\d+) corridas (\d+) fallas (\d+)', tot[0])
    P, R, F = map(int, m_.groups())
    key = (n, cota, modo)
    corr[key] += R; fall[key] += F; perf[key] += P
    for l in lines:
        mm = re.match(r'n (\d+) m (\d+) perfiles (\d+) corridas', l)
        if mm:
            grupo[(key, K)][int(mm.group(2))] += int(mm.group(3))
        if l.startswith('EVENTOS'):
            evtot.update(json.loads(l[8:]))
    if modo in ('azar', 'sesgado'):
        cruz[key] += math.ceil(P / K)
    assert os.path.getsize(j + '_fallas.jsonl') == 0, j
for (key, K), dm in grupo.items():
    cruz[key] += sum(math.ceil(c / K) for c in dm.values())
    mr[key] = (min(m for m in dm if dm[m] > 0) if any(dm.values()) else None, max(dm))
for key in sorted(corr, key=lambda k: (str(k[2]), str(k[1]), k[0] or 0)):
    print(key, 'm', mr.get(key), 'perfiles', perf[key], 'corridas', corr[key], 'fallas', fall[key], 'cruces', cruz[key])
print('TOTAL corridas', sum(corr.values()), 'fallas', sum(fall.values()), 'cruces lib_seg', sum(cruz.values()))
# perfiles distintos en recorridos exhaustivos (todo x): todo(cota) U sincota
dist = 0
for n in (2, 4, 6, 8, 10):
    dm_c = defaultdict(int)
    for (key, K), dm in grupo.items():
        if key == (n, 'cota', 'todo'):
            for m, c in dm.items(): dm_c[m] += c
    dm_s = defaultdict(int)
    for (key, K), dm in grupo.items():
        if key == (n, 'sin', 'todo'):
            for m, c in dm.items(): dm_s[m] += c
    tot_n = sum(dm_c.values())
    extra = sum(dm_s[m] - dm_c.get(m, 0) for m in dm_s)
    print('n', n, 'cota', tot_n, 'sin cota extra', extra)
    dist += tot_n + extra
print('perfiles distintos exhaustivos (todo x)', dist)
print('eventos', {k: v for k, v in sorted(evtot.items()) if not k.startswith('tipo_')})
print('tipos', {k: v for k, v in sorted(evtot.items()) if k.startswith('tipo_')})
