# Teorema H: `q_1 ≥ 2` sin (HM) y Conjetura FA

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO.md` (`R1`), `RESULTADO_2.md` (`R2`) y `RESULTADO_3.md` (`R3`).
Abreviaturas: `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| RR | Lema RR: ronda 1 explícita sin (HM) para todo `q_1`. Con `r ≥ 2`, los restos decrecen | Probado sin computadora |
| DPM | Lema DPM: el Lema DP para `P` niveles en rondas regulares seguidas | Probado sin computadora |
| T1F | Lema T1F: queda solo el nivel 1 tras la ronda 1. D termina si y solo si `e − W_1 ≥ D_par` | Probado sin computadora |
| T2 | Lema T2: si en la ronda 2 no paga nadie, D termina en la ronda 2 | Probado sin computadora, con el Lema OD-2 |
| T2F | Lema T2F: si en la ronda 2 paga solo el nivel 1, D termina si vale `e − W_1 − W_2 ≥ D_par` | Probado sin computadora, con el Lema OD-2 y el Lema F |
| HG | **Teorema HG**: Teorema H para toda grilla `q × q` y todo emparejamiento | **Probado sin computadora** |
| ODR | Criterio cerrado para `q_1 ≥ 2` sin (HM): Teorema OD con la ronda 1 del Lema RR | Probado (Teorema OD). Cubre los 2.953 casos medidos |
| CX | Cobertura de T1F, T2 y T2F | Medida: 1.255 de 2.953 casos. Todos los de Fase I de una ronda, 1.157 de 1.285 de dos |
| Q2 | Teorema H vía D con `q_1 ≥ 2` sin (HM), en general | Abierto |
| FAC | Cadena: FA implica F. FA y la validez de la Fase I implican el Teorema H | Probado sin computadora |
| FA1 | Con (HM) y `ν_2 < k` vale la Conjetura FA | Probado sin computadora |
| FA2 | Con (HM), `ν_2 ≥ k`, (RK) y la hipótesis del Teorema HC vale FA | Probado sin computadora |
| FA3 | Con (HM) y `W' = 0` vale FA | Probado sin computadora |
| FA4 | FA vale en todo el catálogo `|N| ≤ 10` | Probado: FA1 y el Corolario HA2 de `R1` |
| FA | Conjetura FA en general | Abierto. 0 violaciones en 109.691 casos. 16.057 quedan fuera de FA1–FA3 |

Lectura corta.
- Para `q_1 ≥ 2` sin (HM) ya existe un criterio cerrado: el Teorema OD. Con el Lema RR se evalúa sin simular la ronda 1.
- OD cubre los 2.953 casos medidos. Incluyen 35 grillas y restricciones de `PG(2,q)`.
- Probé tres criterios explícitos (T1F, T2, T2F). Cubren los casos con Fase I corta. Con ellos cerré todas las grillas (Teorema HG).
- Los casos densos de `PG(2,q)` tienen Fase I de cinco rondas o más. Ahí solo alcanza OD.
- La Conjetura FA implica la Conjetura F. Probé FA donde valen los Teoremas HA o HC, y si `W' = 0`.
- FA en general sigue abierta. Cierra lo mismo que F: el régimen (RK). Fuera de (RK) falta la Fase I.

## 1. Marco

Uso la notación de `R1` §1, `R2` §1 y `R3` §1. Repito lo esencial.
- `L_0` es la recta más larga por `p`. `A = L_0 ∖ p`, `r = g_1 = |A|`.
- `k` cuenta los puntos fuera de `L_0`. `Z` es el conjunto de agujeros, `h = |Z|`.
- `e` cuenta las rectas externas. `e_A` cuenta las que cortan `L_0`. `J + 2` es el tamaño de la mayor recta externa.
- `d_i = ν_{i−1} − ν_i = #{F externa : |F| ≥ i + 1}` para `2 ≤ i ≤ J`.
- (HM) significa `r ≥ J + 1`. La ronda 1 ofrece `f_0, …, f_J`. `q_1` es el prefijo que paga.
- Lema F de `R1`: con un solo nivel de demanda `μ`, D termina si y solo si `e − W' ≥ D_par`.
- Conjetura F: con (HM), al empezar la Fase II vale `e ≥ W' + x_1'`.
- Conjetura FA: con (HM), al empezar la Fase II vale `e_A ≥ W' + x_1'`.
- FV: toda ronda de la Fase I es válida (filas, salidas, descenso).

