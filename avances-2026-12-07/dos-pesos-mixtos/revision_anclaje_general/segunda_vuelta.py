# segunda_vuelta.py: controles de la segunda vuelta de la revisión de ANCLAJE_GENERAL.md.
# 24 de diciembre de 2026. Claude Opus 5.5, revisor independiente, a pedido de Alan Daitch.
# Ningún humano revisó este programa.
#
# Uso: python3 -I segunda_vuelta.py <carpeta de la nota> [salida de "control_anclaje rapido"]
# La carpeta tiene ANCLAJE_GENERAL.md, anclaje.log y revision_anclaje_general/.
# Compara el registro nuevo con tres fuentes:
#   1. los tramos del registro anterior que copié en la primera vuelta;
#   2. mis cuentas de la primera vuelta, en registro.txt;
#   3. la corrida rápida del control, si se da.
# Después busca cada cifra de la nota en el registro nuevo.
import os
import re
import sys
import difflib

carpeta = sys.argv[1]
rapido = sys.argv[2] if len(sys.argv) > 2 else None
mia = os.path.join(carpeta, 'revision_anclaje_general')
log = open(os.path.join(carpeta, 'anclaje.log'), encoding='utf-8').read().split('\n')
nota = open(os.path.join(carpeta, 'ANCLAJE_GENERAL.md'), encoding='utf-8').read()
mio = open(os.path.join(mia, 'registro.txt'), encoding='utf-8').read().split('\n')


def tiempos(s):
    return re.sub(r'\d+\.\d+ s\b', 'T s', s)


# 1. Tramos del registro anterior. Formato: número de renglón, ancho del corte, texto.
CAMBIOS = [('anclas usadas', 'niveles usados'), ('cantidad de anclas', 'cantidad de niveles'),
           ('por ancla', 'por nivel'), ('cada ancla', 'cada nivel'), ('anclas', 'niveles'),
           ('listas universales', 'listas maximas'), ('lista universal', 'lista maxima'),
           ('universales', 'maximas'), ('universal', 'maxima')]
viejo = {}
for l in open(os.path.join(mia, 'registro_anterior_tramos.txt'), encoding='utf-8'):
    if l.startswith('#'):
        continue
    n, ancho, txt = l.rstrip('\n').split('\t', 2)
    for a, b in CAMBIOS:
        txt = txt.replace(a, b)
    txt = re.sub(r'\bancla\b', 'nivel', txt)
    viejo[int(n)] = (int(ancho), tiempos(txt))
ns = sorted(viejo)
tramos, ini, prev = [], ns[0], ns[0]
for n in ns[1:]:
    if n != prev + 1:
        tramos.append((ini, prev))
        ini = n
    prev = n
