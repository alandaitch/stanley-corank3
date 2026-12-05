# Teorema H: caso `ν_2 ≥ k` con (HM) y punto fuera de las rectas máximas

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO.md` de esta carpeta (`R1`).
Abreviaturas: `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.
Uso los nombres HA y HB para los Teoremas A y B de `R1`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| M | Lema M: al empezar la Fase II, `μ ≤ β_1 − [el nivel 2 salió con resto positivo]` | Probado sin computadora. Control: 13.736 casos, 0 fallas |
| MU | Lema MU: con (HM), `ν_2 ≥ k` y (RK), `μ = β_1 + ρ_2 − k·[ρ_2 > 0]`, con `ρ_2 = ν_2 mod k` | Probado sin computadora. Control: 693 casos, 0 fallas |
| HC | **Teorema HC**: (HM), `ν_2 ≥ k`, (RK) y `E ≥ h(J−1) + (q_1−1)(J−q_1) + C(q_1−1, 2) + k` implican que D termina | **Probado sin computadora.** `E = máx(g_1 g_2, ⌈(g_1 k − ν_2)/2⌉)`. Cubre 590 de 693 casos en (RK) |
| HC1 | Corolario HC1: (HM), `q_1 = 2`, (RK) y `k ≤ 2g_2 + 1` implican que D termina | Probado sin computadora. Cubre el ejemplo X1 de `R1` |
| EX | Teorema H para toda la familia F2(q) con `q ≤ 5` y toda F3(q) con `q ≤ 5` | Probado por cómputo (verificación exhaustiva, §3): 34.672.974 casos, 0 fallas |
| EXPG | Teorema H vía D para todo `S ⊆ PG(2,q)` con `q ≤ 4` y todo `p ∈ S`, con y sin (HM) | Probado por cómputo: 21.897.162 pares en `PG(2,4)` y 46.709 en `PG(2,3)`, 0 fallas |
| CF | Conjetura F con (HM): `e ≥ W' + x_1'` al empezar la Fase II | Evidencia: 0 violaciones, incluidas las familias exhaustivas |
| CF2 | Conjetura F sin (HM) | Falso: casi-lápiz de 4 puntos, margen `−1`. D termina igual |
| R2 | Lema R2: sin (HM), la ronda 1 ofrece `k^r, k − 1, k − 2, …` y es válida | Probado sin computadora. Control: 19.619 casos, 0 fallas |
| P2a | Sin (HM), si `ν_1 < f_1`, D termina en la ronda 1 | Probado sin computadora. Cubre 8.602 pares del catálogo |
| P2b | Sin (HM), D termina en todos los casos medidos | Evidencia: 22.938 casos y búsqueda adversaria, 0 fallas |
| P2c | Sin (HM), el criterio OD vale en todos los casos medidos | Evidencia: mismas fuentes. Margen adversario mínimo 7 |
| HF | **Teorema HF**: sin (HM), con `q_1 = 1`, y `h = 0` o (`g_1 ≥ 3` y una condición sobre `g_2`, `g_1`, `J`) implican que D termina | **Probado sin computadora.** Cubre 708 de 3.981 pares del catálogo y 97 de 277 de la familia G |
| P2d | Conjetura HA-fuera: sin (HM) y con `q_1 = 1`, vale `e ≥ W_1 + x_1` | Evidencia: 5.009 casos con Fase II, 0 violaciones |
| X5 | "Con (HM), la cota por salida de HC alcanza siempre" | Falso: ejemplo Y16 (`PG(2,16)`). Lo cubre HB exacto |
| H1 | Teorema H vía D con (HM) y `ν_2 ≥ k`, en general | Abierto |
| H2 | Teorema H vía D con `p` fuera de toda recta máxima, en general | Abierto |

Lectura corta.
Con (HM) y `ν_2 ≥ k` probé un criterio geométrico cerrado (Teorema HC) en el régimen k.
Cubre 590 de 693 casos medidos en ese régimen. Todo F2(q) y F3(q) con `q ≤ 5` queda probado por cómputo.
Sin (HM), D y el criterio OD valen en todos los casos medidos. Probé la ronda 1 y un caso con `q_1 = 1` (Teorema HF).
Todas las restricciones de `PG(2,4)`, con y sin (HM), quedan probadas por cómputo.
El caso general sigue abierto en las dos partes. §5 dice dónde se corta cada argumento.

