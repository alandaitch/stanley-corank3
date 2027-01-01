"""Borde del residuo: los vectores del residuo fuera de la obstrucción de carga O (= T1, T2).

  python3 borde.py m [m ...]
"""
import sys, json, collections
sys.dont_write_bytecode = True


def resumen(L, clave):
    c = collections.Counter(clave(x) for x in L)
    return ' '.join(f'{k}:{v}' for k, v in sorted(c.items()))


for m in map(int, sys.argv[1:]):
    d = json.load(open(f'residuo_m{m}.json'))
    R = d['residuo']
    n1, n2, n3 = 2 * m + 1, 2 * m + 2, 2 * m + 3
    A = [x for x in R if x['v'][0] == n1 and x['e'] >= 2 * m - 3]
    B = [x for x in R if x['v'][0] == n1 and x['e'] <= 2 * m - 4 and 2 * x['v'][5] + x['e'] >= 4 * m - 12]
    D = [x for x in R if x['v'][0] == n2 and 2 * x['v'][5] + x['e'] >= m - 2]
    E = [x for x in R if x['v'][0] == n3]
    print(f'm={m}: borde s (n=2m+1, s >= 2m-3): {len(A)}; borde V (n=2m+1, 2V+s >= 4m-12): {len(B)}; '
          f'borde n=2m+2: {len(D)}; torres n=2m+3: {len(E)}')
    print(f'  borde s: s-(2m-4) [{resumen(A, lambda x: x["e"] - (2 * m - 4))}]; b [{resumen(A, lambda x: min(x["b"], 9))}]')
    print(f'  borde V: (2V+s)-(4m-13) [{resumen(B, lambda x: 2 * x["v"][5] + x["e"] - (4 * m - 13))}]; '
          f'C [{resumen(B, lambda x: min(x["v"][3], 9))}]; H3 [{resumen(B, lambda x: min(x["v"][2], 9))}]; '
          f'H [{resumen(B, lambda x: min(x["v"][4], 9))}]')
    print(f'  borde n=2m+2: (2V+s)-(m-3) [{resumen(D, lambda x: 2 * x["v"][5] + x["e"] - (m - 3))}]; '
          f'b [{resumen(D, lambda x: min(x["b"], 9))}]; C [{resumen(D, lambda x: min(x["v"][3], 9))}]')
    print(f'  torres: h3max - H3 [{resumen(E, lambda x: x["f"])}]; C [{resumen(E, lambda x: x["v"][3])}]; '
          f'H [{resumen(E, lambda x: x["v"][4])}]; V [{resumen(E, lambda x: x["v"][5])}]')
