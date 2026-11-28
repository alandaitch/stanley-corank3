# Compara los catálogos del repositorio con los propios.
# Pasa cada espacio del repositorio por la forma canónica propia.
import pickle, subprocess, sys
base = sys.argv[1]  # carpeta con catalog3_*.pkl
d = pickle.load(open(base + '/catalog3_10.pkl', 'rb'))
for m in range(3, 11):
    entrada = []
    for largas in d[m]:
        masks = [sum(1 << p for p in H) for H in largas]
        if m >= 3 and any(len(H) == m for H in largas):
            continue
        entrada.append('%d %d %s' % (m, len(masks), ' '.join(map(str, masks))))
    out = subprocess.run(['./generar', 'canon'], input='\n'.join(entrada) + '\n',
                         capture_output=True, text=True).stdout.split('\n')
    repo = set(' '.join(l.split()[2:]) for l in out if l.strip())
    propio = set()
    for l in open('catalogo_%d.txt' % m):
        t = l.split()
        if t[1] == '1' and int(t[2]) == (1 << m) - 1:
            continue  # recta trivial, rango 2
        propio.add(' '.join(t[1:]))
    print('m %d repo %d (distintos %d) propio %d iguales %s' % (m, len(d[m]), len(repo), len(propio), repo == propio))