## 1. Marco

Uso la notación de `R1` §1. Repito lo esencial.
- `L_0` es la recta más larga por `p`, con `g_1 = |L_0| − 1` y `r = g_1` filas k.
- `g_2` es el rayo más largo y `h = g_2 − 1` la cantidad de agujeros.
- `ν_i` son las demandas y `β_1 = ν_1 − ν_2` cuenta las rectas externas de 3 puntos o más.
- (HM) significa `g_1 ≥ J + 1`. Sea `q_1 = #{i : ν_i ≥ k}`.
- Fase I: rondas con dos niveles activos o más. Fase II: rondas con solo el nivel 1.
- `μ` es la demanda del nivel 1 al empezar la Fase II. `W'` es el desperdicio acumulado hasta ahí.
- `x_1'` es la mayor fila libre al empezar la Fase II.
- (RK): en toda ronda de la Fase I, las `p + 1` filas libres mayores miden `k`.
- `V' = {ν_i mod k : 2 ≤ i ≤ J}` sin ceros. `W(V')` es su suma de cola (`R1`, Lema C).
- Lema F de `R1`: la Fase II termina si y solo si `e − W' ≥ D_par`. Basta `e ≥ W' + x_1'`.

## 2. Caso `ν_2 ≥ k` con (HM)

### 2.1 Lema M: lo que le queda al nivel 1

**Lema M.** Corré D original en cualquier tablero perforado hasta la Fase II.
Sea `ρ_2*` el valor con que salió el nivel 2. Es 0 si el nivel 2 se recortó.
Entonces `μ ≤ β_1 − [ρ_2* > 0]`.

*Prueba.*
1. Si hay Fase II, el nivel 1 pagó en toda ronda de la Fase I. Si no, habría salido.
2. En cada ronda con los dos niveles regulares, el nivel 1 paga `f_1 ≥ f_2`. El nivel 2 paga `f_2`.
3. Caso recorte. El nivel 2 pagó `ν_2` en total. El nivel 1 pagó al menos `ν_2`. Luego `μ ≤ ν_1 − ν_2 = β_1`.
4. Caso salida. El nivel 2 pagó `ν_2 − ρ_2*` antes de salir.
   En la ronda de salida vale `ρ_2* < f_2 ≤ f_1`. Esa ronda el nivel 1 pagó `f_1`.
   El nivel 1 pagó en total más que `ν_2`. Luego `μ ≤ β_1 − 1`. ∎

### 2.2 Lema MU: fórmula exacta en el régimen k

**Lema MU.** Valgan (HM), `ν_2 ≥ k` y (RK), y haya Fase II. Sea `ρ_2 = ν_2 mod k`.
Entonces `μ = β_1 + ρ_2 − k·[ρ_2 > 0]`.

*Prueba.* En (RK) los niveles 1 y 2 pagan `k` en las rondas `1, …, ⌊ν_2/k⌋`.
Si `ρ_2 > 0`, el nivel 2 sale en la ronda siguiente. Ahí el nivel 1 paga `k`.
Luego el nivel 1 pagó `ν_2 − ρ_2 + k·[ρ_2 > 0]`. Restá de `ν_1 = β_1 + ν_2`. ∎

Lectura. Un resto `ρ_2` chico achica `μ`. Pero la holgura de la Fase II no depende de `μ`.
El Lema F de `R1` la fija en `e − W' − D_par`. Un resto chico sobre el bloque de agujeros sube `W'`.
Ese costo no lo paga ninguna reducción de `μ`. Por eso el ataque sugerido por `μ` no cierra solo.

### 2.3 Teorema HC

