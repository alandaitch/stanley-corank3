# Revisión de FRANJA.md

9 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [FRANJA.md](FRANJA.md) en su versión de 221 líneas. Los números de línea remiten a esa versión. La versión incluye la extensión a $m \ge 5$. No leí `franja.py`, `franja_alta.py`, `rsat_bandas.py`, `saturados.py` ni `bandas.py`. Tampoco leí sus registros. Escribí todo desde el texto de las notas. Mis programas y registros están en [revision_franja/](revision_franja/). Usé `barrido.factible` como modelo por punto. Usé z3 para la aritmética.

"Probado" indica una prueba a mano. "Comprobado" indica un cómputo finito.

## Dictamen

No hallé errores de prueba. Hallé una afirmación sin prueba: "DS′ o DS″" en la franja alta (E1). Stanley no cambia. Los demás hallazgos son de enunciado o de redacción. Reproduje todos los números de la §6.

| afirmación | dictamen | base |
|---|---|---|
| Lema del modelo, (N1) a (N4) | correcto | probado; comprobado con `factible` |
| Teorema de la franja, $m \ge 7$ | correcto | probado; 24.832.149 vectores y 71.329 cuadrículas |
| Teorema de la franja, $m = 5$ | correcto | probado; 161.158 cuadrículas |
| Corolario de la §3 | correcto | probado; ver O5 |
| Teorema de la franja alta: la cuadrícula | correcto | probado; 317.967 cuadrículas |
| Teorema de la franja alta: la aritmética | correcto | codificación z3 propia: `unsat` |
| Corolario de la §4 | correcto | ver O4 |
| La franja completa (Resultados y §5) | Stanley correcto; "DS′ o DS″" sin prueba | E1 y E2 |
| Números de la §6 | reproducidos | todos coinciden |
| La conjetura del residuo es falsa (§7) | correcto | los cuatro vectores |

## 1. Lema del modelo

Probado. Revisé las cuatro pruebas paso por paso.

- (N2). Vale $c_q \le \mu$. La suma de los $d_q$ es $\mu - 2 + 2\delta$. El paso a $v_q + t_q \le d_q$ es correcto.
- (N3). El mismo argumento vale con $e_r = p - c_r$.
- (N4). La cota $2C \le n(n - 1)$ da $\mu \le n + (\delta - 1)/p$. Las dos partes salen de allí.
- Línea 39. (N2) con $V_3 \ge 1$ da $\delta \ge \lceil (3 - \mu)/2 \rceil$. O17 da $\delta \ge 1 - \lfloor \mu/2 \rfloor$. Con $\mu$ par, la primera gana uno.

Comprobado con `lema_modelo.py`:

- **Exhaustivo.** Recorrí 17 pares: $n = 3$ con $m \le 15$, $n = 5$ con $m \le 13$, $n = 7$ con $m \le 9$. Llamé a `factible` en los 1.118 vectores que violan alguna cota. Ninguno es factible.
- **Al azar.** Tomé 25 vectores que violan, en cada par $(9, 9)$, $(9, 13)$ y $(9, 17)$. Ninguno es factible.
- **Agudeza.** (N2) y (N3) se alcanzan con igualdad en casi todo par. (N4) se alcanza en $n = 3$, $m = 7$ y en $n = 5$, $m = 11$.

Los filtros baratos de `factible` piden $\Delta \ge 0$ y $H + C \le n(n - 1)/2$. El primero es (N1). El segundo implica (N4). Así el barrido pone a prueba solo (N2) y (N3). La prueba a mano cubre las cuatro.

## 2. Teorema de la franja

Probado. Rehice la prueba caso por caso.

- (Y1) sale de (N2). (Y2) sale de (N1).
- Caso A. La cota $k \le p - 1$ usa (N4) como $\lceil (\mu - 3)/2 \rceil \le p - 1$. (B1) a (B6) valen como dice el texto.
- Caso B. Vale $\delta \ge 1$ y $V_3 \le 2\delta - 1$. B1 y B2 valen.
- $m = 5$. (N2) y $V_3 \ge 1$ dan $\delta \ge 1$ e $Y \le -1$. Así $k = 0$. La variante de B1 con un $D_2$ deja $c_F = 1$ y $v_F = 0$. (B4) queda $3 \le m - 2$. Vale $\varphi = 1$ por $c_F = 1$.

