"""Control del verificador propio y de las transiciones de la §4.

Uso: python3 prueba_verificador.py
Parte 1. Para cada vector con R-sat (n en {5, 7, 9}, m en {5, 7, 9, 11}) y cada tupla, arma TODA
permutación distinta de su secuencia de bloques. Predice la validez con la regla de la nota:
- G0 y DT piden detrás un bloque cuya L tenga la fila 0 no nula (H, DT, D6, D5, D4, D2) o la
  columna libre con fila 0 no nula;
- D6 pide detrás un bloque cuya L tenga la fila 2 no nula (Z0, G0, H) o la columna libre con fila 2
  no nula;
- el último par: con colgante pide s >= 2.
Compara la predicción con el verificador celda por celda. Deben coincidir siempre.
Parte 2. En cada cuadrícula válida de la parte 1, prohíbe la unidad de G_Q^0: el verificador debe
rechazarla (la cadena deja una w en (n - 3, m - 1) con w a su derecha).
"""
from itertools import permutations
from collections import Counter
import nucleo as N
from tarea2_construccion import saturados

FILA0 = {'H', 'DT', 'D6', 'D5', 'D4', 'D2'}
FILA2 = {'Z0', 'G0', 'H'}


def prediccion(sec, F, mu):
    for x, y in zip(sec, sec[1:]):
        if x in ('G0', 'DT') and y not in FILA0:
            return False
        if x == 'D6' and y not in FILA2:
            return False
    ult = sec[-1]
    if ult in ('G0', 'DT') and F[0] == 0:
        return False
    if ult == 'D6' and (F[2] == 0 or mu - 1 < 2):
        return False
    return True


def main():
    est = Counter()
    for n in (5, 7, 9):
        for m in (5, 7, 9, 11):
            mu = m // 2
            for H, C, V, V3, delta, D in saturados(n, m):
                for tupla in N.tuplas_rsat(n, m, H, C, V, V3):
                    sec0, caso = N.orden(n // 2, delta, H, tupla)
                    for sec in set(permutations(sec0)):
                        try:
                            P, sol = N.armar_secuencia(n, m, H, C, V, V3, tupla, list(sec))
                        except N.Falla:
                            est['cadena imposible (D6 último con mu = 2)'] += 1
                            if prediccion(list(sec), [1, 1, 1], mu):
                                est['DISCREPANCIA en la cadena'] += 1
                            continue
                        err, usa = N.control_completo(P, sol, H, C, V, V3)
                        pred = prediccion(list(sec), P[n - 1], mu)
                        est['permutaciones'] += 1
                        est['válidas' if not err else 'inválidas'] += 1
                        if pred != (not err):
                            est['DISCREPANCIA'] += 1
                            print('DISCREPANCIA', (n, m, H, C, V, V3), sec, pred, err[:3], flush=True)
                        if not err:
                            e2, _, _ = N.verificar_reglas(P, n, m, H, C, V, V3, unidad=False)
                            est['sin unidad rechazada' if any('pureza' in x for x in e2) else 'SIN UNIDAD ACEPTADA'] += 1
                        else:
                            for x in err:
                                est['motivo: ' + x.split(' en ')[0].split(' %')[0][:40]] += 1
    for k, v in sorted(est.items()):
        print(k, v)


if __name__ == '__main__':
    main()
