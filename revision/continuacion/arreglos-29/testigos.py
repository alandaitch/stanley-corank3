"""Verifica el teorema sobre los testigos de realizabilidad, con 20 vectores de pesos al azar cada uno."""
import pickle, random
from trop import analyze, h_dual
targets, found, witness = pickle.load(open('realiza_out2.pkl', 'rb'))
random.seed(3); tot = bad = 0
for key, ap in witness.items():
    for _ in range(20):
        a = [random.randint(1, 5) for _ in ap]
        R = analyze(ap, a)
        h, r = h_dual(R['blocks'], a)
        ok = R['pure'] and R['max_eq_regions'] and R['lcm_ok'] and R['hilb'][:len(h)] == h and sum(R['hilb'][len(h):]) == 0
        tot += 1; bad += (not ok)
print('testigos', len(witness), 'casos', tot, 'fallas', bad)
for k in sorted(targets):
    print(k, found.get(k, 'NO'), targets[k], witness.get(k))
