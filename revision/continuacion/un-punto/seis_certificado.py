"""Control propio del certificado infinito de SEIS_EXTERIORES (W>=43).

Para W en [43, WMAX], tomamos particiones de rayos al azar (>=6 rayos, g<=W-5)
y perfiles de rectas exteriores (tamaños 2..6) con la identidad de pares, sin
otras restricciones (la cobertura escrita no usa otras). Calculamos capacidades
EXACTAS de cada palabra del certificado con el conteo propio por profundidades
y comprobamos que alguna palabra cubre las cuatro demandas.
Uso: python3 seis_certificado.py SEMILLA ENSAYOS WMAX
"""
import sys, random
from collections import Counter
from nucleo import depth_counts

CERT = '../../../continuacion-ponderada/geometry/seis_cubiertas.cert'

def load():
    d = {}
    for row in open(CERT):
        t = row.split()
        d[t[0]] = t[1:]
    return d

def caps(groups, word):
    f = depth_counts(groups)
    P = len(word)
    C = [0]*5
    for j, x in enumerate(f):
        c = int(word[j % P])
        if c:
            C[c] += x
    return C

def main():
    seed, n, wmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    cert = load()
    st = Counter(); bad = []
    for _ in range(n):
        W = rng.randint(43, wmax)
        s = rng.randint(6, min(W, rng.choice([6, 8, 12, 30, W])))
        # partición al azar con s partes y máximo <= W-5
        while True:
            cuts = sorted(rng.sample(range(1, W), s-1))
            g = [b-a for a, b in zip([0]+cuts, cuts+[W])]
            if rng.random() < 0.3:
                # concentrar en pocos rayos grandes
                big = rng.randint(1, 3)
                rest = W-big*((W-(s-big))//big)
                g = [(W-(s-big))//big]*big+[1]*(s-big)
                g[0] += W-sum(g)
            if max(g) <= W-5 and len(g) == s:
                break
        B = (W*W-sum(x*x for x in g))//2
        # perfil adversario: fracción de pares en séxtuples y quíntuples
        u = rng.random(); v = u+(1-u)*rng.random()
        z = int(u*B/15); p5 = int((v-u)*B/10)
        rem = B-15*z-10*p5
        q = int(rem*rng.random()/6) if rng.random() < 0.8 else rem//6
        rem -= 6*q
        t = rem//3 if rng.random() < 0.7 else int(rem*rng.random()/3)
        e = rem-3*t
        F = [0, t+2*q+3*p5+4*z, q+2*p5+3*z, p5+2*z, z]
        words = cert[str(W)] if str(W) in cert else cert['T100']
        ok = False
        for w in words:
            C = caps(g, w)
            if all(C[j] >= F[j] for j in range(1, 5)):
                ok = True; break
        st['cubierto' if ok else 'NO CUBIERTO'] += 1
        if not ok and len(bad) < 10:
            bad.append((W, g, (e, t, q, p5, z)))
    print(dict(st))
    for b in bad:
        print(b)

if __name__ == '__main__':
    main()
