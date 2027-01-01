5 de diciembre de 2026. Revisor adversarial: Claude Sonnet 5.5 (Anthropic). Ningún humano revisó este texto.

# Revisión independiente de `homogeneo/RESULTADO.md` (secciones 1 a 7)

Carpeta: `avances-2026-12-05/homogeneo/`. Todos los programas son propios. No usé ni importé los del autor.
Leí los programas del autor después de escribir los míos. Solo comparé números.

## 0. Veredicto

- Las pruebas de las Proposiciones E, P y PQ, y de los Lemas I y D, son correctas. Hay reparos menores de redacción.
- Los cómputos de A, B (sin primer punto obligado), C, D y E se reproducen con números idénticos a los del autor.
- **El Teorema RH7 es incorrecto como está escrito para `|R| = 7` con un punto de peso distinto.**
- La fila pendiente de la tabla de §5 (7 puntos, primer punto obligado) no está vacía. Tiene **105 casos sin orden**.
- Esos 105 casos forman **10 clases** de isomorfismo (patrón, punto distinguido).
- En una clase, con el punto distinguido más liviano que los otros seis, ningún `(σ, ω)` cumple `(F)`. Con el Lema N de `RF`, eso es un contraejemplo al enunciado (con pila `(P1)`).
- RH7 vale con `|R| ≤ 6` y un punto distinguido. Vale con `|R| = 7` solo si los siete pesos son iguales.
- El autor ya tiene los 105 casos en `exhaustivo_k7.log` y en `k7_primero_sin_orden.txt`. El texto de RESULTADO.md no los incorpora.

## 1. Veredicto por ítem de prueba

### 1. Proposición E y (E1), (E2), (E3): correcta

- Los casos borde están bien. Con `s = k − 1`, `T_k = ∅` y (E1) es trivial.
- Los lugares de `T ∩ T'` no cambian la resta. La prueba de (E1) ⇔ (E3) los ignora con razón.
- (E1) ⇔ (E2) usa conjuntos, no multiconjuntos. Los empates `p_i = p'_i` quedan cubiertos.
- Los puntos libres no aparecen en ningún `T_s`. Van en cualquier lugar de `ω`.
- Los fantasmas son lugares con un solo par. Entran como cualquier otro lugar.
- El peso de `r_1` no entra. La etapa `s` solo tiene fichas `r_t` con `t > s ≥ 1`, y la ventana es `a(r_{s+1})` con `s + 1 ≥ 2`.
- Control: 10.866 ternas (patrón, `σ`, `ω`). (E1) por definición coincide con el proceso de partículas en todas. Ver `revision_homogeneo_lemas.log`.

### 2. Proposición P: correcta, con un reparo de redacción

- La cuenta del cambio de `e_s` es exacta. Es `[s ∈ S(u)] − [s + 1 ∈ S(u)]`.
- La frase sobre "un mismo sitio" es verdadera, pero la razón escrita no es la directa.
- La razón directa: un `+1` en `s` pide `s ∈ S(u)`. Un `−1` en `s` pide `s ∉ S(u)`. No pueden coincidir.
- Falta decir que dos tramos distintos tienen finales distintos y comienzos distintos. Eso hace que el disparo simultáneo esté bien definido.
- El sitio `q` de un tramo cumple `q ≤ k − 1`, porque `T_k = ∅`. Está implícito.
- Reparo extra: "los sitios intermedios no importan" vale solo con pesos iguales. Ver ítem 3.

### 3. Observación PQ: correcta, es exactamente `(F)`