Comprobado con `franja_eleccion.py`. Implementé la elección y (B1) a (B6) de TEOREMA_R_SAT_BANDAS, §1. Armé cada cuadrícula con los bloques de TEOREMA_R_SAT. Las bandas siguen TEOREMA_R_SAT_BANDAS, §2. `verificador.py` controla las reglas para todo $w \ge a$, el conteo y las unidades.

| recorrido | vectores | fallas |
|---|---|---|
| (B1) a (B6), $n \le 41$, $m \ge 7$ | 24.832.149 | 0 |
| cuadrículas, $n \le 15$, $m \ge 7$ | 71.329 | 0 |
| (B1) a (B6) y cuadrículas, $n \le 41$, $m = 5$ | 161.158 | 0 |
| los 36 vectores de TEOREMA_R_SAT_BANDAS, §4 | 36 | 0 |

- Con $m \ge 7$: $k = 0$ en 21.121.045 vectores y $k \ge 1$ en 3.711.104. El mayor $k$ es 19, en $(41, 81, 0, 810, 0, 20)$.
- Casos con $m \ge 7$: A en 10.905.624, B1 en 278.046, B2 en 13.648.479.
- Con $m = 5$: $k = 0$ siempre. La variante con $D_2$ aparece en 8.854 vectores.
- Los 36 vectores caen en el caso A.

## 3. Teorema de la franja alta

**La cuadrícula.** Probado. Revisé las 15 filas de la tabla: zonas, ternas, verticales y clase. Revisé el orden. Con (O), cada $2a$ de una zona de $R$ enfrenta una celda no nula. Revisé las filas $H$ apiladas: cada $w$ enfrenta un $0$ y es pura. Revisé la cadena es: todo bloque termina en $S$, pues $s \ge \mu - 1 \ge 1$. La prueba no usa (N4).

Comprobado con `alta.py`. Implementé la elección, los pasos 1 a 7, (O), el orden y la columna libre. El verificador controla las reglas, el conteo y la unidad: solo se usa $n - 3$.

| recorrido | cantidad | fallas |
|---|---|---|
| cuadrículas, $n \le 17$, $m$ impar de 5 a $2n + 1$ | 317.967 | 0 |
| cuadrículas con orden al azar en cada clase, $n \le 11$ | 23.843 | 0 |
| cuadrículas con $\mu > n$, fuera de (N4), $n \le 11$, $m \le 41$ | 97.728 | 0 |
| cuadrículas con $u \in \{3\delta - 1, 3\delta\}$, fuera de (N3), $n \le 11$ | 2.075 | 0 |
| elección en cada vector, $n \le 41$ | 60.077.879 | 0 |
| caja con $\mu \le 41$, $\delta \le 20$ y $p - \delta = 0$ | 15.493.820 | 0 |
| cajas con $\mu \le 20$, $\delta \le 10$ y $p - \delta \in \{1, 2\}$ | 453.740 cada una | 0 |

La primera opción que sirve, con $n \le 41$: $(0, 0)$ en 59.079.961 vectores, $(0, 1)$ en 10.533, $(1, 0)$ en 986.967 y $(1, 1)$ en 418. Coincide con la línea 186.

**La aritmética.** Escribí mi propia codificación desde el texto. Los parámetros son $\mu$, $\delta$, $u$, $a$, $b$ y $P = p - \delta$. Uso cocientes enteros por constantes.

