# Resume los registros de la fase 1 (buscador y verificador por parte).
# Controla que estén las 160 partes, que cada verificación diga "sin errores"
# y que los totales coincidan con el catálogo (recta mayor <= 4).
# Escribe en la salida estándar. También arma los archivos agregados de la carpeta.
# Uso: python3 resumir_fase1.py dir_logs catalogo_10.txt carpeta_salida
import math, os, re, sys

logs, cat, out = sys.argv[1], sys.argv[2], sys.argv[3]
P = 160

# catálogo: espacios con recta mayor <= 4 y sus órbitas
esperado = {}
idx = -1
for linea in open(cat):
    t = list(map(int, linea.split()))
    aut, k, larg = t[0], t[1], t[2:]
    if k == 1 and larg[0] == 1023:
        continue
    idx += 1
    mayor = max([bin(H).count('1') for H in larg] + [2])
    if mayor <= 4:
        esperado[idx] = (aut, math.factorial(10) // aut, mayor)

faltan = []
errores = []
tot = dict(espacios=0, reps=0, tipos=0, busq=0, fallas=0, cort=0)
ver = dict(espacios=0, ordenes=0, ok=0, mal=0, sin=0)
vistos = {}
aplazados = []
fallas = []
for p in range(P):
    fo, fe, fv = ['%s/%s_%d.%s' % (logs, a, p, b) for a, b in (('buscar', 'out'), ('buscar', 'err'), ('verificar', 'log'))]
    if not (os.path.exists(fo) and os.path.exists(fv)):
        faltan.append(p)
        continue
    txt = open(fv).read()
    if 'sin errores' not in txt:
        errores.append(p)
    for linea in txt.splitlines():
        if linea.startswith('ERROR'):
            errores.append((p, linea))
        if linea.startswith('APLAZADO'):
            aplazados.append(linea)
        m = re.match(r'm 10 espacios_controlados (\d+) ordenes_cubiertos (\d+) representantes_ok (\d+) mal (\d+) sin_decidir (\d+)', linea)
        if m:
            for key, v in zip(('espacios', 'ordenes', 'ok', 'mal', 'sin'), map(int, m.groups())):
                ver[key] += v
    for linea in open(fe):
        m = re.match(r'espacio (\d+) recta (\d+) aut (\d+) reps (\d+) tipos (\d+) busquedas (\d+) fallas (\d+) cortadas (\d+)', linea)
        if m:
            g = list(map(int, m.groups()))
            vistos[g[0]] = g
            tot['espacios'] += 1
            tot['reps'] += g[3]
            tot['tipos'] += g[4]
            tot['busq'] += g[5]
            tot['fallas'] += g[6]
            tot['cort'] += g[7]
    fl = '%s/fallas_%d.txt' % (logs, p)
    if os.path.exists(fl):
        fallas += [l for l in open(fl) if l.strip()]

print('partes con registros: %d de %d; faltan: %s' % (P - len(faltan), P, faltan[:20]))
print('partes con errores de verificación: %s' % (errores[:20],))
print('buscador: espacios %(espacios)d representantes %(reps)d tipos %(tipos)d busquedas %(busq)d '
      'fallas_exhaustivas %(fallas)d cortadas %(cort)d' % tot)
print('verificador: espacios %(espacios)d ordenes_cubiertos %(ordenes)d representantes_ok %(ok)d mal %(mal)d '
      'aplazados %(sin)d' % ver)
# comparación con el catálogo
malos = [i for i in esperado if i not in vistos]
aut_mal = [i for i in vistos if i in esperado and (vistos[i][2] != esperado[i][0] or vistos[i][3] != esperado[i][1])]
print('catálogo recta <= 4: espacios %d, órbitas %d' % (len(esperado), sum(v[1] for v in esperado.values())))
print('espacios del catálogo sin registro: %d; con aut u órbitas distintas: %d' % (len(malos), len(aut_mal)))
print('ordenes esperados (espacios x 10!): %d' % (len(esperado) * math.factorial(10)))
print('aplazados listados por el verificador: %d; fallas listadas por el buscador: %d' % (len(aplazados), len(fallas)))
por_recta = {}
for i, g in vistos.items():
    r = g[1]
    a = por_recta.setdefault(r, [0, 0, 0, 0])
    a[0] += 1
    a[1] += g[3]
    a[2] += g[6] + g[7]
    a[3] += g[5]
for r in sorted(por_recta):
    print('recta mayor %d: espacios %d órbitas %d aplazadas %d busquedas %d' % (r, *por_recta[r]))

with open(os.path.join(out, 'fase1_aplazados.txt'), 'w') as f:
    f.writelines(l + '\n' for l in aplazados)
with open(os.path.join(out, 'fase1_fallas.txt'), 'w') as f:
    f.writelines(fallas)
with open(os.path.join(out, 'fase1_espacios.log'), 'w') as f:
    for i in sorted(vistos):
        g = vistos[i]
        f.write('espacio %d recta %d aut %d reps %d tipos %d busquedas %d fallas %d cortadas %d\n' % tuple(g))
with open(os.path.join(out, 'fase1_verificar.log'), 'w') as f:
    for p in range(P):
        fv = '%s/verificar_%d.log' % (logs, p)
        if os.path.exists(fv):
            f.write('# parte %d\n' % p)
            f.write(open(fv).read())
with open(os.path.join(out, 'fase1_huellas.txt'), 'w') as f:
    for p in range(P):
        fh = '%s/huella_%d.txt' % (logs, p)
        if os.path.exists(fh):
            for l in open(fh):
                f.write(l.replace('cert/', ''))