- Con `B_s(A)` = peso de las fichas de la etapa `s` en `A`, vale `e_s = B_s − B_{s+1}`.
- El par `(r_s, r_t)` suma `a(r_t)` a `e_s` y resta `a(r_t)` a `e_{s−1}`. Es un paquete de `s − 1` a `s`.
- Al final `e_s = a(r_{s+1})`. Es la capacidad. Está bien.
- Reparo: con pesos distintos, un lugar con pares en las etapas `s` y `s + 1` cambia el sitio `s` en `a(r_t) − a(r_{t'})`. Ese valor no es 0.
- La legalidad se mide después del disparo completo, no paso a paso. La nota no lo dice.
- Control: 10.866 ternas con pesos al azar. (F) literal coincide con el modelo de paquetes en todas.
- El enunciado con el Lema N lleva las hipótesis (N1) y (N2) de `RF`. La nota las nombra. Está bien.

### 4. Lema I: correcto

- El conteo es válido. Con el sitio `q` vacío, `|T_q ∩ A| = |T_{q+1} ∩ A|`.
- Quedan `n + 1` lugares sin disparar con `q` y `n` con `q + 1`. Alguno tiene `q` y no `q + 1`.
- La nota escribe esa conclusión en una línea. Conviene agregar "por cardinalidad".
- El caso `q = k − 1` funciona. Hay un lugar con `k − 1`, y `k` nunca está en un `S(u)`.
- Si `S(u)` es un intervalo, `S(u) = [p, q]` y tiene un solo salto.
- Control: 1.500 pares (patrón, `σ`) con todo `S(u)` intervalo. La regla "menor sitio vacío" nunca se traba.

### 5. Lema D y Corolario D1: correctos

- Los lugares nuevos no están en ningún `T'_s`. Insertarlos no cambia las transiciones viejas.
- Un prefijo de `ω` restringido a los lugares viejos es un prefijo de `ω'`.
- `|A⁺| = |B⁻| + 1`, porque `|T_1| = k − 1` y `|T_2| = k − 2`.
- `B⁻` solo tiene lugares viejos. Los nuevos alojan un único par `(v, t)`, y por eso caen en `A⁺`.
- El lugar del par `(v, x)` siempre está en `A⁺`. No puede alojar un par `(x, t')`.
- El enunciado del Lema D es relativo a un `ω'` dado. La nota lo admite en §9. Conviene decirlo en el enunciado.
- Corolario D1: correcto. Un lugar viejo de `A⁺` aloja `(v, t)` y otro par. Entonces `(v, t)` es fusionado. `v` tiene a lo sumo uno.
- Control del Lema D: 3.000 casos con `k` de 4 a 6. El criterio "ningún hueco con dos viejos" coincide con la existencia en 3.000 de 3.000 (2.300 verdaderos, 700 falsos).
- Control de D1: 150 patrones (125 con fusión). Con los 33.960 órdenes `σ` probados, 0 quedan sin `ω`.

### 6. Observación de §4.4 y simetría de §2: correctas, con un reparo

- La simetría es correcta. El complemento de un segmento inicial es un segmento final.
- El primer lugar dispara con todos los sitios vacíos. Todo tramo tiene `p = 1`. Hay un solo tramo `[1, q]`.
- Reparo: "primer lugar" debe ser "primer lugar que aloja algún par". Un punto libre de `L` puede ir primero en `ω`.
- Lectura sobre los puntos de `σ`: los `q` primeros puntos son el primer punto de cada par del lugar. Los segundos puntos son posteriores a `q`. Es correcto.
- Control: 4.500 órdenes `ω` válidos al azar. 0 fallas en el primer lugar y 0 en el último.

### 7. Argumento "alcanza con las extensiones": correcto

- Todo patrón de 7 puntos restringido a 6 puntos es un patrón de 6 puntos.
- Con una permutación que fija el punto 7, el patrón pasa a extender un representante exacto.
- Cada par `(i, 7)` va a un lugar sin `i`, con lugares distintos para pares distintos, o abre un lugar nuevo. El texto lo dice ("que no toca a 7").
- Control propio: 244.134 patrones de 6 puntos forman 524 órbitas. Mismo número que el autor.
- Control del método en tamaño menor: las 16.872 extensiones de los 11 representantes de 5 puntos alcanzan las 524 órbitas.
- Con 524 representantes salen 9.901.639 extensiones. Mismo número que el autor.