tramos.append((ini, prev))
pares = distintos = solo_nuevo = clases_distintas = 0
for (a, b) in tramos:
    ancho = viejo[a][0]
    old = [viejo[n][1] for n in range(a, b + 1)]
    # Un renglón de holgura al final: el registro nuevo puede tener renglones agregados.
    new = [tiempos(x[:ancho]) for x in log[a - 1:b + 1]]
    sm = difflib.SequenceMatcher(None, [x[:50] for x in old], [x[:50] for x in new], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            for k in range(j1, j2):
                if k == len(new) - 1:
                    continue
                solo_nuevo += 1
                print(f'1. renglón nuevo sin par, {a + k}: {new[k][:110]}')
            for k in range(i1, i2):
                print(f'1. renglón anterior sin par, {a + k}: {old[k][:110]}')
            continue
        for d in range(i2 - i1):
            x, y = old[i1 + d], new[j1 + d]
            pares += 1
            if x.startswith('clases '):
                # El texto final cambió. Comparo los números; el último puede estar cortado.
                nx, ny = re.findall(r'\d+', x), re.findall(r'\d+', y + log[a + j1 + d - 1][ancho:])
                if nx[:-1] != ny[:len(nx) - 1] or not ny[len(nx) - 1].startswith(nx[-1]):
                    clases_distintas += 1
                continue
            L = min(len(x), len(y))
            if x[:L] != y[:L]:
                distintos += 1
                print(f'1. distinto, renglón {a + i1 + d}:\n   antes: {x[:L]}\n   ahora: {y[:L]}')
print(f'1. tramos {tramos}: pares {pares}, distintos {distintos}, '
      f'renglones de clases con números distintos {clases_distintas}, renglones nuevos {solo_nuevo}')

# 2a. Sección 1, una pareja: ternas, reparto por nivel y reglas 1, 5 y 6.
yo = {}
for l in mio:
    m = re.match(r'uno c=(\d+) \{(\d+),(\d+)\} k=\d+ ternas=(\d+) por ancla: ([\d,]+) .*regla1=(\d+) regla5=(\d+) regla6=(\d+)', l)
    if m:
        yo[(int(m[1]), int(m[2]), int(m[3]))] = (int(m[4]), [int(x) for x in m[5].split(',')], int(m[6]), int(m[7]), int(m[8]))
suyo, tot, regla7, viol = {}, {}, {}, 0
c = i = None
for l in log:
    m = re.match(r'-- c=(\d+), i=(\d+):', l)
    if m:
        c, i = int(m[1]), int(m[2])
        continue
    if l.startswith('-- c=10') or l.startswith('procesador de la seccion 1'):
        c = None
    m = re.match(r'i=(\d+) pareja \{n(-\d+)?,n(-\d+)?\}( \((la|no la) mas pesada\))?: ternas=(\d+).*?A1 (\d+)/\d+ '
                 r'propio (\d+)/\d+ lugar_a (\d+)/\d+ .*?V=C_h (\d+)/\d+.*?\| t: ([\d: ]+)\|', l)
    if m and c is not None:
        a, b = c - 2 + int(m[2] or 0), c - 2 + int(m[3] or 0)
        tot[(c, i)] = tot.get((c, i), 0) + int(m[6])
        viol += int(m[7])
        if i == 1:
            suyo[(c, a, b)] = (int(m[6]), [int(x.split(':')[1]) for x in m[11].split()], int(m[8]), int(m[9]), int(m[10]))
        if c == 9 and i == 2 and m[5] == 'la':
            regla7[(a, b)] = f'{m[8]}/{m[6]}'
iguales = sum(1 for k in yo if suyo.get(k) == yo[k])
print(f'2a. una pareja, c de 6 a 9: mías {len(yo)}, del registro {len(suyo)}, iguales {iguales}')
print(f'2a. ternas por (c, i): {sorted(tot.items())}; violaciones del lema: {viol}')
print('2a. regla 7, c=9, dos parejas, la más pesada: ' + ' '.join(f'{{{a},{b}}}:{v}' for (a, b), v in sorted(regla7.items())))

# 2b. Sección 3: familias, listas, forma explícita, dependencia de pi y unión.
yo3, suyo3, clave = {}, {}, None
for l in mio:
    m = re.match(r'corolario c=(\d+) \{(\d+),(\d+)\} k=\d+ b-a=\d+: R=(\d+) .*?parte3 listas=(\d+) .*?distintas=(\d+).*?'
                 r'depende de pi en \w+ particion \((\d+)/(\d+)\); algun pi da la union en \w+ particion \((\d+)\)', l)
    if m:
        yo3[(int(m[1]), int(m[2]), int(m[3]))] = tuple(int(m[j]) for j in range(4, 10))
for l in log:
    m = re.match(r'bloque c=(\d+) W_\d+=\{(\d+),(\d+)\}: k=\d+ ; listas=(\d+) ; familias=(\d+) ; familias sin R maxima=(\d+)', l)
    if m:
        clave = (int(m[1]), int(m[2]), int(m[3]))
        suyo3[clave] = {'listas': int(m[4]), 'R': int(m[5]), 'sinmax': int(m[6])}
        continue
    m = re.match(r'\s+familias con \|cont\(R\)\| distinto de la forma explicita: (\d+)', l)
    if m and clave:
        suyo3[clave]['dist'] = int(m[1])
    m = re.match(r'\s+particiones=(\d+) ; cont\(R\) depende de pi en (\d+) ;.*algun pi da la union en (\d+)', l)
    if m and clave:
        suyo3[clave].update(part=int(m[1]), dep=int(m[2]), union=int(m[3]))
iguales3 = 0
for k, v in yo3.items():
    s = suyo3.get(k, {})
    if v == (s.get('R'), s.get('listas'), s.get('dist'), s.get('dep'), s.get('part'), s.get('union')) and s.get('sinmax') == 0:
        iguales3 += 1
print(f'2b. sección 3: bloques míos {len(yo3)}, del registro {len(suyo3)}, iguales {iguales3}')

# 3. Corrida rápida: cada renglón debe estar en el registro, salvo el encabezado.
if rapido:
    S = set(tiempos(x) for x in log)
    rap = [tiempos(x) for x in open(rapido, encoding='utf-8').read().split('\n')]
    faltan = [x for x in rap if x not in S]
    print(f'3. corrida rápida: renglones {len(rap)}, fuera del registro {len(faltan)}')
    for x in faltan:
        print('   ' + x[:110])

# 4. Cifras de la nota.
t = re.sub(r'(?<=\d)[ \u202f\u00a0](?=\d{3}\b)', '', nota)
t = re.sub(r'(?<=\d)[ \u202f\u00a0](?=\d{3}\b)', '', t)
nums = set(re.findall(r'(?<![\d,.])\d{3,}(?![\d])', t))
logtxt = '\n'.join(log)
logn = set(re.findall(r'\d+', logtxt))
falta = sorted((n for n in nums if n not in logn), key=int)
print(f'4. cifras de tres dígitos o más en la nota: {len(nums)}; fuera del registro: {falta}')
dec = re.findall(r'(\d+),(\d+)\s*s\b', nota)
logd = set(re.findall(r'\d+\.\d+', logtxt))
print(f'4. tiempos de la nota: {len(dec)}; fuera del registro: {[a + "," + b for a, b in dec if a + "." + b not in logd]}')