**Teorema HC.** Valgan (HM), `ν_2 ≥ k` y (RK). Sea `E = máx(g_1 g_2, ⌈(g_1 k − ν_2)/2⌉)`. Supongamos
`E ≥ h(J − 1) + (q_1 − 1)(J − q_1) + C(q_1 − 1, 2) + k`.
Entonces D termina con cadenas (C1)+(C2). Por `MT`, vale el Teorema H para todo peso de `p`.

*Prueba.*
1. Por el Lema K de `R1`, la Fase I es válida. Su desperdicio es `W' = W(V')`.
2. Por el Lema C(1) de `R1`, `W(V')` no depende del orden. Procesá primero `V_1 = {ν_i : i > q_1}`.
   Son `J − q_1` valores distintos. Por el Lema C(3), su desperdicio es a lo sumo `h(J − q_1)`.
3. Procesá después los restos `ρ_i` con `2 ≤ i ≤ q_1`. Son a lo sumo `q_1 − 1`.
   La salida número `j` de esta tanda recorre un tramo `[ρ, w)`.
   Cada largo del tramo es un agujero o una fila tomada antes.
   Hay a lo sumo `h` agujeros y `(J − q_1) + (j − 1)` filas tomadas antes.
4. Sumá: `W' ≤ h(J − 1) + (q_1 − 1)(J − q_1) + C(q_1 − 1, 2)`.
5. Por el Lema G de `R1`, `e ≥ g_1 g_2` y `2e ≥ g_1 k − ν_2`. Luego `e ≥ E ≥ W' + k ≥ W' + x_1'`.
6. Aplicá el Lema F(3) de `R1`. ∎

**Corolario HC1.** Valgan (HM), `q_1 = 2`, (RK) y `k ≤ 2g_2 + 1`. Entonces D termina.

*Prueba.* Con `q_1 = 2` la cota del paso 4 es `h(J − 1) + J − 2`.
Por (HM), `g_1 g_2 ≥ (J + 1)(h + 1) = h(J − 1) + 2g_2 + J − 1`.
Luego `g_1 g_2 − h(J − 1) − (J − 2) ≥ 2g_2 + 1 ≥ k`. Aplicá el Teorema HC. ∎

Ejemplo X1 de `R1` (`PG(2,7)`): `k = 15 = 2g_2 + 1`, `q_1 = 2`. El Corolario HC1 lo cubre.
Datos (`ejemplos2.log`): `μ = 26 = β_1 + ρ_2 − k = 40 + 1 − 15`. Cota del paso 4: 34. `W' = 32`.

Cobertura medida (`control_resultado2.log`).
- 693 casos con (HM), `ν_2 ≥ k` y (RK). El Teorema HC cubre 590.
- Solo con `E = g_1 g_2` cubre 309. La cota `2e ≥ g_1 k − ν_2` suma 281.
- En F2 (`L_0` y `R_2` completas) cubre 134 de 237. Ahí `e = g_1 g_2` exacto.
- El Corolario HC1 cubre 53.
- Familias exhaustivas (`cobertura_hc_exhaustiva.log`): en F3(4) cubre 2.904 de 4.824 casos en (RK).
  En F2(4) no cubre ninguno de 480. Ahí los cubre OD.

### 2.4 Ejemplo Y16: donde la cota por salida no alcanza

Familia F2 en `PG(2,16)`. Coordenadas en `ejemplos2.py` (`Y16`). Datos (`ejemplos2.log`):
- Rayos `(16, 16, 3, 2, …)`. `k = 42`, `J = h = 15`, `q_1 = 3`, `e = g_1 g_2 = 256`.
- `ν = (416, 175, 52, 19, 12, 10, …, 1)`. Vale (RK).
- Cota del paso 4 del Teorema HC: 235. Como `235 + 42 > 256`, el Teorema HC no aplica.
- OD-1 falla (margen 0). HB exacto vale: `W(V') = 200` y `256 ≥ 200 + 42`.
- Conjetura F: `e − W' − x_1' = 14`. Margen exacto de Fase II: `e − W' − D_par = 20`.

Lectura. En F2 vale `e = g_1 g_2`. No hay holgura geométrica extra.
La cota por salida sobreestima `W(V')` en 35. Hace falta contar la posición de cada valor.

