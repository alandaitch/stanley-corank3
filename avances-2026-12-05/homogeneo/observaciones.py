# Tres observaciones de RESULTADO.md, seccion 7. Uso: python3 observaciones.py
import itertools, random, collections
from particulas import tipos, secuenciable, etapas_de, patrones, patron_al_azar, saltos
from factorizaciones import todas
def valido_sufijo(bloques, suf):
    color = {}
    for i, b in enumerate(bloques):
        for x, y in b: color[(x, y)] = i; color[(y, x)] = i
    S = {}
    for i in range(len(suf)):
        for j in range(i + 1, len(suf)): S.setdefault(color[(suf[i], suf[j])], []).append(i + 1)
    tp = {}
    for s in S.values():
        t = saltos(sorted(s)); tp[t] = tp.get(t, 0) + 1
    return secuenciable(tp) is not None
def callejones(tp):
    claves = list(tp); ini = tuple(tp[c] for c in claves); vistos = set(); pila = [(0, ini)]; muertos = 0; fin = False
    while pila:
        e, cu = pila.pop()
        if cu in vistos: continue
        vistos.add(cu)
        if sum(cu) == 0: fin = True; continue
        mov = 0
        for i, (src, dst) in enumerate(claves):
            if cu[i] and (e & src) == src and not (e & dst):
                mov += 1; c2 = list(cu); c2[i] -= 1; pila.append(((e & ~src) | dst, tuple(c2)))
        if mov == 0: muertos += 1
    return fin, muertos
if __name__ == "__main__":
    # 1. La 1-factorizacion de K_6: cuantos ordenes sirven y con que conjuntos de etapas
    F = [sorted(m) for m in next(todas(6))]; fam = collections.Counter()
    for sigma in itertools.permutations(range(6)):
        ok = secuenciable(tipos(6, F, sigma)) is not None
        fam[(tuple(sorted("".join(map(str, s)) for s in etapas_de(6, F, sigma))), ok)] += 1
    for (f, ok), n in sorted(fam.items()): print("1-factorizacion de K_6: etapas %s -> %s, %d ordenes" % (f, "valido" if ok else "invalido", n))
    # 2. Sufijos validos sin extension y largo de los sufijos minimos invalidos
    rng = random.Random(3); sinext = 0; pats = 0; largos = collections.Counter()
    for _ in range(12):
        bloques = patron_al_azar(6, rng, 0.9, 3); pats += 1; cache = {}
        def val(suf):
            if suf not in cache: cache[suf] = valido_sufijo(bloques, suf)
            return cache[suf]
        nivel = [(v,) for v in range(6)]; hay = False
        for m in range(1, 6):
            sig = []
            for suf in nivel:
                ext = [(v,) + suf for v in range(6) if v not in suf and val((v,) + suf)]
                if not ext: hay = True
                sig.extend(ext)
            nivel = sig
        sinext += hay
        for sigma in itertools.permutations(range(6)):
            for m in range(2, 7):
                if not val(sigma[6 - m:]): largos[m] += 1; break
    print("patrones densos de 6 puntos: %d; con algun sufijo valido sin extension: %d" % (pats, sinext))
    print("largo del menor sufijo invalido, sobre los ordenes invalidos:", dict(sorted(largos.items())))
    # 3. Callejones del juego de disparos
    rng = random.Random(2); perms = list(itertools.permutations(range(6))); val_ = sin = 0; n = 0
    for bloques in patrones(6):
        n += 1
        if n % 97: continue
        for sigma in rng.sample(perms, 6):
            fin, muertos = callejones(tipos(6, bloques, sigma))
            if fin: val_ += 1; sin += (muertos == 0)
    print("pares (patron, orden) validos en la muestra: %d; sin callejones: %d" % (val_, sin))