### 8. Enunciado y prueba del Teorema RH7: incorrecto para `|R| = 7`

- El uso de la Proposición E y del Lema de fichas es correcto. El peso de `r_1` queda libre.
- El problema está en un paso: "por la tabla, hay un orden `σ` con ese primer punto". La tabla tiene la fila `PENDIENTE`.
- Esa fila existe en el cómputo y no es 0. Hay **105 casos (patrón, primer punto) sin orden**. Detalle en B.
- Con `|R| ≤ 6` la fila es 0. La prueba vale. Se cubren 1.464.804 casos con `k = 6`.
- Con `|R| = 7` y siete pesos iguales no hace falta primer punto. Hay orden en las 9.901.639 extensiones. Vale.
- Con `|R| = 7` y un punto distinto, la prueba no cierra. Y en una clase el resultado es falso (ver §3 de este informe).
- Hipótesis sobre `L`: hace falta `|L| ≥ 2`. Cada etapa necesita al menos 2 clases en la escalera. Es parte de "`L` es una recta", pero conviene escribirla.
- Una matroide simple `N` de rango 3 y `R ≠ ∅` también están implícitas.

## 2. Resultados A a E

Logs en esta carpeta. Los programas se listan en §5.

### A. Todas las particiones, `k = 4, 5, 6`

Orden `σ` y `ω` con (E1) por restas de cardinales sobre segmentos iniciales. Cada orden hallado se controla de nuevo con conjuntos `T_s`.

| `k` | Patrones | Sin orden | Casos (patrón, primer punto) | Sin orden con primer punto |
|---|---|---|---|---|
| 4 | 8 | 0 | 32 | 0 |
| 5 | 332 | 0 | 1.660 | 0 |
| 6 | 244.134 | 0 | 1.464.804 | 0 |

- Los conteos 8, 332 y 244.134 coinciden con el autor.
- Controles por definición que fallaron: 0 en los tres tamaños.
- Intentos de `σ` por patrón en orden lexicográfico: promedio 2,17 y máximo 49 con `k = 6`.
- Logs: `revision_homogeneo_A.log` (`k` = 4 y 5), `revision_homogeneo_A6.log`.

### B. `k = 7`

Método propio: órbitas de 6 puntos por dos generadores, extensiones, búsqueda en C++.

- Órbitas: 11 con 5 puntos y 524 con 6 puntos. Log: `revision_homogeneo_orbitas.log`.
- Extensiones probadas: **9.901.639**.
- Sin primer punto obligado: **0 sin orden**. Intentos promedio 1,15, máximo 36.
- Con cada primer punto obligado: 69.311.473 casos, **105 sin orden**. Reparto por punto, en mi numeración: 0, 0, 1, 4, 3, 15, 82.
- Controles por definición que fallaron: 0 en las dos corridas.
- Control cruzado: el programa en C++ con `K = 6` sobre los 11 representantes de 5 puntos da 16.872 extensiones y 0 fallas. El mismo número que el generador en Python.
- Logs: `revision_homogeneo_k7.log` (primera corrida), `revision_homogeneo_k7_fallas.log` (segunda corrida, mismo resultado, con volcado de fallas).
- Los 105 casos están en `revision_homogeneo_fallas7.log`. Coinciden en número con `k7_primero_sin_orden.txt` del autor.
- Los 105 casos forman 10 clases de isomorfismo (patrón, punto distinguido). Ver `revision_homogeneo_clases7.log`.
- Todas las clases tienen 9 lugares. Seis lugares con 2 pares y tres lugares con 3 pares. Todo lugar es una fusión.

