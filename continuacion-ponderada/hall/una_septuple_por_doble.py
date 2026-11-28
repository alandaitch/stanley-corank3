"""Verifica el ideal tridimensional y sus filas. Sólo usa espacios lineales auténticos."""
from collections import Counter
from itertools import accumulate, combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'local/solver'))
from marcas import objetivo, solve
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes


def completo(weights, largas):
    pairs = set(combinations(range(len(weights)), 2))
    for line in largas:
        own = set(combinations(sorted(line), 2))
        assert own <= pairs
        pairs -= own
    return [set(line) for line in largas] + [set(edge) for edge in sorted(pairs)]


def chequear(w, rectas, u, stats):
    full = set(range(len(w)))
    simples = {i for i in full if w[i] == 1}
    presentes = full.copy()
    pendientes = presentes - simples
    rows = []
    def grupos(p):
        return sorted((sum(w[i] for i in (line & presentes) - {p})
                       for line in rectas if p in line and len(line & presentes) >= 2),
                      reverse=True)
    while pendientes:
        perfiles = {p: grupos(p) for p in pendientes}
        assert all(not g or (g[0] <= 2*u+1 and sum(s>u+2 for s in g)<=1)
                   for g in perfiles.values())
        def score(p):
            grandes = [s for s in perfiles[p] if s >= u+2]
            return len(grandes), w[p] + min(grandes, default=0), p
        p = min(pendientes, key=score)
        g = perfiles[p]
        rows.append((p, g[1:]+g[:1]))
        pendientes.remove(p)
        presentes.remove(p)
    boxes = None
    presentes = simples.copy()
    masa = len(simples)
    oldcuts = []
    nold = 0
    for p, g in reversed(rows):
        cuts = list(accumulate(g))[:-1]
        assert sum(g) == masa
        antes = presentes.copy()
        if oldcuts:
            assert all(any(c <= d <= c+w[oldp] for d in cuts) for c in oldcuts)
            if sum(v>=u+2 for v in g) > nold:
                stats['incrementos'] += 1
        nold = sum(v>=u+2 for v in g)
        oldcuts, oldp = cuts, p
        wnext = masa+w[p]
        presentes.add(p)
        if boxes is not None:
            assert all(any(x <= c <= masa-y for c in cuts) for x,y,z in boxes)
            boxes = [(x,y,z+w[p]) for x,y,z in boxes] + [(c,masa-c,w[p]) for c in cuts]
        elif not any(presentes<=line for line in rectas) and len(presentes)>=3:
            if any(antes<=line for line in rectas):
                boxes = [(c,masa-c,w[p]) for c in cuts]
                stats['prismas'] += 1
            else:
                assert antes == simples
                lines = [l&presentes for l in rectas if len(l&presentes)>=2]
                res, marks = solve(g, objetivo(lines,p,w), 12000)
                assert res=='sat', (res,g)
                boxes = [(y+1,x+1,wnext-2-x-y) for x,y in marks]
                stats['semillas_por_marcas'] += 1
        if boxes is not None:
            h = volumeboxes(boxes,wnext)
            assert h == ranked(rectas, w, presentes)
            stats['pisos'] += 1
            stats['monomios'] += sum(h)
        masa = wnext
    assert boxes
    stats['espacios'] += 1
    stats['recta_unitaria_larga'] += any(l<=simples and len(l)>7 for l in rectas)
    stats['dos_tamanos_grandes'] += any(len({s for s in g if s>=u+2})>=2 for p,g in rows)


def azar(r, k):
    u = 2 + (k%4==0)
    n = r.randrange(0,13)
    t = r.randrange(5,15)
    w = [1]*n + [r.choice([u,u,u,u+1]) for _ in range(t)]
    largos = [];vis=set();ext=set()
    def intenta(line):
        pairs=set(combinations(sorted(line),2))
        if vis & pairs:return
        masa = sum(w[i] for i in line)
        if any(masa-w[i]>2*u+1 for i in line if w[i]>1):return
        special={i for i in line if w[i]>1 and masa-w[i]>u+2}
        if ext & special:return
        ext.update(special);vis.update(pairs);largos.append(line)
    if n>=8 and k%3==0:intenta(set(range(n-1 if n>=9 else n)))
    for _ in range(230):
        d = r.choice((3,3,3,4,4,5))
        if d<=len(w):intenta(set(r.sample(range(len(w)),d)))
    return w, completo(w, largos), u


def cuadricula(r, u):
    # Las filas pesan u+2 en cada punta pesada; las columnas alcanzan 2u+1.
    # Los dos haces garantizan la coexistencia de ambos tamaños en la misma contracción.
    rows,cols=(3,3) if u==2 else (3,2)
    size = rows*cols
    w = [u]*size; lines = []
    def adjunta(base,units):
        for _ in range(units):base.add(len(w));w.append(1)
        lines.append(base)
    for i in range(rows):adjunta({i*cols+j for j in range(cols)},u+2-(cols-1)*u)
    for j in range(cols):adjunta({i*cols+j for i in range(rows)},1)
    for _ in range(r.randrange(0,5)):w.append(1)
    return w,completo(w,lines),u


def main():
    r=Random(720018);stats=Counter()
    for i in range(220):chequear(*azar(r,i),stats)
    for u in (2,3,4,5):
        for _ in range(5):chequear(*cuadricula(r,u),stats)
    print(dict(stats))
if __name__=='__main__':main()