- Con $\mu \ge 2$, $\delta, u, a, b \ge 1$, $P \ge 0$, (N1), (N2) y (N3), z3 da `unsat` en 0,2 s.
- Sin (N1) da `sat`. Sin (N2) da `sat`. Sin cualquiera de las cuatro opciones da `sat`. Lo mismo vale con $m \ge 7$ y $n \ge 5$.
- Con $\mu \ge 1$, es decir con $m = 3$, da `sat`. La cota $m \ge 5$ hace falta.
- Con $u \le 3\delta$ en lugar de (N3), da `unsat`.
- El texto admite dos lecturas en los pasos 3 y 6. Ambas dan el mismo resultado en las cuatro opciones.
- Comparé las fórmulas con el programa. Usé los 64.487 vectores con $n \le 13$ y 35.360 puntos sueltos. No hay diferencias.

## 4. Hallazgos

### E1. "DS′ o DS″" en la franja alta

Gravedad: moderada. Es un error de enunciado, no de prueba.

Las líneas 12 y 162 afirman que DS′ o DS″ tiene solución. Lo afirman para todo vector de la franja. La §4 prueba otra cosa: una cuadrícula con las reglas del Teorema S. Sus segmentos son $H^h S^s$ con $h \le 3$. DS′ pide $[H]^t S^s H^{h - t}$ con $t \in \{0, 1\}$ (SEGMENTOS, línea 30). La línea 100 lo reconoce. La §2 no alcanza la franja alta: (B1) pide $H \le p - \delta - k - G$.

- Con $n \le 17$, 171.462 de las 317.967 cuadrículas tienen un bloque con $h \ge 2$. Son el 53,9 %.
- Con $n \le 13$ hay 33.589 cuadrículas con $h \ge 2$. Bajé las filas $H$ extra al pie del segmento, como en DS′.
- En 24.215 de ellas, la cuadrícula nueva pasa el verificador.
- En las otras 9.374, el último bloque tiene $h \ge 2$. Su columna $R$ termina en ceros. La cadena es no cabe.

Arreglo: escribir "DS′, DS″ o la cuadrícula de la §4". Otra opción: probar el paso a DS′. Stanley no cambia, pues la §4 da las reglas del Teorema S.

### E2. "Todo $n$ impar"

Gravedad: menor, de enunciado. La línea 12 dice "Vale para todo $n$ impar". Los dos teoremas piden $n \ge 5$. Arreglo: escribir "todo $n$ impar $\ge 5$".

### E3. La guía de la §4 pide $a - g \ge S_2$

Gravedad: menor. Afecta la guía, no la prueba.

La línea 156 supone $a \ge S_2$. Con $g = 1$, la columna libre guarda una vertical. Entonces la identidad pide $a - g \ge S_2$. Ejemplo: $\delta = u = a = b = 1$ con la opción $(0, 1)$. La fórmula da 0. El reparto da $3c_F + 2v_F = 2$. Recorrí la caja $\mu \le 25$, $\delta \le 10$, con cada opción posible. La identidad falla en 86.676 casos con $a \ge S_2 > a - g$. Con $a - g \ge S_2$ vale en los 1.033.998 casos. La cota $m - 2 - x_1$ también vale allí. Arreglo: escribir $a - g \ge S_2$.

### E4. "$U = F$"

Gravedad: menor, de redacción. La línea 83 dice "entonces $U = F$". $U$ es un conjunto de columnas. $F$ es el ideal que generan las unidades (BANDAS, línea 26). Con $k = p - 1$ vale $U = \{0, \dots, n - 3\}$. Sus unidades generan $F$. Arreglo: escribir "$U$ da todas las unidades de $F$".

### Observaciones

