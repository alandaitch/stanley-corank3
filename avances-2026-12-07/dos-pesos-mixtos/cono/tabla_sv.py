import sys, json, collections
sys.dont_write_bytecode = True
import numpy as np
import teorema_f as fr
m, n = int(sys.argv[1]), int(sys.argv[2])
d = json.load(open(f'residuo_m{m}.json'))
r = collections.Counter((x['e'], x['v'][5]) for x in d['residuo'] if x['v'][0] == n)
R, X = fr.region_mask(n, m); F = R & ~X
idx = np.argwhere(F); H3, C, H, V = idx.T
s = n*m - (3*H3 + 4*C + 2*H + 2*V)
f = collections.Counter(zip(s.tolist(), V.tolist()))
Vm = max(V for (_, V) in f)
smax = int(sys.argv[3]) if len(sys.argv) > 3 else n + 4
print(f'm={m} n={n}: celda = residuo/franja por (s, V); s = nm - carga')
print('s\\V ' + ' '.join(f'{v:>7}' for v in range(0, min(Vm, 18) + 1)))
for S in range(0, smax + 1):
    print(f'{S:>3} ' + ' '.join(f'{(str(r[(S,v)]) + "/" + str(f[(S,v)])) if f[(S,v)] else "":>7}' for v in range(0, min(Vm, 18) + 1)))