## 3. Verificación exhaustiva

Familias en `PG(2,q)`, con `p = (0,0,1)` y `L_0` recta completa por `p`.
- F2(q): `S = {p} ∪ L_0 ∪ R_2 ∪ X`. `R_2` es otra recta completa por `p`. `X` es cualquier subconjunto del resto.
- F3(q): `S = {p} ∪ L_0 ∪ Y`. `Y` es cualquier subconjunto de `PG(2,q) ∖ L_0`.
- En las dos, `L_0` es recta máxima de `S`. Vale (HM) siempre.

Para cada `S`, `exhaustivo.py` corre D y verifica (C1)+(C2) con `verify_chains_C1_C2`.

| Familia | Subconjuntos | Casos no triviales | D termina | OD vale | HA o HB exacto u OD | Conjetura F |
|---|---|---|---|---|---|---|
| F2(3) | 64 | 63 | 63 | 63 | 63 | 0 violaciones, mínimo 1 |
| F2(4) | 4.096 | 4.095 | 4.095 | 4.095 | 4.095 | 0 violaciones, mínimo 2 |
| F2(5) | 1.048.576 | 1.048.575 | 1.048.575 | 1.048.575 | 1.048.575 | 0 violaciones, mínimo 4 |
| F3(3) | 512 | 490 | 490 | 490 | 490 | 0 violaciones, mínimo 1 |
| F3(4) | 65.536 | 65.475 | 65.475 | 65.475 | 65.475 | 0 violaciones, mínimo 2 |
| F3(5) | 33.554.432 | 33.554.276 | 33.554.276 | 33.554.276 | 33.554.276 | 0 violaciones, mínimo 4 |

Registros: `exhaustivo_chico.log`, `exhaustivo_f3_q4.log`, `exhaustivo_f2_q5.log`, `exhaustivo_f3_q5.log`.

Además, `exhaustivo_pg.py` recorre todo subconjunto no colineal `S ⊆ PG(2,q)` y todo `p ∈ S`.

| Plano | Subconjuntos | Pares con (HM) | Pares sin (HM) | D termina | OD vale | Conjetura F con (HM) |
|---|---|---|---|---|---|---|
| `PG(2,2)` | 128 | 133 | 28 | todos | todos | 0 violaciones |
| `PG(2,3)` | 8.192 | 37.232 | 9.477 | todos | todos | 0 violaciones |
| `PG(2,4)` | 2.097.152 | 15.571.962 | 6.325.200 | todos | todos | 0 violaciones, mínimo 0 |

Registros: `exhaustivo_pg2.log`, `exhaustivo_pg3.log`, `exhaustivo_pg4.log`.
Los pares triviales (`J = 0` o `k < 2`) no tienen demandas. Ahí el Teorema H vale sin cadenas.

**Corolario EXPG.** Sea `S ⊆ PG(2,q)` no colineal con `q ≤ 4` y sea `p ∈ S`.
Para todo peso `a ≥ 1` de `p`, `h(S(a)^*)` es una O-sucesión pura.
*Prueba.* D termina con (C1)+(C2) en cada par (cómputo exhaustivo). Aplicá `MT`. ∎

**Corolario EX.** Sea `S` de F2(q) o F3(q) con `q ≤ 5`. Para todo peso `a ≥ 1` de `p`, `h(S(a)^*)` es una O-sucesión pura.
*Prueba.* D termina con (C1)+(C2) en cada caso (cómputo exhaustivo). Aplicá `MT`. ∎

Lectura. En estas familias chicas el criterio OD alcanza solo. En las muestras, sus fallas aparecen recién en `q ≥ 13`.

## 4. `p` fuera de toda recta máxima

Ahora `r = g_1 ≤ J`. La ronda 1 ya no ofrece `k` en todos los niveles.

### 4.1 Lema R2: la ronda 1

**Lema R2.** Supongamos `g_1 ≤ J`.
1. La ronda 1 ofrece `f_i = k` para `i < r` y `f_i = k − (i − r + 1)` para `r ≤ i ≤ J`.
2. La ronda 1 es válida: toda salida encuentra fila y la cadena es válida.

