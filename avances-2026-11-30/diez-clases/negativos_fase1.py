# Controles negativos de los verificadores de la fase 1.
# Arruina un certificado correcto de buscar_diez (una geometría) de tres maneras:
#  a) 200 tipos con el orden de clases de una etapa invertido;
#  b) 50 tipos con un punto movido de clase;
#  c) 300 índices cambiados al azar y los últimos 100 borrados.
# Después: ./verificar_aplazados 10 neg/x 1 5249 e 0 - 2 4 y lo mismo con verificar_rapido.
# Uso (en el directorio de trabajo): python3 negativos_fase1.py cert/n78 neg
import random, shutil, struct, sys

rng = random.Random(5)
base, out = sys.argv[1], sys.argv[2]
lines = open(base + '.tipos').read().splitlines()
hdr, tipos = lines[0], lines[1:]


def parse(l):
    t = list(map(int, l.split()))
    ns, i, et = t[0], 1, []
    for _ in range(ns):
        j, d = t[i], t[i + 1]
        et.append([j, t[i + 2:i + 2 + d]])
        i += 2 + d
    return et


def fmt(et):
    o = [str(len(et))]
    for j, cl in et:
        o += [str(j), str(len(cl))] + [str(c) for c in cl]
    return ' '.join(o)


A = list(tipos)
for k in rng.sample(range(len(A)), 200):
    et = parse(A[k])
    s = rng.randrange(1, len(et))
    et[s][1] = et[s][1][::-1]
    A[k] = fmt(et)
open(out + '/a.tipos', 'w').write('\n'.join([hdr] + A) + '\n')
shutil.copy(base + '.idx', out + '/a.idx')
B = list(tipos)
for k in rng.sample(range(len(B)), 50):
    et = parse(B[k])
    s = rng.randrange(len(et))
    cl = et[s][1]
    if len(cl) >= 2 and bin(cl[0]).count('1') >= 2:
        low = cl[0] & -cl[0]
        cl[0] ^= low
        cl[1] |= low
    else:
        cl[0], cl[1] = cl[0] | cl[1], 0
    B[k] = fmt(et)
open(out + '/b.tipos', 'w').write('\n'.join([hdr] + B) + '\n')
shutil.copy(base + '.idx', out + '/b.idx')
raw = open(base + '.idx', 'rb').read()
idx, n = struct.unpack('<II', raw[:8])
u = list(struct.unpack('<%dI' % n, raw[8:]))
for k in rng.sample(range(n), 300):
    u[k] = rng.randrange(len(tipos))
u = u[:-100]
open(out + '/c.idx', 'wb').write(struct.pack('<II', idx, len(u)) + struct.pack('<%dI' % len(u), *u))
shutil.copy(base + '.tipos', out + '/c.tipos')
print('listo', len(tipos), n)
