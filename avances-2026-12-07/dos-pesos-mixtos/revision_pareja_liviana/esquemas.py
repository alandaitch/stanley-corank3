# Recorre las 26 ternas de la decimotercera nota y aplica (A1) a (A4) y el caso B del Teorema L.
ANT = {'H': 'I', 'AI': 'I', 'KP': 'I', 'AII': 'II'}; POST = {'H': 'II', 'KP': 'II', 'AII': 'II', 'AI': 'I'}
CEN = {('II', 'I'): ['V', 'K1'], ('I', 'I'): ['-'], ('II', 'II'): ['-'], ('I', 'II'): ['W', 'K3']}
BAR = {'AI': 'AII', 'AII': 'AI', 'H': 'H', 'KP': 'KP'}
def n(t): return (t[0] != 'H') + (t[2] != 'H') + (t[1] in ('K1', 'K3'))
def paso(t):  # {a,b} en el segundo hueco
    if t[2] in ('AI', 'KP'): return 'A1: L x=a2'
    if t[0] == 'AI': return 'A2: L x=b1'
    if t[1] == '-' and t[2] == 'AII' and t[0] in ('KP', 'AII'): return "A4: C' y L' x=b1"
    return 'queda'
inv = {'L': "L'", "L'": 'L', 'C': "C'", "C'": 'C', 'x=a2': 'x=b1', 'x=b1': 'x=a2'}
tern = [(a, c, b) for a in ANT for b in ANT for c in CEN[POST[a], ANT[b]]]
print('ternas', len(tern), 'por parejas', [sum(n(t) == k for t in tern) for k in range(4)])
for k in (2, 3):
    for t in sorted(t for t in tern if n(t) == k):
        u = (BAR[t[2]], t[1], BAR[t[0]]); assert u in tern
        q = paso(u); h1 = q if q == 'queda' else 'B, ' + ' '.join(inv.get(w, w) for w in q.split())
        print(k, '.'.join(t), '| hueco 1:', h1, '| hueco 2:', paso(t))