*Prueba.*
1. El mayor agujero es `z_1 = k − (d − 1)`, con `d − 1` rayos.
   La recta `F_max` corta `J + 2` rectas por `p`. A lo sumo una es `L_0`. Luego `d − 1 ≥ J + 1`.
   Así `k − (J − r + 1) > z_1`. Las filas `k − 1, …, k − (J − r + 1)` no son agujeros.
2. Sea `q` el prefijo pagado. Si `q < J`, vale `ν_{q+1} < f_{q+1}`.
   Para `e > q + 1`: `ν_e ≤ ν_{q+1} − (e − q − 1)` y `f_e ≥ f_{q+1} − (e − q − 1)`. Luego `ν_e < f_e`.
   Cada salida `e` tiene su fila `f_e`, que la parte regular no retira.
   Si `q = 0`, el nivel 1 tiene `f_0 ≥ f_1 > ν_1`.
   Hay una asignación inyectiva. La regla de menor fila suficiente la conserva (`C27`, Proposición 4).
   La cadena `(f_1, …, f_q, ν_{q+1}, …, ν_J)` decrece estrictamente salvo empates en `k`. ∎

**Corolario P2a.** Sin (HM), si `ν_1 < f_1`, D termina en la ronda 1 con cadenas (C1)+(C2).
Aquí `f_1 = k` si `r ≥ 2`, y `f_1 = k − 1` si `r = 1`. Cubre 8.602 pares del catálogo `|N| ≤ 10`.

### 4.2 Teorema HF: un caso con `q_1 = 1`

Sea `q_1` el prefijo pagado en la ronda 1 con las ofertas del Lema R2.

**Teorema HF.** Supongamos `g_1 ≤ J` y `q_1 = 1`, es decir `ν_1 ≥ f_1` y `ν_2 < f_2`. Supongamos además una de estas condiciones:
- (a) `h = 0`: todo rayo distinto de `L_0` tiene un solo punto;
- (b) `g_1 ≥ 3` y vale una de: `g_2 ≤ g_1 − 2`; `g_2 = g_1 − 1` y `3g_1 ≥ J + 8`; `g_2 = g_1` y `3g_1 ≥ 2J + 7`.

Entonces D termina con cadenas (C1)+(C2). Por `MT`, vale el Teorema H para todo peso de `p`.

*Prueba.* Por el Lema R2, la ronda 1 es válida. Tras ella solo queda el nivel 1.
Por el Lema F de `R1`, basta `e ≥ W_1 + x_1`.

(a) Sin agujeros, cada salida toma la fila de su propio valor. Esa fila está libre.
Luego `W_1 = f_0 − f_1 = [r = 1]`. Además `x_1 ≤ k`, y `x_1 ≤ k − 2` si `r = 1`.
Sea `N' = N ∖ p`. Si `N'` fuera colineal, la ronda 1 pagaría todo. No habría Fase II.
Por de Bruijn–Erdős, `N'` tiene al menos `g_1 + k` rectas.
Sus rectas son las externas y, si `g_1 ≥ 2`, la recta `L_0 ∖ p`. Los rayos tienen un punto.
Luego `e ≥ g_1 + k − [g_1 ≥ 2]`. Eso da `e ≥ k + 1` en todos los casos.
Si `r = 1`: `e ≥ k + 1 ≥ 1 + (k − 2) ≥ W_1 + x_1`. Si `r ≥ 2`: `W_1 = 0` y `e ≥ k + 1 > x_1`.

(b) Con `r = g_1 ≥ 3` vale `f_0 = f_1 = f_2 = k`. Luego `W_1` es solo de salidas.
Por el Lema C(3) de `R1`, `W_1 ≤ h(J − 1)`. Las filas k de reserva alcanzan: el Lema R2 da una asignación.
Además `x_1 ≤ k`. Basta `e ≥ h(J − 1) + k`.
Cotas por punto `a ∈ A`, con `F_max` una recta externa de `J + 2` puntos:
- Si `a ∉ F_max`, las rectas `ay` con `y ∈ F_max ∖ L_0` son distintas y externas. Luego `N_a ≥ J + 2 − ε`.
  Aquí `ε = [F_max` corta a `L_0]`.
