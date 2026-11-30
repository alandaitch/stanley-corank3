# Censo del Lema 8 con 4 libres y a lo sumo 5 cabezas.
# Enumeración completa. El modelo es el de control_orden.py.
import itertools, sys
from control_orden import build, pg_formal, tau_malo

def certificar(maxh):
    perms = list(itertools.permutations(range(4)))
    sistemas = 0
    sin = 0
    def rec(steps, cub, nf, nh):
        nonlocal sistemas, sin
        if nf == 4 and nh >= 1:
            sistemas += 1
            frees = [i for i, st in enumerate(steps) if st[0] == 'L']
            ok = False
            for perm in perms:
                exp = {f: e for f, e in zip(frees, perm)}
                built = build(steps, exp)
                if built is None or not pg_formal(*built):
                    continue
                if not tau_malo(*built, steps):
                    ok = True
                    break
            if not ok:
                sin += 1
        if nf == 4 and nh == maxh:
            return
        idx = nf + nh
        if nf < 4:
            steps.append(('L',))
            rec(steps, cub, nf + 1, nh)
            steps.pop()
        if nh < maxh and nf >= 2:
            for a in range(idx):
                for b in range(a + 1, idx):
                    if (a, b) in cub:
                        continue
                    extra = [(a, b), (min(a, idx), max(a, idx)), (min(b, idx), max(b, idx))]
                    for p in extra:
                        cub.add(p)
                    steps.append(('C', a, b))
                    rec(steps, cub, nf, nh + 1)
                    steps.pop()
                    for p in extra:
                        cub.remove(p)
    rec([], set(), 0, 0)
    return sistemas, sin

def main():
    sistemas, sin = certificar(5)
    ok = sistemas == 168710 and sin == 0
    print(f"{'ok' if ok else 'FALLO'} 4 libres, ≤5 cabezas: "
          f"calendarios {sistemas} (esperado 168710), sin Lema 8 {sin}", flush=True)
    print(f"fallas {0 if ok else 1}")
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