- **O1. "Uno de ellos".** Línea 142: "guardamos uno de ellos para el final". El antecedente puede ser "cadena o necesitados". La prueba pide guardar un terminal. Con la otra lectura, el orden falla. Arreglo: escribir "guardamos un terminal".
- **O2. Dos usos de $a$.** Desde la línea 88, $a = V + 1$ convive con el peso $a$. La línea 148 dice "Las verticales suman $a = V + 1$". Arreglo: usar otra letra para $V + 1$.
- **O3. "(B1) da".** Línea 66: "(B1) da $Z = p - \delta - H \ge 0$". (B1) es lo que se prueba. Lo da la hipótesis $H \le p - \delta$. Arreglo: escribir "(B1) vale por $H \le p - \delta$".
- **O4. Corolario de la §4.** Líneas 96 a 98. La prueba no cita el Lema del modelo. Sin él, la configuración no da (N1) a (N3). Las §3 y §5 sí lo citan. Arreglo: agregar esa frase.
- **O5. Cita del Corolario de la §3.** Línea 81. La prueba cita TEOREMA_R_SAT_BANDAS para todo $k$. Su teorema pide $m \ge 7$ y $k \ge 1$. Con $k = 0$ rige el Teorema R-sat de TEOREMA_R_SAT. Ese teorema pide $m \ge 5$ y $\delta \ge 0$. TEOREMA_R_SAT_BANDAS lo dice en una frase, así que la cadena vale. Conviene citarlo: todo $m = 5$ pasa por allí.
- **O6. Hipótesis redundante.** Línea 79: "Supongamos $\delta \le 0$, o bien $H \le p - \delta$". Con $\delta \le 0$, (N3) da $H \le p - \delta$. La línea 45 lo dice. Basta "$H \le p - \delta$".
- **O7. La aritmética vive en el programa.** Línea 154. La nota no escribe las fórmulas de z3. Nadie puede revisar esa codificación desde la nota. Mi codificación propia da el mismo `unsat`. Arreglo: escribir las condiciones de cada opción en un apéndice.
- **O8. La elección no busca el menor $k$.** En 10 de los 36 vectores de TEOREMA_R_SAT_BANDAS, §4, la elección da $k = 2$. Con $G = 1$ basta $k = 1$. Ejemplo: $(7, 13, 0, 18, 0, 6)$ cumple (B1) a (B6) con $k = 1$, $G = 1$ y $k_T = 2$. Así, los 3.711.104 vectores con $k \ge 1$ (línea 186) cuentan la elección. No cuentan la necesidad. Esto afecta el alcance de la §8. No afecta la prueba.
- **O9. La §4 supone más de lo que usa.** La aritmética vale con $u \le 3\delta$ en lugar de (N3). Las 2.075 cuadrículas fuera de (N3) pasan. La prueba no usa (N4). Las 97.728 cuadrículas con $\mu > n$ pasan.
- **O10. Las cotas de los recorridos.** La línea 174 dice que los recorridos usan (N1) a (N4). Mis conteos coinciden solo si tomo de (N4) la parte $\mu \le n$. Entran 251.842 vectores con $\delta \le 0$ y $\mu = n$ en la aritmética con $m \ge 7$. Entran 1.706 en las cuadrículas. Violan la segunda parte de (N4). Es un conjunto mayor: no daña. Arreglo: escribir "(N1) a (N3) y $\mu \le n$".
- **O11. "Baja la rebaja".** Línea 150. La frase no dice qué regla controla. Arreglo: nombrar la regla y los dos valores.
- **O12. Marcador.** La línea 15 dice "Revisión. Pendiente."

### Lo que no revisé

- R′, R-es y R-ew. La §7 dice que cubren algunos vectores. No los implementé.
- La línea 198: "aparecen solo con $m \ge 21$ y $V_3 \ge 12$".
- La Conjetura F′, el Lema 4 y los teoremas R-sat. Tomé sus enunciados de sus notas. Mi verificador controla cada cuadrícula armada.

## 5. Hipótesis R y la §7

Implementé la hipótesis R de TEOREMA_R, §1, en `hipotesis_r.py`. Hice tres controles.

- La Proposición R2 coincide en 5.948 vectores con $\delta_R = 0$ y $\Delta \ge 2$.
- Ninguno de 974 vectores con $C = p\mu + 1$ cumple R, como dice TEOREMA_R, §5.
- Los cuatro vectores sin DS′ de TEOREMA_R, §6, no cumplen R.

Los vectores de la §7:

