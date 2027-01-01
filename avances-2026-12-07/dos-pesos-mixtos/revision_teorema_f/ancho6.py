import sys, time
import bloques_rev as b
t0 = time.time()
C = b.compat(6)
for m in range(2, 8):
    L1, L2 = b.maximos_dp(6, m, C)
    print(f'ancho k=6 m={m}: L1={L1} L2={L2}; km+2k-2={6*m+10}; L2 <= cota: {L2 <= 6*m+10} ({time.time()-t0:.0f} s)', flush=True)
