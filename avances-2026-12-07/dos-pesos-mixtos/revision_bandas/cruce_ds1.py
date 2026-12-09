# Control cruzado de DS′ con el modelo de otra revisión (revision_segmentos/lib_seg.py).
# Para cada vector de cobertura donde mi DS′ no halló solución, corre resuelve_ds de lib_seg.
# (La familia del Lema H0 ya la probó esa revisión con su modelo.)
# Uso: python3 cruce_ds1.py
import sys, os, json, glob, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'revision_segmentos'))
import lib_seg

vecs = set()
for ruta in sorted(glob.glob(os.path.join(AQUI, 'cob_*.jsonl'))):
    for linea in open(ruta):
        r = json.loads(linea)
        if r.get('ds1') not in (None, 'sat'):
            vecs.add(tuple(r['v']))
t0 = time.time()
for vec in sorted(vecs):
    n, m, H, C, V, V3 = vec
    r = lib_seg.resuelve_ds(n, m, H, C, V, V3, timeout_ms=600000)
    print(vec, 'DS′ de lib_seg:', r if isinstance(r, str) else 'sat')
    sys.stdout.flush()
print('FIN %.0fs' % (time.time() - t0))