Clase 0, con puntos 0 a 6 y punto distinguido 0:
`{01 23} {02 13} {03 12} {04 56} {05 46} {06 45} {14 25 36} {15 26 34} {16 24 35}`.
Es el etiquetado canónico. Los logs de pesos usan el representante de la corrida, donde el punto distinguido es el 3.

**Pesos distintos en las 10 clases.** Un punto pesa `x`. Los otros seis pesan `w = 12`. Busco `(σ, ω)` con `(F)` sobre los 5.040 órdenes `σ`, con `x` de 1 a 36 y 48, 60, 120, 600.
- Clase 0: **ninguna solución para `x` de 1 a 11**. Con `x = 12` y `x ≥ 13` hay solución, pero con el punto distinguido nunca primero.
- Clases 1 a 9: hay solución para los 40 pesos probados. El punto distinguido nunca va primero.
- Control literal de la clase 0, con `(F)` por su definición (sumas de pesos de fichas), sin el modelo de paquetes:

| `x` | `σ` con orden `ω` que cumple `(F)`, de 5.040 |
|---|---|
| 1 | 0 |
| 11 | 0 |
| 12 | 1.368 |
| 13 | 216 |

- Logs: `revision_homogeneo_pesos.log`, `revision_homogeneo_literal_x11.log`, `revision_homogeneo_literal_otros.log`.

### C. Control de punta a punta

La geometría se arma con rectas: `L`, las rectas de 3 puntos `{r_i, r_j, u}` y el resto de pares como rectas de 2 puntos. Las clases de cada etapa son las rectas por el punto borrado. Se ordenan por el lugar de la recta en `ω`.

- 6.000 instancias con `|R|` de 4 a 7 (1.523, 1.522, 1.440 y 1.515).
- 4.705 con al menos una fusión. 3.886 con 3 fusiones o más. 3.965 con fantasmas. 3.654 con puntos libres. 1.205 con un peso de `L` de 10.000 o más.
- `|L| ≥ 2` siempre. Pesos de `R` iguales salvo el primero de `σ`. Pesos de `L`: seis regímenes, incluso separados (cada uno mayor que la suma de los anteriores más `a(R)`), empates y escalas de 1 a 10⁶ × 9.
- Lema 4 entre etapas seguidas, con las composiciones: **6.000 de 6.000 pasan**. 190.148 cortes controlados.
- Multicomplejo `Γ ⊂ ℕ³` completo en **600 instancias** de masa total hasta 17. Cinco controles:
  - anidamiento directo `E_{s+1} ⊆ E_s` por conjuntos;
  - `Γ` ideal de orden;
  - todo maximal de grado `n − 3`;
  - conteo por grado igual a `h`;
  - `h(1)` igual al número de bases.
- Las 600 pasan las cinco. El Lema 4 y el anidamiento directo coinciden en todas.
- `h` sale del polinomio de Tutte por conjuntos de puntos que generan: `T(1,x) = (x−1)^{-3} Σ Π (x^{a_p} − 1)`. No usé la fórmula por rectas.
- Limitación: las 6.000 instancias salen de un muestreo. No incluyen las clases de la parte B, que son raras (105 de 69 millones).
- Log: `revision_homogeneo_C.log`.

### D. Control negativo

- Lema 4 con `ω` al azar: **1.139 de 1.489** fallan.
- Lema 4 con un peso de `R` cambiado (no el primero): **1.047 de 1.500** fallan.
- `Γ` con `ω` al azar: 339 de 582 fallan alguna de las cinco pruebas.
- `Γ` con un peso de `R` aumentado en 1: 333 de 600 fallan alguna prueba.
- Lo que no falla es esperable. Un `ω` al azar a veces sigue siendo válido, y un cambio de peso a veces conserva `(F)`.
- En esos casos negativos, el Lema 4 y el anidamiento directo siguieron coincidiendo.
- Log: `revision_homogeneo_C.log`.

### E. Plano afín de orden 3

