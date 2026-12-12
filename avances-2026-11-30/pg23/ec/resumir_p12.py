# Resume la corrida completa de P12 (correr_p12_ec.sh y verificar_b_p12.sh).
# Lee $W/f12/ec_*.log, ec_*.ver, ec_*.verb, ec_lista.txt y las marcas de tiempo.
# Uso: python3 resumir_p12.py dir_trabajo
import glob
import os
import statistics
import sys

W = sys.argv[1]
f12 = os.path.join(W, 'f12')


def leer(nombre):
    ruta = os.path.join(f12, nombre)
    return open(ruta).read().strip() if os.path.exists(ruta) else None


hojas, prof, seg, reglas, fallas = [], [], [], {}, []
finales = []
for p in range(8):
    for l in open(os.path.join(f12, f'ec_{p}.log')):
        v = l.split()
        if not v:
            continue
        if v[0] == 'orden':
            hojas.append(int(v[v.index('hojas') + 1]))
            prof.append(int(v[v.index('profundidad') + 1]))
            seg.append(float(v[-1]))
            r = v[v.index('regla') + 1]
            reglas[r] = reglas.get(r, 0) + 1
        elif l.startswith('SIN CERT'):
            fallas.append(l.strip())
        elif v[0] == 'N':
            finales.append(l.strip())
print('== Constructor (arbol_ec)')
for l in finales:
    print(l)
if hojas:
    s = sorted(seg)
    n = len(s)
    print(f'árboles {n} hojas {sum(hojas)} media {statistics.mean(hojas):.1f} mediana {statistics.median(hojas):.0f} '
          f'máximo {max(hojas)} profundidad máxima {max(prof)}')
    print(f'segundos por árbol: media {sum(s) / n:.4f} mediana {s[n // 2]:.3f} p99 {s[int(n * .99)]:.2f} '
          f'máximo {s[-1]:.1f} suma {sum(s):.0f}')
    print('árboles por regla de corte usada:', ' '.join(f'regla {k}: {reglas[k]}' for k in sorted(reglas)))
print('sin certificado:', len(fallas))
for l in fallas[:20]:
    print('  ', l)
print('== Verificador (verificar_ec.py --arboles)')
tot = {}
for p in range(8):
    t = leer(f'ec_{p}.ver')
    if t is None:
        print(f'parte {p}: sin archivo')
        continue
    for l in t.splitlines():
        if l.startswith('archivo'):
            print(l)
            v = l.split()
            for clave in ('certificados', 'hojas', 'desigualdades', 'errores', 'cortes_ec', 'selecciones_ec'):
                tot[clave] = tot.get(clave, 0) + int(v[v.index(clave) + 1])
        elif l.startswith('FALLA'):
            print('  ', l)
print('total:', ' '.join(f'{k} {v}' for k, v in tot.items()))
print('== Modo --lista')
print(leer('ec_lista.txt'))
print('== Segundo verificador (verificar_ec_b.py)')
totb = {}
for p in range(8):
    t = leer(f'ec_{p}.verb')
    if t is None:
        print(f'parte {p}: sin archivo')
        continue
    for l in t.splitlines():
        if l.startswith('archivo'):
            print(l)
            v = l.split()
            for clave in ('arboles', 'hojas', 'desigualdades', 'selecciones', 'errores'):
                totb[clave] = totb.get(clave, 0) + int(v[v.index(clave) + 1])
        elif l.startswith('RECHAZO'):
            print('  ', l)
print('total:', ' '.join(f'{k} {v}' for k, v in totb.items()))
print('== Tiempos de reloj')
ini, fp, fin = leer('ec_inicio.txt'), leer('ec_fin_partes.txt'), leer('ec_fin.txt')
if ini and fp:
    print(f'construcción y verificación por parte: {int(fp) - int(ini)} s')
if fp and fin:
    print(f'modo --lista y huellas: {int(fin) - int(fp)} s')
if ini:
    for p in range(8):
        datos = []
        for suf in ('jsonl', 'ver', 'verb'):
            ruta = os.path.join(f12, f'ec_{p}.{suf}')
            if os.path.exists(ruta):
                datos.append(f'{suf} {int(os.path.getmtime(ruta)) - int(ini)} s')
        print(f'parte {p}: fin de ' + ', '.join(datos))