| vector | `factible` | cumple R | $\Delta$ | $\delta_R$ | $C - p\mu$ | lo cubre |
|---|---|---|---|---|---|---|
| $(9, 17, 0, 32, 0, 6)$ | sí | no | 7 | 4 | 0 | §2, caso A, $k = 0$ |
| $(11, 17, 0, 40, 0, 6)$ | sí | no | 9 | 4 | 0 | §2, caso A, $k = 0$ |
| $(11, 21, 0, 45, 6, 12)$ | sí | no | 3 | 4 | $-5$ | fuera de la franja: $\delta = 6 > p$ |
| $(13, 21, 1, 55, 6, 12)$ | sí | no | 3 | 4 | $-5$ | §4, opción $(0, 0)$ |

Armé y verifiqué las tres cuadrículas. La conjetura del residuo es falsa.

**El control cruzado de la §6.** La franja alta con $n \le 17$ y $m \ge 7$ tiene 310.043 vectores. Cumplen R 303.735. Coincide con la línea 190. Los otros 6.308 son $4.958 + 1.350$.

## 6. Archivos

Todos están en [revision_franja/](revision_franja/).

| archivo | contenido |
|---|---|
| `verificador.py`, `prueba_verificador.log` | verificador propio de las cuatro reglas y sus pruebas |
| `seguro.py` | errores sin rutas locales |
| `lema_modelo.py` | Lema del modelo contra `factible` |
| `lema_exhaustivo.log`, `lema_azar.log`, `lema_agudeza.log` | sus registros |
| `franja_eleccion.py` | elección de la §2, (B1) a (B6) y cuadrículas |
| `franja_aritmetica_m7.log`, `franja_aritmetica_m5.log` | (B1) a (B6) |
| `franja_cuadriculas_m7.log`, `franja_cuadriculas_m5.log` | cuadrículas de la §2 |
| `treinta_y_seis.py`, `treinta_y_seis.log` | los 36 vectores |
| `alta.py` | franja alta: elección, cuadrículas, cajas y z3 |
| `alta_z3.log`, `alta_cruce.log`, `alta_cruce_vectores.log` | z3 y su cruce con el programa |
| `alta_cuadriculas.log`, `alta_cuadriculas_n15_n17.log`, `alta_cuadriculas_azar.log` | cuadrículas con $n \le 17$ |
| `alta_cuadriculas_sin_n4.log`, `alta_sin_n3.log` | cuadrículas fuera de (N4) y de (N3) |
| `alta_aritmetica.log`, `alta_conteo.log` | elección y conteo con $n \le 41$ |
| `alta_caja_P0.log`, `alta_caja_P1_P2.log` | cajas de parámetros |
| `alta_guia.log` | la guía de la §4 |
| `alta_apiladas.log`, `alta_reordenar.log` | E1 |
| `hipotesis_r.py` | hipótesis R |
| `hipotesis_r_controles.log`, `hipotesis_r_vectores.log`, `hipotesis_r_resto.log` | sus registros |

Desde `revision_franja/`:

```
python3 verificador.py                                   # pruebas del verificador
python3 lema_modelo.py exhaustivo 3:3,5,7,9,11,13,15 5:3,5,7,9,11,13 7:3,5,7,9
python3 lema_modelo.py azar 2026 25 9:9,13,17
python3 franja_eleccion.py aritmetica 5 41 7              # §2, m >= 7
python3 franja_eleccion.py cuadriculas 5 15 7             # §2, cuadrículas, m >= 7
python3 franja_eleccion.py cuadriculas 5 41 5 5           # §2, m = 5
python3 treinta_y_seis.py                                 # los 36 vectores
python3 alta.py z3                                        # aritmética de la §4
python3 alta.py cuadriculas 5 13 5                        # cuadrículas de la §4
python3 alta.py aritmetica 5 41 5                         # elección en cada vector
python3 alta.py reordenar 5 13 5                          # E1
python3 hipotesis_r.py vectores                           # §7
python3 hipotesis_r.py resto 17                           # control cruzado de la §6
```