## 2. `q_1 ≥ 2` sin (HM)

### 2.1 Lema RR: la ronda 1

**Lema RR.** Supongamos `r ≤ J`.
1. La ronda 1 ofrece `f_i = k` para `i < r` y `f_i = k − (i − r + 1)` para `r ≤ i ≤ J`.
2. La parte regular retira las `q_1 + 1` filas mayores: `mín(r, q_1 + 1)` filas k y las filas `k − 1, …, k − (q_1 + 1 − r)`.
3. Los restos son `ν_i^{(1)} = ν_i − f_i` para `i ≤ q_1`. Sus diferencias son `ν_{i−1}^{(1)} − ν_i^{(1)} = d_i − [i ≥ r]`.
4. Si `r ≥ 2`, los restos positivos decrecen estrictamente. Si `r = 1`, también, salvo en el casi-lápiz con centro `p`.
5. La ronda 1 es válida.

*Prueba.*
1. y 5. Es el Lema R2 de `R2`.
2. Las ofertas son las filas mayores. La parte regular retira `f_0, …, f_{q_1}`.
3. Vale `f_{i−1} − f_i = 0` si `i < r` y `= 1` si `i ≥ r`. Restá.
4. Supongamos `d_i = 1` con `r ≤ i ≤ q_1`. Entonces solo `F_max` tiene `i + 1` puntos o más.
   Luego `ν_i = J + 1 − i`. Como `i ≤ q_1`, vale `ν_i ≥ f_i = k − i + r − 1`. Así `k ≤ J + 2 − r`.
   La recta `F_max` tiene al menos `J + 1` puntos fuera de `L_0`, en rayos distintos. Luego `k ≥ J + 1`.
   Si `r ≥ 2`, eso es imposible. Luego `d_i ≥ 2` y la diferencia del resto es `≥ 1`.
   Si `r = 1`, queda `k = J + 1`. Entonces `F_max` contiene `N ∖ {p}` y `N` es el casi-lápiz con centro `p`.
   Ahí `ν_i = f_i` para todo `i`, y la ronda 1 paga todo. ∎

### 2.2 Lema DPM: el Lema DP con varios niveles

**Lema DPM.** Supongamos `P` niveles activos en `T` rondas seguidas, sin salidas.
Supongamos que las filas libres al comienzo, `y_1 > y_2 > …`, tienen largos distintos.
Entonces el desperdicio regular de esas rondas suma a lo sumo `y_1 − y_{(P+1)T} − (PT − 1)`.

*Prueba.* La ronda `t` retira el bloque `y_{(P+1)(t−1)+1}, …, y_{(P+1)t}`.
Su desperdicio regular es la primera diferencia del bloque.
Las diferencias consecutivas entre `y_1` y `y_{(P+1)T}` suman `y_1 − y_{(P+1)T}`.
Son `(P + 1)T − 1` diferencias. Las `PT − 1` que no son primeras de bloque valen `≥ 1`. ∎

Con `P = 1` y `N = 2T` filas es el Lema DP(3) de `R3`.
El paso 3 del Lema OD-1 usa la misma idea, con agujeros y reservas.
Los lemas siguientes usan el Lema DP en la transición a un solo nivel.

### 2.3 Lemas T1F, T2 y T2F

