# Estadística de los centros de las pilas de P11 (sesión coordinadora).
# Rango de cada centro en el orden de pesos.
# Rango 0 = punto más pesado. Lee fase 1 (idx + tipos), fase 2a (c*.txt) y hojas de árboles.
# El buscador de la fase 1 prueba los centros de más liviano a más pesado.
# Uso: python3 analisis_coordinador_centros.py W
import sys, glob, json, struct
from collections import Counter
W = sys.argv[1]; N = 11
def stats(nombre, seqs):
    n = len(seqs)
    primero = Counter(s[0] for s in seqs)
    ultimo_resto = Counter()
    crec = sum(1 for s in seqs if all(s[i] > s[i+1] for i in range(len(s)-1)))
    print(f'== {nombre}: {n} pilas')
    print(' rango del primer centro:', sorted(primero.items()))
    print(' centros en rango decreciente (de liviano a pesado):', crec)
    # ¿el resto colineal contiene al punto más pesado?
    con0 = sum(1 for s in seqs if 0 not in s)
    print(' el punto más pesado queda en el resto colineal:', con0)
    prom = [0.0]*7
    for s in seqs:
        for i, r in enumerate(s[:7]): prom[i] += r
    print(' rango medio por etapa:', [round(x/n, 2) for x in prom])
def tipos_fase1():
    seqs = []
    for k in range(10):
        tipos = []
        with open(f'{W}/f11/p{k}.tipos') as f:
            f.readline()
            for linea in f:
                v = list(map(int, linea.split())); i = 1; cs = []
                for _ in range(v[0]):
                    cs.append(v[i]); n = v[i+1]; i += 2 + n
                tipos.append(cs)
        data = open(f'{W}/f11/p{k}.idx', 'rb').read()
        for j in range(0, len(data), 15):
            orden = data[j:j+11]; t = struct.unpack('<i', data[j+11:j+15])[0]
            if t >= 0:
                pos = {x: r for r, x in enumerate(orden)}
                seqs.append([pos[c] for c in tipos[t]])
    return seqs
def tipos_2a():
    seqs = []
    for r in sorted(glob.glob(f'{W}/f11/c*.txt')):
        for linea in open(r):
            v = linea.split()
            if v[0] == 'SIN': continue
            orden = list(map(int, v[1:12])); pos = {x: k for k, x in enumerate(orden)}
            i = v.index('tipo') + 1; k = int(v[i]); i += 1; cs = []
            for _ in range(k):
                cs.append(int(v[i])); n = int(v[i+1]); i += 2 + n
            seqs.append([pos[c] for c in cs])
    return seqs
def hojas(archivos):
    seqs = []
    def rec(nodo, pos):
        if 'tipo' in nodo:
            seqs.append([pos[c] for c, _ in nodo['tipo']]); return
        rec(nodo['mayor'], pos); rec(nodo['menor'], pos)
    for r in archivos:
        for linea in open(r):
            c = json.loads(linea); pos = {x: k for k, x in enumerate(c['orden'])}
            rec(c['arbol'], pos)
    return seqs
def medir(nombre, seqs):
    n = len(seqs)
    crec = sum(1 for s in seqs if all(s[i] < s[i+1] for i in range(1, len(s)-1)))
    seg = Counter(s[1] for s in seqs)
    print(f' centros 2..k en rango creciente: {crec} ({100*crec/n:.1f} %)')
    print(' rango del segundo centro:', sorted(seg.items()))
for nombre, seqs in (('fase 1 (dominancia)', tipos_fase1()), ('fase 2a (Lema E)', tipos_2a()),
                     ('fase 2b (hojas, partes 0 y 1)', hojas([f'{W}/f11/arbol_0.jsonl', f'{W}/f11/arbol_1.jsonl']))):
    stats(nombre, seqs)
    medir(nombre, seqs)
