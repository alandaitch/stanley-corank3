"""Control: multicomplejo_rapido (construccion.py) arma el mismo conjunto que multicomplejo (../punto-arriba).
300 pilas al azar con pisos de grosor 1 a 3 y composiciones al azar."""
import os, sys, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construccion import multicomplejo_rapido, multicomplejo

if __name__ == '__main__':
    rng = random.Random(1)
    iguales = 0
    for t in range(300):
        capas = []
        W = rng.randint(4, 25)
        for f in range(rng.randint(1, 5)):
            d = rng.randint(2, min(6, W))
            cuts = sorted(rng.sample(range(1, W), d - 1))
            comp = [b - a for a, b in zip([0] + cuts, cuts + [W])]
            tau = rng.randint(1, 3)
            capas.append((comp, tau))
            W -= tau
            if W < 3:
                break
        iguales += multicomplejo_rapido(capas) == multicomplejo(capas)
    print('pilas al azar:', 300, '| conjuntos iguales:', iguales)