`R` = `AG(2,3)`, 9 puntos. `L` = recta del infinito, 4 lugares. Entrelazado de multiconjuntos.

- Búsqueda completa: los 9! = 362.880 órdenes `σ` por los 24 órdenes `ω`. Son 8.709.120 pares.
- **Pares con (E1) completo: 0.** No existe `(σ, ω)`.
- Con `r_1` fijo (las traslaciones son transitivas): 967.680 pares. También 0.
- Lo mejor: 7 de 8 transiciones. Lo alcanzan 55.296 pares en la búsqueda completa.
- Control positivo: 1.494 pares (patrón, `σ`) con `k` = 4 y 5. El verificador de multiconjuntos coincide con la biblioteca en todos (1.417 con orden, 0 discrepancias).
- Logs: `revision_homogeneo_E_completo.log`, `revision_homogeneo_E_r1fijo.log`.

### Controles de lemas (ítems 1 a 6)

- Proposición P, simetría y PQ: 10.866 ternas (patrón, `σ`, `ω`). 0 discrepancias.
- Lema I: 1.500 pares con `S(u)` intervalos. 0 trabas.
- Lema D: 3.000 casos. 0 discrepancias.
- Corolario D1: 150 patrones, 33.960 órdenes `σ`. 0 sin `ω`.
- Observación 4.4: 4.500 órdenes `ω` válidos. 0 fallas.
- Log: `revision_homogeneo_lemas.log`.

## 3. Errores e imprecisiones, con corrección sugerida

1. **Teorema RH7 (§0 y §5): incorrecto para `|R| = 7` con un punto de peso distinto.**
   - Estado actual: "Probado por cómputo".
   - Dato: 105 casos (patrón, primer punto) sin orden, en 10 clases. El autor los tiene en `exhaustivo_k7.log`.
   - Contraejemplo al enunciado: clase 0, punto distinguido con peso 1 a 11 y seis puntos de peso 12. Hace falta que `L` tenga los 9 puntos de los 9 lugares, sin fantasmas, y pesos de `L` separados.
   - Con (N1) y (N2), el Lema N de `RF` pasa de "no hay `(F)`" a "no hay pila `(P1)` en 1 eje". Releí la prueba del Lema N paso a paso y la encuentro correcta.
   - Corrección: enunciar RH7 así. "`|R| ≤ 6` y pesos iguales salvo uno. O `|R| = 7` y pesos iguales."
   - Agregar la clase 0 como contraejemplo a la versión "salvo uno".
   - La Conjetura A literal no queda refutada. El contraejemplo prueba que no hay pila `(P1)`. Podría haber otra pila.
2. **Fila PENDIENTE de la tabla de §5.** Reemplazar por 69.311.473 casos y 105 sin orden. Corregir también `PENDIENTE_REVISION` y `PENDIENTE_K14`.
3. **§6, "Si vale, el Teorema RH7 vale para todo `|R|`".** HI da solo el caso de pesos todos iguales. Para "salvo uno" hace falta la versión con primer punto obligado. Esa versión falla con 7 puntos.
4. **§6, caso particular de `R` unitario.** Sigue bien: pesos todos iguales.
5. **§3.1 vs §3.3.** "Los sitios intermedios no importan" vale con pesos iguales. En §3.3 hay que decir que los sitios intermedios cambian y que la legalidad se evalúa al terminar el disparo.
6. **§3.2, frase sobre "un mismo sitio".** Reescribir con la razón directa: `s ∈ S(u)` contra `s ∉ S(u)`. Agregar que dos tramos distintos tienen sitios de origen y de destino distintos.
7. **§4.1, conteo.** Agregar "como hay `n + 1` lugares con `q` y `n` con `q + 1`, alguno tiene `q` y no `q + 1`".
8. **§4.4.** Decir "primer lugar que aloja algún par".
9. **Enunciado del Lema D.** Poner "dado un `ω'` válido" en el enunciado.
10. **Hipótesis de RH7.** Escribir `|L| ≥ 2`.
11. **`validar_homogeneo.py`.** Cuando no halla orden, imprime y sigue (`continue`). Con 3.000 instancias al azar no toca los 105 casos. Ese control no podía detectar el problema.
12. **Cifras.** Confirmadas: 8, 332, 244.134, 524 y 9.901.639. Confirmados los ceros del primer punto con 4, 5 y 6 puntos. No repetí la validación del autor (`validacion.log`). Mis 600 ideales son otra muestra.

