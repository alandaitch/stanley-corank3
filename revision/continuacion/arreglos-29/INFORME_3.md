# Informe 3: revisión de "4 bis. Complementos" y de `RESULTADO.md`

Fecha: 29 de noviembre de 2026. Revisor: IA independiente (revisor 3). Ningún humano revisó este informe.
Rutas relativas a la carpeta base. Código propio con prefijo `r3_` en esta carpeta.

## 0. Tabla de veredictos

| # | Enunciado | Veredicto | Cómputo propio |
|---|---|---|---|
| C1 | Reformulación en coordenadas (PG, bloques, vértice) | **probado** salvo dos detalles de redacción (ver 1) | 1.500 arreglos PG, 294 bloques: 0 fallas |
| C2 | Corolario de bosques de ternas (coordinador) | **probado salvo detalles**: el argumento breve omite una familia de hiperplanos y el caso de 3 puntos. Prueba completa en 2 | 500 bosques: 500 de 500 |
| C3 | Enunciado sin PG (coordinador) | **probado salvo detalles**: la frase "los Pasos 1 a 6 no usan PG" es falsa al pie de la letra (Paso 2 usa PG dos veces). El arreglo es simple. Prueba completa en 3 | 1.000 arreglos sin PG: 1.000 de 1.000 |
| A | Teorema A de `RESULTADO.md` (Lemas 1, 2, 3) | **probado** | igual que C3 |
| B′ | Criterio `Φ_A = Φ_N` ⇒ certificado | **probado** | familias H y E2 |
| F | Teorema F y Corolario F | **probado** | igual que C2 |
| C | Teorema C y Corolario C | **probado** | 60 de 60 |
| U | `U_{3,m}` con ápices `(p, −p)` | **probado** | `m = 4..9`: 6 de 6 |
| H | Teorema H (rectas reales con tres pendientes) | **probado**: los detalles se completan (ver 5) | 60 de 60 (`Φ_A = Φ_N` y Hilbert = `h`) |
| D | "Colineal ⟺ concurrente" falso sin PG (E2) | **confirmado** en la parte de concurrencia | `Φ_A` y Hilbert `(1,3,5,5,3,1)` coinciden |
| NF | No-Fano sin tipo universal | **probado** (también la Proposición 4.2 de `general`, que usa) | no rehecho |

## 1. C1

- `e_1, e_2, e_3` dan en `(x, y)` los rayos `(−1,0)`, `(0,−1)`, `(1,1)`: oeste, sur, noreste. Correcto.
- PG: `d_j = c_{p',j} − c_{p,j}` distintos ⟺ `d_1 − d_3`, `d_2 − d_3`, `0` distintos ⟺ `Δx ≠ 0`, `Δy ≠ 0`, `Δx ≠ Δy`. Correcto.
- Bloque. Por Hechos 1 y 2, las tres rectas pasan por `v` con rayos de direcciones distintas. Entonces `E = v + (a,0)`, `N = v + (0,b)`, `SO = v − (c,c)`, con `a, b, c > 0`.
  Eso da las tres condiciones y `v = (x_N, y_E)`. Recíproca: con las condiciones, `v = (x_N, y_E)` está en el rayo oeste de E, el sur de N y el noreste de SO.
- Par `(N, E)`: órdenes opuestos. Pares `(SO, N)` y `(SO, E)`: órdenes iguales. Correcto.
- Detalle 1: "problema lineal" no basta. Hay que evitar ternas no deseadas: son condiciones `≠`, no desigualdades.
- Detalle 2: `2m − 3` cuenta `2m` coordenadas menos traslación (2) y escala positiva (1). El texto no lo dice.
- La reformulación usa PG. Sin PG falla (ejemplo E2).
- Cómputo (`r3_c1c2.py`): para cada terna de ápices, criterio contra concurrencia exacta. 0 diferencias.

## 2. C2: prueba completa

Hipótesis extra necesaria: `N` tiene 4 puntos o más. Con una sola terna y 3 puntos, `N` tiene rango 2.

Construcción. Colocá las ternas en orden. Si `T_i` comparte el punto `c` (ya colocado), elegí un rol para `c` y parámetros `t, t', t'' > 0` como en el texto.
Si `T_i` no comparte puntos, elegí `v ∈ R^2` libre y tres parámetros positivos. Colocá los puntos sueltos al final, cada uno con `(x, y)` libre.
El orden de los sueltos no importa: no están en ternas.

