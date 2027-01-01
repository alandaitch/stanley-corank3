# Resume la repetición del caso recta mayor >= 5 (16 partes).
# Controla que estén las 16 partes, que cada verificación diga "sin errores"
# y que los totales coincidan con el catálogo.
# Uso: python3 resumir_r5.py dir_logs catalogo_10.txt salida.log
import math, os, re, sys

logs, cat, out = sys.argv[1], sys.argv[2], sys.argv[3]
P = 16
esperado = {}
idx = -1
for linea in open(cat):
    t = list(map(int, linea.split()))
    if t[1] == 1 and t[2] == 1023:
        continue
    idx += 1
    mayor = max([bin(H).count('1') for H in t[2:]] + [2])
    if mayor >= 5:
        esperado[idx] = (t[0], math.factorial(10) // t[0])
vistos = {}
ver = dict(espacios=0, ordenes=0, ok=0, mal=0, sin=0)
malas = []
texto = []
for p in range(P):
    fv = '%s/verificar_%d.log' % (logs, p)
    fe = '%s/buscar_%d.err' % (logs, p)
    if not (os.path.exists(fv) and os.path.exists(fe)):
        malas.append((p, 'falta'))
        continue
    t = open(fv).read()
    texto.append('# parte %d\n%s' % (p, t))
    if 'sin errores' not in t:
        malas.append((p, 'sin "sin errores"'))
    for linea in t.splitlines():
        m = re.match(r'm 10 espacios_controlados (\d+) ordenes_cubiertos (\d+) representantes_ok (\d+) mal (\d+) sin_decidir (\d+)', linea)
        if m:
            for k, v in zip(('espacios', 'ordenes', 'ok', 'mal', 'sin'), map(int, m.groups())):
                ver[k] += v
    for linea in open(fe):
        m = re.match(r'espacio (\d+) recta (\d+) aut (\d+) reps (\d+) tipos (\d+) busquedas (\d+) fallas (\d+) cortadas (\d+)', linea)
        if m:
            g = list(map(int, m.groups()))
            vistos[g[0]] = g
with open(out, 'w') as f:
    f.write('partes con problemas: %s\n' % malas)
    f.write('catalogo recta >= 5: geometrias %d orbitas %d\n' % (len(esperado), sum(v[1] for v in esperado.values())))
    f.write('buscador: geometrias %d orbitas %d tipos %d busquedas %d aplazadas %d cortadas %d\n' % (
        len(vistos), sum(g[3] for g in vistos.values()), sum(g[4] for g in vistos.values()),
        sum(g[5] for g in vistos.values()), sum(g[6] for g in vistos.values()), sum(g[7] for g in vistos.values())))
    f.write('geometrias del catalogo sin registro: %d\n' % len([i for i in esperado if i not in vistos]))
    f.write('verificador: geometrias %(espacios)d ordenes_cubiertos %(ordenes)d representantes_ok %(ok)d mal %(mal)d aplazadas %(sin)d\n' % ver)
    f.write(''.join(texto))
print(open(out).read().split('# parte')[0])
