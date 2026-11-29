# El perfil pendiente del catálogo: n = 11, K = 5, cinco rectas secundarias de masa 5 (b' = 0).
# Pila a mano con dos pasos finos de dos rectas de masa 5. Verificación contra h.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_from_hist, nested_ok
pisos = [(1, [4, 4, 2]), (1, [3, 1, 3, 2]), (2, [3, 3, 1]), (2, [3, 1, 1])]
h = target_from_hist(11, [5] * 6)
r = {"pisos": pisos, "anida": all(nested_ok(a[1], b[1], b[0]) for a, b in zip(pisos, pisos[1:])),
     "verificador": check_ideal(stack_ideal(pisos), h)[1], "h": h}
print(json.dumps(r)); open("pendiente_a_mano.log", "w").write(json.dumps(r) + "\n")