- Si `a ∈ F_max`, vale `N_a ≥ g_2` (Lema G de `R1`).
- Para todo `a`, `2N_a ≥ k − ν_2(a)`. Y `Σ_a ν_2(a) ≤ ν_2 ≤ k − 1`.
Sea `λ = (g_1 − 3)/(g_1 − 1)`. Combiná las cotas de cada `a` con pesos `λ` y `1 − λ`. Sumá sobre `a`:
`e ≥ λ[(g_1 − 1)(J + 1) + g_2] + k + 1/(g_1 − 1)`. El caso `ε = 0` da una cota mayor.
Queda `e − k ≥ (g_1 − 3)(J + 1) + λ g_2`. Comparalo con `(g_2 − 1)(J − 1)`:
- Si `g_2 ≤ g_1 − 2`: `(g_2 − 1)(J − 1) ≤ (g_1 − 3)(J + 1)`.
- Si `g_2 = g_1 − 1`: `λ g_2 = g_1 − 3`. La desigualdad equivale a `3g_1 ≥ J + 8`.
- Si `g_2 = g_1`: `λ g_2 = g_1 − 2 − 2/(g_1 − 1)`. La diferencia es `3g_1 − 2J − 6 − 2/(g_1 − 1) ≥ 0`. ∎

Cobertura (`parte2_mide.log`): 708 de 3.981 pares del catálogo. Los 13 que cumplen (b) también cumplen (a).
En la familia G cubre 97 de 277 casos, todos por (b).
No cubre ninguno de los 751 casos de `PG(2,4)`. Ahí casi siempre `g_2 = g_1` y `J` es grande.

### 4.3 Medición

`parte2_mide.py` mide D, OD y la Conjetura F fuera de (HM). Registro: `parte2_mide.log`.

| Fuente | Casos | D termina | OD vale | Conjetura F |
|---|---|---|---|---|
| Catálogo `|N| ≤ 10` | 18.325 | 18.325 | 18.325 | 1 violación (casi-lápiz de 4 puntos) |
| `PG(2,q)` al azar, `4 ≤ q ≤ 13` | 3.685 | 3.685 | 3.685 | 0 violaciones |
| Familia G: recta completa sin `p` y rayos cortos | 928 | 928 | 928 | 0 violaciones |

`parte2_descenso.py` busca fallas con `L_0` recortada y `Y` adversario. Registro: `parte2_descenso.log`.
- Márgenes mínimos de OD: 7 (`q = 7`), 9 (`q = 9`, `q = 11`). Nunca negativos.
- Márgenes mínimos de Fase II: 8, 14 y 18. Sin fallas de D.

El Lema R2 se verificó en 19.619 casos (`control_resultado2.log`).

### 4.4 Dónde se corta el Teorema HF

Sin (HM), el caso `q_1 = 1` pide `e ≥ W_1 + x_1` con `W_1 ≤ [r = 1] + h(J − 1)`.
Las cotas disponibles son más débiles que con (HM):
- `e ≥ g_1 g_2` con `g_1 ≤ J`. Ya no cubre `h(J − 1)`.
- `e ≥ (g_1 − 1)(J + 1) + g_2`, por las rectas entre `L_0 ∖ p` y `F_max`. Cubre `h(J − 1)` con resto `2(g_1 − 1) + g_2`.
- `2e ≥ g_1 k − ν_2 > (g_1 − 1) k`.
Si `g_2 ≥ g_1 − 1` y `g_1` es chico frente a `J`, las tres juntas no alcanzan `h(J − 1) + k`.
Tampoco alcanza con `g_1 = 2` y `h = 1`. En el catálogo quedan 3.273 pares con `q_1 = 1` fuera del Teorema HF.

Conjetura HA-fuera. Sin (HM), si `q_1 = 1`, vale `e ≥ W_1 + x_1` tras la ronda 1.
Por el Lema F de `R1`, implicaría que D termina en ese caso.
Evidencia (`parte2_mide.log`): 3.981 pares del catálogo, 751 casos de `PG(2,4)` y 277 de la familia G. 0 violaciones.