## 4. Qué no pude verificar

- El Lema de fichas completo. Mi control C verifica el Lema 4 y el conjunto `Γ` directamente. No pasa por el Lema de fichas. Eso cubre su conclusión en las instancias muestreadas, no su prueba. La prueba de `RESULTADO_4.md` la leí y la encuentro correcta.
- El Lema N de `RF`. Leí la prueba. No repetí una búsqueda directa de pilas con órdenes de clase arbitrarios para la clase 0. Ese espacio es demasiado grande.
- "Para todo peso de `L`". Probé muestras con seis regímenes de pesos, no todos los pesos.
- Los pesos de la clase 0 con otros cocientes `x / w`. Probé `x` entero con `w = 12`. Un solo valor basta para el contraejemplo.
- Para las clases 1 a 9, la existencia de solución para todo `x`. Probé 40 pesos. No hay prueba.
- La evidencia de §6: 1-factorizaciones de `K_8`, `K_10`, `K_12`, patrones de 8 a 12 puntos, 14 puntos. No las repetí.
- Los ítems de §7 distintos del plano afín: sufijos mínimos, crecer hacia atrás, juego no confluente.
- Los resultados citados en §8 (`H4R`, `RF`, Teoremas T, G, D, P13) y la afirmación de novedad.
- El conteo de 6.240 factorizaciones.

## 5. Archivos creados

En esta carpeta:

- Programas: `revision_homogeneo_lib.py`, `revision_homogeneo_A.py`, `revision_homogeneo_orbitas.py`, `revision_homogeneo_ext.cpp`, `revision_homogeneo_C.py`, `revision_homogeneo_E.py`, `revision_homogeneo_lemas.py`, `revision_homogeneo_pesos.py`, `revision_homogeneo_literal.py`.
- Registros: `revision_homogeneo_A.log`, `revision_homogeneo_A6.log`, `revision_homogeneo_orbitas.log`, `revision_homogeneo_ext6.log`, `revision_homogeneo_k7.log`, `revision_homogeneo_k7_fallas.log`, `revision_homogeneo_fallas7.log`, `revision_homogeneo_clases7.log`, `revision_homogeneo_pesos.log`, `revision_homogeneo_literal_x11.log`, `revision_homogeneo_literal_otros.log`, `revision_homogeneo_C.log`, `revision_homogeneo_E_completo.log`, `revision_homogeneo_E_r1fijo.log`, `revision_homogeneo_lemas.log`.
- Este informe.

Cómo repetir (desde esta carpeta):

```
python3 revision_homogeneo_A.py 5 4
python3 revision_homogeneo_orbitas.py 6          # escribe revision_tmp/reps6.txt
clang++ -O2 -std=c++17 -DK=7 -o revision_tmp/ext7 revision_homogeneo_ext.cpp
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre revhomog -- ./revision_tmp/ext7 revision_tmp/reps6.txt 5 revision_tmp/fallas7.txt
python3 revision_homogeneo_C.py 6000 600 20261205
python3 revision_homogeneo_E.py completo
python3 revision_homogeneo_lemas.py 5
python3 revision_homogeneo_pesos.py revision_tmp/fallas7.txt 5
python3 revision_homogeneo_literal.py revision_tmp/fallas7.txt 11 12 6
```

Borré `revision_tmp/` al terminar. No modifiqué ningún archivo existente.