Sea `F_rem` el conjunto de filas libres tras la ronda 1. Sean `p` los niveles con resto positivo.
Sean `f_0^{(2)} ≥ … ≥ f_p^{(2)}` las `p + 1` mayores filas de `F_rem`.
Uso las condiciones (D-bloq) y (D-r2) del Lema OD-2 de `OD`. `Z_2` es el de ese lema.

**Lema T1F.** Supongamos `r ≤ J` y `p = 1` tras la ronda 1. Entonces D termina si y solo si `e − W_1 ≥ D_par(F_rem)`.
*Prueba.* La ronda 1 es válida (Lema RR). Aplicá el Lema F(1) y F(2) de `R1` con `W' = W_1`. ∎

**Lema T2.** Supongamos `r ≤ J`, `p ≥ 1`, restos estrictamente decrecientes y `|F_rem| ≥ p + 1`.
Supongamos `ν_1^{(1)} < f_1^{(2)}` y que cada `2 ≤ i ≤ p` cumple (D-bloq) o (D-r2).
Entonces D termina en la ronda 2 con (C1)+(C2).
*Prueba.* En la ronda 2 hay `p + 1` filas libres. Como `ν_1^{(1)} < f_1^{(2)}`, el prefijo es 0: salen todos.
El Lema OD-2(2) da filas distintas y suficientes en la ronda 2. La cadena es válida.
No queda ningún nivel. ∎

**Lema T2F.** Valgan las hipótesis del Lema T2, salvo la desigualdad. Supongamos `p ≥ 2`,
`ν_1^{(1)} ≥ f_1^{(2)}` y `ν_2^{(1)} < f_2^{(2)}`. Sean `W_2` el desperdicio de la ronda 2 y `F''` sus filas libres finales.
Sea `μ = ν_1^{(1)} − f_1^{(2)}`. Si `μ = 0` o `e − W_1 − W_2 ≥ D_par(F'')`, D termina con (C1)+(C2).
*Prueba.* En la ronda 2 paga solo el nivel 1. Los niveles `2, …, p` salen.
El Lema OD-2(2) da filas para esas salidas y una cadena válida.
Queda solo el nivel 1, con demanda `μ`. Si `μ = 0`, terminó.
Si no, aplicá el Lema F(2) y F(1) de `R1` con `W' = W_1 + W_2`. ∎

Los tres lemas son criterios explícitos. Usan la ronda 1 del Lema RR. T2 y T2F usan además la ronda 2.
El Lema DP de `R3` da una forma cerrada suficiente: `D_par ≤ x_1 − ⌊(σ − 1)/2⌋`.

### 2.4 Teorema HG: las grillas

Grilla `G(q, P)`. Puntos: `p` y la grilla `[q] × [q]`. Rectas: las `q` filas y las `q` columnas.
Por `p` pasan `L_0 = {p, a_1, a_2}` y `t_2 ≥ 0` rectas `{p, b, b'}`. Los pares son disjuntos.
Ningún par está en una fila ni en una columna. Los demás puntos forman rectas `{p, c}`.
Los demás pares de puntos forman rectas de 2 puntos. Es un espacio lineal (`control_resultado4.py` lo verifica).

**Teorema HG.** Sean `q ≥ 2` y `P` cualquier emparejamiento. `G(q, P)` cumple el Teorema H para todo peso de `p`.

*Prueba.* Valen `k = q² − 2`, `r = 2`, `Z = {t_2}` (vacío si `t_2 = 0`), `J = q − 2` y `ν_i = 2q(q − 1 − i)`.
- Si `q ≤ 3`, vale (HM) y `J ≤ 1`. Aplicá el Teorema HA de `R1`.
- Si `q ∈ {4, 5}`, vale `q_1 = 1` (ver abajo). Aplicá el Teorema HE de `R3`, o el HF(a) de `R2` si `t_2 = 0`.
- Sea `q ≥ 6`. Probamos que D termina en dos rondas. Después aplicá `MT`.

