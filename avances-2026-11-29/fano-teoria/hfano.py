# h(Fano, 2^p): coeficientes de K_N/(1-y)^3. Imprime la primera falla de h_j = C(j+2,2).
L = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
a = [2**p for p in range(7)]
n = 127
K = [0]*(n+1); K[0] = 1
for l in L: K[n-sum(a[i] for i in l)] -= 1
for p in range(7): K[n-a[p]] += 2
K[n] -= 8
h = K[:]
for _ in range(3):
    for j in range(1, n+1): h[j] += h[j-1]
print("masas de rectas", sorted(sum(a[i] for i in l) for l in L))
print("primer j con h_j < C(j+2,2):", next(j for j in range(n) if h[j] != (j+2)*(j+1)//2))
print("h_124..127:", h[124:128], " suma:", sum(h[:125]))