## 5. Dónde se corta cada argumento

### 5.1 Con (HM) y `ν_2 ≥ k`

- En (RK), el Lema F de `R1` reduce todo a `e ≥ W(V') + D_par`. Basta `e ≥ W(V') + k` (HB exacto).
- El Teorema HC prueba esa desigualdad con dos cotas: `W(V') ≤` cota por salida y `e ≥ E`.
- Falla cuando `e = g_1 g_2` exacto y la cota por salida sobreestima `W(V')` (ejemplo Y16).
  Ahí hace falta contar qué valores caen sobre agujeros. La cota por salida asume que todos caen.
- Fuera de (RK), las filas k se agotan con dos niveles activos. No tengo cota propia.
  En la muestra, todos esos casos cumplen OD (`R1` §8.5).
- La Conjetura F cerraría (HM) entero, junto con la validez de la Fase I. No la probé.

Reformulaciones útiles para seguir.
- Conjetura F equivale a `Σ_{x ∈ R'} x − x_1' ≥ 2μ`, con `R'` las filas libres al empezar la Fase II.
- Con (RK), el Lema MU da `μ` exacto. Las filas `R'` salen de la cola de `V'` y de contar filas k.
  Todo es cerrado en `ν`, `k`, `Z` y `r`. Falta la desigualdad geométrica.

### 5.2 Sin (HM)

- La ronda 1 es explícita (Lema R2). Con `q_1 = 1`, el Teorema HF cubre parte del caso.
- Con `q_1 ≥ 2` no tengo cota cerrada propia.
- OD valió en todos los casos medidos. Probar OD en general pide cotas inferiores de `e` mejores que las de §4.4.
- La Conjetura F es falsa sin (HM). El criterio exacto del Lema F sí vale siempre.

## 6. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_resultado2.py` | Lemas M, MU, R2; Teorema HC y Corolario HC1; cota de `W'`; `e ≥ E` | 63.605 casos. 0 fallas | `control_resultado2.log` |
| `exhaustivo.py` | F2(q) y F3(q) completas, `q ≤ 5`: D, (C1)+(C2), OD, HA, HB, Conjetura F | Ver §3 | `exhaustivo_*.log` |
| `parte2_mide.py` | Sin (HM): D, OD, ronda 1, Conjetura F, Teorema HF | Ver §4.2 y §4.3 | `parte2_mide.log` |
| `parte2_descenso.py` | Sin (HM): búsqueda adversaria de fallas de OD y de D | Sin fallas | `parte2_descenso.log` |
| `ejemplos2.py` | X1, Y16 y el casi-lápiz de 4 puntos | Ver §2 y §4 | `ejemplos2.log` |
| `cobertura_hc_exhaustiva.py` | Cobertura de HC y de (RK) en F2(4) y F3(4) | Ver §2.3 | `cobertura_hc_exhaustiva.log` |
| `exhaustivo_pg.py` | Todas las restricciones de `PG(2,q)`, `q ≤ 4`, con y sin (HM) | Ver §3 | `exhaustivo_pg*.log` |

`correr_todo.sh` regenera también estos registros. F3(5) usa la cola de la Mac (`cola.py`).

## 7. Lectura para quien continúe

- Con (HM) y (RK), el problema es una desigualdad cerrada: `e ≥ W(V') + D_par`.
  Probá una cota de `W(V')` que use la posición de cada valor frente a `Z`.
  La familia F2 es la prueba de fuego: ahí `e = g_1 g_2` exacto.
- Fuera de (RK), probá OD-1 para `p ≥ 2` y usá el Lema F para `p = 1`.
- Sin (HM), la ronda 1 paga casi todo cuando `g_1` es chico. Medí cuánto queda tras la ronda 1.
  Una cota de ese resto podría dar OD-1 directamente.
- Otra vía para las dos partes: cambiar D en la parte k. `MT` acepta cualquier familia con (C1)+(C2).