1. Prefijo. El nivel 1 paga, pues `2q(q − 2) ≥ q² − 2`.
   El nivel `i ≥ 2` paga si y solo si `2q(q − 1 − i) ≥ q² − 1 − i`, es decir `(2q − 1)i ≤ (q − 1)²`.
   Luego `q_1 = ⌊(q − 1)²/(2q − 1)⌋`. Vale `q_1 = q/2 − 1` si `q` es par y `q_1 = (q − 3)/2` si es impar.
2. Salidas de la ronda 1. Sus valores son múltiplos distintos de `2q`, desde `2q` hasta `u* = 2q(q − 2 − q_1)`.
   Cada salida toma su propia fila, salvo la de valor `t_2`, que toma `t_2 + 1`. Luego `W_1 ≤ 1`.
   Vale `u* = q² − 2q` si `q` es par, y `u* = q² − q` si es impar. Además `t_2 ≤ (q² − 2)/2 < u*`.
3. Restos. `ν_1^{(1)} = q² − 4q + 2` y `ν_i^{(1)} = (q − 1)² − (2q − 1)i` para `2 ≤ i ≤ q_1`.
   Todas las diferencias valen `2q − 1`. El menor resto es positivo.
   En efecto, `4(q − 1)² ≡ 1` módulo `2q − 1`. Luego `2q − 1` no divide `(q − 1)²`.
4. Ofertas de la ronda 2. Las filas `u* + 1, …, k − q_1` están libres.
   No hay filas k libres. Las filas mayores que `k − q_1` las tomó la parte regular.
   Son `1,5q − 1` filas si `q` es par y `(q − 1)/2 = q_1 + 1` si es impar. En los dos casos alcanzan.
   Luego `f_j^{(2)} = k − q_1 − j` para `0 ≤ j ≤ q_1`.
5. Como `q_1 < 4q − 5`, vale `ν_1^{(1)} < f_1^{(2)} = q² − 3 − q_1`. En la ronda 2 no paga nadie.
6. Asigná al nivel 1 las filas `f_0^{(2)}, f_1^{(2)}`, y al nivel `i ≥ 2` la fila `f_i^{(2)} = f_1^{(2)} − (i − 1)`.
   Vale `f_i^{(2)} > ν_1^{(1)} − (i − 1) ≥ ν_i^{(1)}`. Es una asignación inyectiva y suficiente.
   La regla de menor fila suficiente la conserva (`C27`, Proposición 4). Así se usa en el Lema R2.
7. La cadena de la ronda 2 es `(ν_1^{(1)}, …, ν_{q_1}^{(1)})`, estrictamente decreciente. D termina. ∎

Control (`control_resultado4.log`, parte B): `6 ≤ q ≤ 40`, seis valores de `t_2` cada uno. 210 casos.
Las fórmulas de la prueba coinciden con la simulación. D termina en dos rondas en los 210.

### 2.5 Criterio cerrado y cobertura

**Criterio ODR.** Supongamos `r ≤ J` y `q_1 ≥ 2`. Calculá la ronda 1 con el Lema RR.
Si valen (OD-1) y las hipótesis del Lema OD-2, D termina con (C1)+(C2). Es el Teorema OD de `OD`.

Cobertura (`control_resultado4.log`, parte A). "Triviales" son los casos donde la ronda 1 paga todo.

| Fuente | Triviales | No triviales | T1F, T2 o T2F | OD | D termina |
|---|---|---|---|---|---|
| Catálogo `|N| ≤ 10` | 6 | 0 | — | — | todos |
| `PG(2,q)` al azar, `5 ≤ q ≤ 13` | 0 | 2.721 | 1.023 | 2.721 | todos |
| `PG(2,q)` con `g_1 ≤ 4`, `5 ≤ q ≤ 11` | 399 | 197 | 197 | 197 | todos |
| Grillas, `4 ≤ q ≤ 12` | 0 | 35 | 35 (T2) | 35 | todos |