Cada coordenada nueva es afín en los parámetros nuevos. En cada rol, `x`, `y` y `x − y` de cada punto nuevo dependen de algún parámetro nuevo. (Revisé los 3 roles y el caso libre.)

Coincidencias posibles al agregar un paso, con `o` un punto viejo:
1. Falla de PG entre nuevo y viejo `o ≠ c`: `x_n = x_o`, `y_n = y_o` o `x_n − y_n = x_o − y_o`. Hiperplano propio.
2. Falla de PG entre nuevo y `c`, o entre dos nuevos: imposible. Las desigualdades estrictas de C1 la excluyen.
3. Terna nueva con dos puntos nuevos y un viejo `o ≠ c`: las rectas nuevas se cortan solo en `v`. Pide `L_o ∋ v`.
   Con PG, son cuatro rectas por `v`: imposible por el Hecho 2. Además, `v` recorre un rayo de `L_c` y `L_o` lo corta una vez: hiperplano propio.
4. Terna nueva con un punto nuevo `n` y dos viejos `o_1, o_2 ≠ c`: pide `L_n ∋ w`, con `w` el cruce fijo de `o_1, o_2`.
   Eso pide `x_n = w_x`, `y_n = w_y` o `x_n − y_n = w_x − w_y`. Hiperplano propio. **El argumento del texto no nombra esta familia.** No son condiciones de PG, porque `w` no es un ápice.
5. Terna con `n` nuevo, `c` y otro viejo `o`: `L_n ∩ L_c = {v}`. Se reduce al caso 3.
6. Tres puntos nuevos (caso libre): es la terna pedida.

Fuera de una unión finita de hiperplanos propios, el ortante abierto tiene puntos. Con PG, los bloques de 3 son exactamente las ternas. Los demás pares son bloques de 2 (Hecho 1).
La prueba del Teorema F de `RESULTADO.md` hace lo mismo con los funcionales `Ψ_ρ`. La revisé completa, incluido el argumento del nodo mediano. Es correcta.

Cómputo (`r3_c1c2.py`, `r3_log_c1c2.txt`): 500 bosques con la receta, de 3 a 9 puntos, 810 ternas, parámetros racionales al azar.
PG en 500. `N_A` igual al bosque en 500. Teorema (Hilbert por suma alternada, puro, artiniano) en 500. Hilbert = `h` del dual de `(N, a)` por conteo de bases en 500. Pesos 1 o 2.

## 3. C3 y Teorema A: revisión paso por paso

Afirmación del coordinador: "los Pasos 1 a 6 no usan PG". Revisión:
- Paso 1: no usa PG.
- Lema de cruce: usa PG ("las constantes son distintas"). Sin PG, si `c_q` está en el rayo, las dos constantes coinciden. Después del corte el rayo sigue **sobre** `L_q`, no en un sector.
  Versión correcta: un punto que se mueve en dirección `−e_j` sale del sector `j` a lo sumo una vez. Fuera del sector `j` queda en un sector fijo o sobre el rayo `−e_j` de `q`.
- Paso 2: usa PG dos veces. (a) El lema. (b) "Si `u` es el ápice, ninguna otra recta pasa por `u`": falso sin PG.
  Arreglo: si `L_q` no contiene a `e`, pasa por a lo sumo un extremo (un rayo transversal corta la recta de `e` una vez; si `L_q` pasa por los dos extremos, `e` está en su rayo `−e_j`).
  Las rectas por `u'` tienen a `e` en el sector `j`. Las rectas por `u` lo tienen en un sector `≠ j`. Las rectas que contienen a `e` no cuentan.
  Sale `s(e)_j = s(u)_j` y `s(e)_i = s(u')_i`. El Lema 2 de `RESULTADO.md` prueba lo mismo de otro modo. Lo revisé: correcto.