Detalle de `PG(2,q)` al azar:
- `q = 5`: 655 casos. T1F o T2F cubren los 655. Su Fase I tiene una o dos rondas.
- `q = 7`: 1.039 casos. T2F cubre 368 de los 496 con Fase I de dos rondas. Los otros 543 tienen tres o más.
- `q ∈ {8, 9, 11, 13}`: 1.027 casos. Fase I de cinco rondas o más. Solo OD.

Los seis casos del catálogo son casi-lápices con centro `p` (Lema RR(4)).

### 2.6 Dónde se corta

- OD es cerrado y cubre todo lo medido. No sé probar sus hipótesis desde la geometría en general.
- La condición (D-gen) del Lema OD-2 pide `d_i` grande frente a `√(2ν_i/(i + 1)) + h_2 + q_1`.
  La geometría da `ν_i ≤ (J + 1 − i) d_i`. Eso no alcanza cuando `k` es grande frente a `J`.
- Los criterios explícitos llegan hasta dos rondas de Fase I. Con más rondas, las ofertas bajan por la escalera.
  Cada ronda achica en 1 o más las diferencias entre restos. Hay que contar esas rondas.

## 3. Conjetura FA

### 3.1 Cadena de implicaciones

1. FA implica la Conjetura F, porque `e ≥ e_A`.
2. FA y FV implican que D termina. Es la cadena del §2.1 de `R3`, con FA en lugar de F.
3. D termina con (C1)+(C2). El Teorema MT y el Lema MT-Tablero dan el Teorema H.
4. En (RK), el Lema K(1) de `R1` prueba FV. Luego FA en (RK) cierra (HM) ∩ (RK).
5. Fuera de (RK), FA no basta. Falta FV, como para F.

Respuesta. Si FA vale, queda probada la Conjetura F entera.
Del caso `ν_2 ≥ k` con (HM) queda cerrada la parte (RK). Fuera de (RK) sigue faltando FV.
FA no cierra más que F. Su ventaja es ser local: solo usa rectas por puntos de `A`.

### 3.2 Casos probados

**Proposición FA1.** Valgan (HM) y `ν_2 < k`, o `J ≤ 1`. Si hay Fase II, vale `e_A ≥ W' + x_1'`.

*Prueba.* Vale `q_1 ≤ 1`. Si `q_1 = 0`, no hay Fase II (Lema R(3) de `R1`).
Si `q_1 = 1`, la Fase II empieza en la ronda 2, con `W' = W_1` y `x_1' = x_1`.
La prueba del Teorema HA de `R1` usa tres cotas: (a) `W_1 ≤ (J − 1)h`, (b) `e ≥ g_1 g_2`, (c) `2e ≥ g_1 k − ν_2`.
Las cotas (b) y (c) valen para `e_A`. Salen de sumar el Lema G(2) y G(3) sobre `a ∈ A`, con el Lema G(4).
Repetí la prueba del Teorema HA con `e_A`. Da `e_A ≥ W_1 + k ≥ W_1 + x_1`. ∎

**Proposición FA2.** Valgan (HM), `ν_2 ≥ k`, (RK) y `E ≥ c + k`. Aquí `E` y `c` son los del Teorema HC de `R2`. Entonces vale FA.

*Prueba.* La prueba del Teorema HC da `W' ≤ c` y `x_1' ≤ k`.
Además `E ≤ e_A`. El Lema G(2) da `g_1 g_2 ≤ e_A`. Los Lemas G(3) y G(4) dan `2e_A ≥ g_1 k − ν_2`. ∎

**Proposición FA3.** Valga (HM). Si `W' = 0` al empezar la Fase II, vale FA.
*Prueba.* El Lema EK de `R3` da `e_A ≥ k ≥ x_1'`. ∎

**Corolario FA4.** FA vale en todo par del catálogo `|N| ≤ 10` con (HM).
*Prueba.* Esos pares cumplen `ν_2 < k` o `J ≤ 1` (Corolario HA2 de `R1`). Aplicá FA1. ∎

Nota. La prueba del Teorema HD de `R3` también usa solo `e_A`. Bajo su hipótesis da `e_A ≥ W' + D_par`.
Esa es la forma exacta que pide el Lema F.

### 3.3 Cobertura

`control_resultado4.log`, parte C. Casos con (HM) y Fase II. FA se verificó en todos.

| Fuente | Casos | FA1 | FA2 | FA3 | Sin prueba | Margen mínimo sin prueba |
|---|---|---|---|---|---|---|
| Catálogo `|N| ≤ 10` | 32.838 | 32.838 | 0 | 0 | 0 | — |
| `PG(2,4)` al azar | 1.096 | 1.094 | 2 | 0 | 0 | — |
| `PG(2,5)` al azar | 1.145 | 0 | 3 | 113 | 1.029 | 3 |
| `PG(2,7)` al azar | 1.061 | 0 | 140 | 193 | 728 | 12 |
| `PG(2,q)`, `8 ≤ q ≤ 13` | 593 | 0 | 0 | 0 | 593 | 18 |
| F2 al azar, `q ≤ 16` | 1.190 | 259 | 137 | 23 | 771 | 5 |
| Abstractos | 2.854 | 2.323 | 417 | 29 | 85 | 10 |
| F2(4) exhaustiva | 4.095 | 2.017 | 0 | 0 | 2.078 | 2 |
| F3(4) exhaustiva | 64.819 | 51.142 | 2.904 | 0 | 10.773 | 2 |

Total: 109.691 casos. FA1–FA3 prueban 93.634. Quedan 16.057, todos con FA verificada.

### 3.4 Dónde se corta

- En (RK), FA equivale a `W(V') ≤ e_A − x_1'`. Es una desigualdad estática (Lema C(1) de `R1`).
- La identidad del §2.3 de `R3` da `e_A − k = [Σ_{a∈A} Σ_{F∋a} (J + 2 − |F|) + (g_1 − J − 1)k]/(J + 1)`.
- Habría que cargar cada unidad de `W(V')` a una unidad de ese excedente. El desperdicio nace de valores sobre agujeros.
  Los agujeros nacen de rayos largos. El excedente nace de rectas cortas por `A`. No encontré la biyección.
- Los casos sin prueba son de tipo `PG(2,q)` y F2: muchas rectas largas, `ν_2 ≥ k` y desperdicio positivo.
- En F2(4) y F3(4) el margen mínimo sin prueba es 2. La cota debe ser casi exacta.

## 4. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_resultado4.py` | A: Lema RR, Lemas T1F, T2, T2F, OD y D con `q_1 ≥ 2` sin (HM). B: Teorema HG. C: FA1–FA3 y FA | 0 fallas | `control_resultado4.log` |

Detalles.
- Parte A compara la ronda 1 simulada con el Lema RR. Verifica el descenso de los restos con `r ≥ 2`.
- Parte A corre D, verifica (C1)+(C2) y comprueba que T2 termina en dos rondas.
- Parte B compara el tablero de cada grilla construida con las fórmulas de la prueba.
- Parte C usa las rectas reales para `e_A`. Verifica `W' ≤ c` y `E ≤ e_A` donde aplica FA2.

`correr_todo.sh` regenera también este registro.

## 5. Lectura para quien continúe

- Con `q_1 ≥ 2` sin (HM), deducí (D-gen) y (OD-1) de la geometría. Los márgenes medidos son amplios.
- Una vía: contar las rondas de Fase I que bajan por la escalera. Cada una baja las diferencias en 1.
  El Lema DPM acota su desperdicio regular. Falta acotar cuántas son.
- Para FA, el blanco son los casos F2 con `ν_2 ≥ k`. Ahí `e = e_A = g_1 g_2` y el margen mínimo es 2.
- Para cerrar FA en (RK), acotá `W(V')` según la posición de los valores frente a `Z`.