- Paso 3: no usa PG. La clausura de `F` es una intersección de sectores cerrados, cerrada por mínimos.
- Paso 4: no usa PG.
- Paso 5: no usa PG. Las celdas son intersecciones de sectores y rayos: convexas. El complejo es poliedral. Los rayos tienen direcciones no opuestas: ninguna región contiene una recta.
- Paso 6: no usa PG.
- Artiniano: `∩_p S̄_i(c_p) = S̄_i(c*)`. Su vértice `c*` está en `S̄_i` de toda recta. Es un vértice: salen de él dos rayos de direcciones distintas. `s(c*) = (s_i, 0, 0)` en el orden de `i`. Si `s_i = 0`, todas las rectas pasan por `c*`: excluido.
- Nivel: `|s(F)| = n` y `|s(e)| = n − a(P_e) < n`. La última diferencial de `F ⊗ k` es cero. `Tor_3` vive en grado `n`.

Teorema A de `RESULTADO.md`. Revisé el Lema 1 (cono de recesión), el Lema 2 (afirmación por el borde de `S̄_i(c*)`, casos de dimensión 0, 1, 2) y el Lema 3.
En el Lema 3 controlé las inclusiones de conos, la tabla de reglas, los nueve pares `J(D, D')` y la dualidad de Alexander. Observación menor: en los pares 7, 8 y 9 el argumento correcto es "el sector abierto es abierto", no "un punto más alto está en el sector". El texto ya lo dice así. Sin errores.

Cómputo (`r3_c3.py sinpg`, `r3_log_sinpg.txt`): 1.000 arreglos en la grilla `{0,…,3}^2`, de 3 a 7 rectas, pesos 1 a 3. 982 sin PG, 460 con rectas repetidas. Se descartaron 154 concurrentes.
Celdas con código propio. Resultado: etiqueta de arista = máximo de extremos, artiniano, Hilbert = suma alternada, puro de grado `n − 3`, cantidad de máximos = `β`. 1.000 de 1.000 en cada control.

## 4. B′, C, U

- B′: `K_A(1) = 0` por `χ(X) = 1`. `K_N(1) = 0` por la definición de `β`. Correcto. La recíproca con `a_p = 2^p` también.
- C: rehice una fila de la tabla (`A_i, C_k`). El cruce `(g_k + y_i, y_i)` es correcto. El argumento de coincidencias es completo. La prueba vale con `X, Y, G` reales.
- U: trivial y correcto.
- Cómputo (`r3_c3.py fam`, `r3_log_fam.txt`): C con clases de 1 a 3 puntos, PG y bloques exactos, Hilbert = `h` con 2 vectores de pesos: 60 de 60. U con `m = 4..9`: 6 de 6.

## 5. H: los detalles se completan

Detalle pendiente del autor: la lista de celdas acotadas. La completé así.
- Revisé los cortes de los 9 rayos por pares de clases. Sólo hay cortes en la ventana `|x|, |y| ≤ 2μ` y en los haces. Hace falta `R > 2μ`; el texto pide `R > 3μ`.
- Sobre `x = R` sólo hay ápices `A_i`. El rayo noreste de `C_k` corta `x = R` en `y = R − g_k > y_s`. Ningún otro rayo toca la semirrecta.
- Los vértices de ventana de `A_i` están todos en su rayo oeste. Los de `B_j`, en su rayo sur. Los de `C_k`, en su rayo noreste. Entonces cada punto tiene tantas aristas acotadas con `P = {p}` como vértices de ventana.
- El haz da la suma telescópica `[A_1…A_s]`. Con una clase de un punto queda `+[{p}]`.
Con eso `Φ_A = Φ_{N^h}`. Para el Corolario H hace falta `X, Y, G` reales; la prueba no usa enteros.
Cómputo: 60 de 60 con `Φ_A = Φ_{N^h}` y Hilbert = `h` (rectas largas incluidas en el conteo de bases).

## 6. Negativas

- E2: mi `Φ_A` es `[pqr] + [pqr'] − [pq] + [rr'] − [r] − [r']`. La función de Hilbert con pesos `(2,1,3,2)` es `(1,3,5,5,3,1)`. Coincide con el texto. No controlé aparte la parte "colineal" (convención min).
- NF: revisé el Lema 4.1 y la Proposición 4.2 de `general`, y el argumento de los emparejamientos. Correctos.

## 7. Archivos

| Archivo | Contenido |
|---|---|
| `r3_comun.py` | Celdas, etiquetas, `Γ_A`, suma alternada, `h` del dual por bases |
| `r3_c1c2.py`, `r3_log_c1c2.txt` | C1 y C2 |
| `r3_c3.py`, `r3_log_sinpg.txt`, `r3_log_fam.txt` | Sin PG, E2, U, C, H |
