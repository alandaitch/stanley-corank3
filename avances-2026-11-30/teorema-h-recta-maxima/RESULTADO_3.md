# Teorema H: Conjetura F con (HM) y caso `h = 1` sin (HM)

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO.md` (`R1`) y `RESULTADO_2.md` (`R2`).
Abreviatura: `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| CAD | Cadena: Fase I válida y Conjetura F implican que D termina. Con `MT`, implican el Teorema H | Probado sin computadora |
| CRK | Con (HM), `ν_2 ≥ k` y (RK), la Conjetura F sola implica el Teorema H | Probado sin computadora |
| FV | Con (HM) y fuera de (RK), la Fase I es válida | Abierto. Evidencia: D termina en todos los casos medidos |
| EK | Lema EK: con (HM), `e ≥ e_A ≥ g_1 ⌈k/(J+1)⌉ ≥ k`. Si `W' = 0`, vale la Conjetura F | Probado sin computadora |
| DP | Lema DP: `D_par ≤ x_1 − ⌊(σ − 1)/2⌋`, con `σ` filas libres menores que `k` | Probado sin computadora. Control: 40.000 casos |
| HD | **Teorema HD**: el Teorema HC con `Δ = k − ⌊(k − h − J − 1)/2⌋` en lugar de `k` | **Probado sin computadora.** Cubre 5.886 de 5.969 casos (RK) medidos. HC cubría 3.445 |
| HD1 | Corolario HD1: (HM), `ν_2 ≥ k`, (RK) y `e ≥ W(V') + Δ` implican que D termina | Probado sin computadora. Cubre los 5.969 casos |
| AB | "Cargar `W' + x_1'` a los `g_1 g_2` pares de `A × B_2` alcanza" | Falso: 22.020 casos con (HM) lo violan |
| FA | Conjetura FA: `W' + x_1' ≤ e_A`, con `e_A` las rectas externas que cortan `L_0` | Evidencia: 0 violaciones en 107.456 casos con Fase II |
| CF | Conjetura F con (HM), en general | Abierto |
| HE1 | Lema HE1: ronda 1 sin (HM), con `h = 1` y `q_1 = 1` | Probado sin computadora |
| CE | Lema CE: tras la ronda 1, `W_1 + D_par ≤ Φ` | Probado sin computadora |
| CG | Lema CG: `e ≥ Φ` | Probado sin computadora. Grilla de 33,4 millones de parámetros, 0 fallas |
| HE | **Teorema HE**: sin (HM), `h = 1` y `q_1 = 1` implican que D termina. Incluye `g_1 = 2` | **Probado sin computadora.** Control: 22.089 casos, 0 fallas |
| HE2 | Corolario HE2: sin (HM), `h ≤ 1` y `q_1 ≤ 1` implican que D termina | Probado sin computadora |
| HE3 | Corolario HE3: los 18.325 pares del catálogo `|N| ≤ 10` sin (HM) cumplen el Teorema H | Probado: 18.323 por teoremas, 2 por traza. Hipótesis verificadas por cómputo |
| Q2 | Sin (HM), `h = 1` y `q_1 ≥ 2` | Abierto. Ocurre en `PG(2,q)` y en grillas abstractas. D termina en los 299 casos medidos |

Lectura corta.
- La Conjetura F cierra solo la parte (RK) del caso `ν_2 ≥ k`. Fuera de (RK) falta la validez de la Fase I.
- La Conjetura F pide más de lo necesario. El Lema DP baja la exigencia de `x_1'` a casi `x_1'/2`.
- Con eso, el Teorema HD mejora el Teorema HC. Cubre todos los casos (RK) de F2(4) y F3(4).
- No probé la Conjetura F. Cargar a `A × B_2` falla. Cargar a las rectas que cortan `L_0` vale en toda la muestra.
- Sin (HM), cerré `g_1 = 2`, `h = 1` con `q_1 ≤ 1`. También cerré todo `h = 1` con `q_1 = 1`.
- Queda abierto `q_1 ≥ 2`. Aun así, el catálogo `|N| ≤ 10` sin (HM) queda cubierto por teoremas y dos trazas.

## 1. Marco

Uso la notación de `R1` §1 y de `R2` §1. Repito lo esencial.
- `L_0` es la recta más larga por `p`. `A = L_0 ∖ p`, `g_1 = |A| = r`.
- Los rayos son las demás rectas por `p`. `B_i = R_i ∖ p` y `G_i = |B_i|`. `g_2` es el mayor `G_i`.
- `h = g_2 − 1` es la cantidad de agujeros. `k = Σ_{i≥2} G_i` y `Z` es el conjunto de agujeros.
- `e` cuenta las rectas externas. `ν_i` son las demandas. `J + 2` es el tamaño de la mayor recta externa.
- (HM) significa `g_1 ≥ J + 1`. Sin (HM) significa `g_1 ≤ J`.
- `N_a` cuenta las rectas externas por `a ∈ A`. `e_A = Σ_{a∈A} N_a` cuenta las rectas externas que cortan `L_0`.
- Fase I: rondas con dos niveles activos o más. Fase II: rondas con solo el nivel 1.
- Al empezar la Fase II: demanda `μ`, desperdicio `W'`, filas libres `y_1 ≥ … ≥ y_N`, `x_1' = y_1`.
- `S_par = Σ_j y_{2j}`. `D_par = Σ_j (y_{2j−1} − y_{2j}) + [N impar]·y_N`.
- Lema F de `R1`: (1) D termina si y solo si `μ ≤ S_par`; (2) `2(S_par − μ) = e − W' − D_par`; (3) `D_par ≤ x_1'`.
- (RK), `V'`, `W(V')`, Lemas C y K: ver `R1` §3 y §7.
- Conjetura F: con (HM), al empezar la Fase II vale `e ≥ W' + x_1'`.
- Sin (HM), la ronda 1 ofrece `k^r, k − 1, k − 2, …` (Lema R2 de `R2`). `q_1` es el prefijo que paga.

## 2. Conjetura F con (HM)

### 2.1 Cadena de implicaciones

Supongamos (HM) y `ν_2 ≥ k`. El caso `ν_2 < k` ya está probado (Teorema HA de `R1`).

1. Corré D. La Fase I son las rondas con dos niveles activos o más.
2. (FV) Supongamos que toda ronda de la Fase I es válida.
   Es decir: hay filas para las ofertas, cada salida encuentra fila y la cadena cumple (C1)+(C2).
3. Si el nivel 1 termina en la Fase I, D termina. Pasá al paso 8.
4. Si no, empieza la Fase II con `μ ≥ 1`. La Conjetura F da `e ≥ W' + x_1'`.
5. El Lema F(3) da `D_par ≤ x_1'`. Luego `e − W' ≥ D_par`.
6. El Lema F(2) da `2(S_par − μ) = e − W' − D_par ≥ 0`.
7. El Lema F(1) da que D termina con cadenas válidas.
8. Aplicá el Teorema MT con un punto pesado. Usá el Lema MT-Tablero con `φ` identidad.
   Sale el Teorema H para todo peso de `p`.

Cadena: FV y Conjetura F implican que D termina. Eso implica el Teorema H.

**Corolario CRK.** Valgan (HM), `ν_2 ≥ k` y (RK). La Conjetura F implica el Teorema H.

*Prueba.* El Lema K(1) de `R1` prueba FV en (RK). Aplicá la cadena. ∎

### 2.2 Respuesta: qué cierra la Conjetura F

- En (RK), la Conjetura F cierra el caso (Corolario CRK).
- Fuera de (RK), la Conjetura F no basta. Falta FV.
- FV puede fallar de tres maneras: faltan filas, una salida queda sin fila, o se rompe el descenso.
- Fuera de (RK), las ofertas son filas de escalera. Entre ellas puede haber huecos grandes.
  Una salida puede quedar sin fila si su valor supera su oferta. No vi esa falla en los casos medidos.
- La prueba del Lema R2(2) usa ofertas consecutivas. Fuera de (RK) no las tenemos.
- Fuera de (RK) caen 3.860 de 4.837 casos con `ν_2 ≥ k` (`mapa_od.log` de `R1`). FV vale en todos los medidos.
- El paso 5 pierde información. La condición exacta es `e − W' ≥ D_par`. §2.4 la aprovecha.

### 2.3 Lema EK

**Lema EK.** Valga (HM). Entonces `e ≥ e_A ≥ g_1 ⌈k/(J+1)⌉ ≥ k`.

*Prueba.*
1. Sea `a ∈ A`. Las rectas externas por `a` parten `N ∖ L_0` (Lema G(1) de `R1`).
2. Una recta externa tiene a lo sumo `J + 2` puntos. Uno es `a`. Cubre a lo sumo `J + 1` puntos de `N ∖ L_0`.
3. Luego `N_a ≥ ⌈k/(J+1)⌉`.
4. Rectas externas por puntos distintos de `A` son distintas (Lema G(4)). Luego `e_A = Σ_a N_a`.
5. Sumá (3) sobre `a`. Por (HM), `g_1 ≥ J + 1`. Luego `e_A ≥ (J + 1)⌈k/(J+1)⌉ ≥ k`. ∎

**Corolario EK1.** Con (HM), si `W' = 0` al empezar la Fase II, vale la Conjetura F.
*Prueba.* `x_1' ≤ k ≤ e`. ∎

Datos (`cargas_f.log`): `W' = 0` en 31.382 de 32.838 casos con Fase II del catálogo. En F3(4), 31.926 de 64.819.
El margen 0 de la Conjetura F aparece en el plano de Fano: `W' = 0` y `e = k = 4`.

Identidad útil. Para `a ∈ A` vale `(J + 1) N_a = k + Σ_{F∋a} (J + 2 − |F|)`. Sumá sobre `a`:
`e_A − k = [Σ_{a∈A} Σ_{F∋a} (J + 2 − |F|) + (g_1 − J − 1) k] / (J + 1)`.
El excedente sale de las rectas cortas por `A` y de `g_1 > J + 1`.

### 2.4 Lema DP y Teorema HD

**Lema DP.** Sean `y_1 ≥ … ≥ y_N` filas, con `y_1 ≤ k`. Sea `σ` la cantidad de filas menores que `k`.
Supongamos que esas `σ` filas tienen largos distintos.
1. `D_par = y_1 − Σ_{j=1}^{⌊(N−1)/2⌋} (y_{2j} − y_{2j+1}) − [N par]·y_N`.
2. `D_par ≤ y_1 − ⌊(σ − 1)/2⌋`.
3. Si `σ = N`, entonces `D_par ≤ y_1 − ⌊(N − 1)/2⌋ − [N par]·y_N`.

*Prueba.*
1. Escribí `y_1 = Σ_{i=1}^{N−1} (y_i − y_{i+1}) + y_N`.
   Las diferencias con `i` impar suman `D_par − [N impar]·y_N`. Restá.
2. Cada término `y_{2j} − y_{2j+1}` es `≥ 0`. Si `y_{2j+1} < k`, vale `≥ 1`.
   En efecto, `y_{2j} = k` o las dos filas son menores que `k` y distintas.
   Sea `κ = N − σ`. Contá los índices impares `2j + 1 > κ`, con `j ≥ 1`.
   Si `κ = 0`, son los impares de `[3, σ]`: hay `⌊(σ − 1)/2⌋`.
   Si `κ ≥ 1`, son los impares de `[κ + 1, N]`: hay al menos `⌊σ/2⌋`.
   Descartá el término `[N par]·y_N ≥ 0`.
3. Con `σ = N`, los `⌊(N − 1)/2⌋` términos valen `≥ 1`. ∎

**Teorema HD.** Valgan (HM), `ν_2 ≥ k` y (RK). Sean
`E = máx(g_1 g_2, ⌈(g_1 k − ν_2)/2⌉)`, `c = h(J − 1) + (q_1 − 1)(J − q_1) + C(q_1 − 1, 2)` y `Δ = k − ⌊(k − h − J − 1)/2⌋`.
Si `E ≥ c + Δ`, D termina con (C1)+(C2). Por `MT`, vale el Teorema H para todo peso de `p`.

*Prueba.*
1. El Lema K(1) de `R1` da FV. El Lema K(3) da `W' = W(V')`.
2. Los pasos 2 a 4 de la prueba del Teorema HC (`R2`) dan `W(V') ≤ c`.
3. Si no hay Fase II, D ya terminó. Supongamos que hay Fase II.
4. En (RK), la parte regular de la Fase I solo retira filas k.
5. Cada nivel `i ≥ 2` sale a lo sumo una vez. Cada salida retira una fila.
6. Hay `k − 1 − h` filas de escalera. Quedan `σ ≥ k − h − J` filas menores que `k`. Por (N1), `σ ≥ 1`.
7. El Lema DP(2) da `D_par ≤ k − ⌊(σ − 1)/2⌋ ≤ Δ`.
8. El Lema G de `R1` da `e ≥ E ≥ c + Δ ≥ W' + D_par`.
9. Aplicá el Lema F(2) y el Lema F(1) de `R1`. ∎

**Corolario HD1.** Valgan (HM), `ν_2 ≥ k`, (RK) y `e ≥ W(V') + Δ`. Entonces D termina con (C1)+(C2).
*Prueba.* Pasos 1, 3 a 7 y 9 de la prueba anterior, con `W' = W(V')`. ∎

Comparación. El Teorema HC pide `E ≥ c + k`. Vale `Δ ≈ (k + h + J)/2`, mucho menor que `k` si `k` es grande.

Cobertura (`control_resultado3.log`). Casos con (HM), `ν_2 ≥ k` y (RK):

| Fuente | Casos | HC | HD | HD1 |
|---|---|---|---|---|
| `PG(2,q)` al azar, F2 al azar, abstractos | 665 | 541 | 582 | 665 |
| F2(4) exhaustiva | 480 | 0 | 480 | 480 |
| F3(4) exhaustiva | 4.824 | 2.904 | 4.824 | 4.824 |

Ejemplo Y16 de `R2` (`PG(2,16)`): `Δ = 37` y `c = 235`. Como `235 + 37 > 256`, el Teorema HD no aplica.
El Corolario HD1 sí aplica: `W(V') + Δ = 237 ≤ 256`.

### 2.5 Ataques intentados

Inducción sobre las rondas de la Fase I.
- En (RK), `W' = W(V')` no depende del orden de las salidas (Lema C(1) de `R1`).
- Luego la Conjetura F en (RK) es una desigualdad estática: `e ≥ W(V') + x_1'`.
- Una inducción sobre rondas no agrega información en (RK). El obstáculo es geométrico.
- Fuera de (RK), la inducción debe llevar FV. Una versión de la Conjetura F por ronda no da FV.
  La validez de una salida depende de los huecos entre ofertas. No depende de `e`.

Carga a rectas externas.
- Los pares de `A × B_2` dan `g_1 g_2` rectas distintas (Lema G(2) de `R1`).
- Cargar `W' + x_1'` solo a ellas falla en 22.020 casos con (HM) (`cargas_f.log`).
  Fallas: 20.985 en el catálogo, 54 en `PG(2,q)`, 381 abstractos, 600 en F3(4). Ninguna en F2.
- Cargar a las rectas que cortan `L_0` no falla nunca (Conjetura FA).
  Las rectas que no cortan `L_0` no hacen falta en la muestra.
- El Lema EK paga `x_1' ≤ k`. Falta pagar `W'` con el excedente de la identidad de §2.3.
- No encontré una carga de cada unidad de `W(V')` a una unidad de ese excedente.

Caso límite `e = g_1 g_2` (familia F2).
- En F2 toda recta externa corta `A` y `B_2` en un punto. Luego `e = e_A = g_1 g_2`.
- Ahí la Conjetura F coincide con la Conjetura FA. No hay holgura geométrica extra.
- El Teorema HD cubre todos los casos (RK) de F2(4). En `q = 16` no alcanza (Y16).
- En Y16 la cota `c` sobreestima `W(V')` en 35. El término `Δ` ya no es el problema.

### 2.6 Dónde se corta

- En (RK) basta `e ≥ W(V') + Δ` (Corolario HD1). Falta probarlo desde la geometría.
  Hace falta una cota de `W(V')` según la posición de cada valor frente a `Z`.
- Fuera de (RK) falta FV, además de la desigualdad.
- La Conjetura FA es el blanco natural. Usa solo rectas por `A` y vale en toda la muestra.

## 3. Sin (HM), `h = 1`

### 3.1 Notación

Supongamos `r = g_1 ≤ J` y `h = 1`. Entonces `g_2 = 2` y `r ≥ 2`.
- Cada rayo tiene 1 o 2 puntos. Sean `t_2` los rayos de 2 puntos y `t_1` los de 1 punto.
- Vale `k = t_1 + 2t_2`, `Z = {t_2}` y `t_2 ≥ 1`.
- Sea `F_max` una recta externa de `J + 2` puntos.
- Sean `s_1 = J + 2 ≥ s_2` los dos mayores tamaños de recta externa, con repetición.
- Sean `B = s_1 − s_2`, `V = {ν_2, …, ν_J}` y `w = k − J`.
- El Lema R2 de `R2` da las ofertas `f_0 = … = f_{r−1} = k` y `f_i = k − (i − r + 1)` para `i ≥ r`.
- `q_1 = 1` significa `ν_1 ≥ k` y `ν_2 < f_2`. Luego `ν_2 ≤ k − 1`, y `ν_2 ≤ k − 2` si `r = 2`.

El caso pedido, `g_1 = 2` y `h = 1`, es `r = 2`.

### 3.2 Lema HE1: la ronda 1

**Lema HE1.** Supongamos `g_1 ≤ J`, `h = 1` y `q_1 = 1`.
1. `w ≥ t_2 + 1`.
2. `s_2 ≥ 3` y `0 ≤ B ≤ J − 1`.
3. `V` contiene el bloque `[1, B]` y no contiene `B + 1`. Dos valores de `V` mayores que `B` difieren en 2 o más.
4. En la ronda 1, el nivel 1 paga `k` con dos filas k. Las salidas usan solo filas de escalera.
   El desperdicio es `W_1 = B + 1 − t_2` si `t_2 ≤ B`, y `W_1 = [t_2 ∈ V] ≤ 1` si `t_2 > B`.
5. Tras la ronda 1 quedan `r − 2` filas k y `σ = k − 1 − J` filas de escalera. Vale `σ ≥ t_2`.
   Si `t_2 ≤ B`, esas filas de escalera miden `B + 2` o más.

*Prueba.*
1. `F_max` no pasa por `p`. Corta `L_0` en a lo sumo un punto.
   Luego tiene al menos `J + 1` puntos en `N ∖ L_0`. Cada uno está en un rayo distinto.
   Así `t_1 + t_2 ≥ J + 1` y `k = t_1 + 2t_2 ≥ J + 1 + t_2`.
2. Si `s_2 ≤ 2`, solo `F_max` tiene 3 puntos o más. Entonces `ν_1 = J < k` por (1).
   Eso contradice `ν_1 ≥ k`. Además `s_2 ≤ s_1 = J + 2`.
3. Vale `ν_i − ν_{i+1} = #{F ∈ ℱ : |F| ≥ i + 2}`.
   Para `i ≥ s_2 − 1` solo cuenta `F_max`. Luego `ν_i = J + 1 − i` para `s_2 − 1 ≤ i ≤ J`.
   Como `s_2 − 1 ≥ 2`, los valores `B, B − 1, …, 1` están en `V`.
   Para `i ≤ s_2 − 2` cuentan `F_max` y la segunda recta. Luego `ν_i − ν_{i+1} ≥ 2`.
   Así `ν_{s_2−2} ≥ B + 2`, y los valores mayores que `B` difieren en 2 o más.
4. Vale `f_0 = f_1 = k`. El nivel 1 paga `k` y retira dos filas k. No hay desperdicio regular.
   Las salidas tienen valores distintos de `[1, k − 1]`. Usá la cola del Lema C(1) de `R1`.
   El único agujero es `t_2`. Para `l < t_2` vale `Q(l) = 0`.
   - Si `t_2 ≤ B`: `Q(l) = 1` para `t_2 ≤ l ≤ B`. Como `B + 1 ∉ V`, `Q(B + 1) = 0`. La suma es `B + 1 − t_2`.
   - Si `t_2 > B`: `Q(t_2) = [t_2 ∈ V]`. Si `t_2 ∈ V`, por (3) `t_2 + 1 ∉ V`. Luego `Q(t_2 + 1) = 0`.
   La cola se vacía en `B + 1 ≤ J` o en `t_2 + 1`. Por (1), los dos son menores que `k − 1`.
   Ninguna salida llega a una fila k. Con filas k de reserva, la regla elige lo mismo.
   Por eso la cola del Lema C(1) vale aunque falten filas k de reserva.
5. Antes había `r` filas k y `k − 2` filas de escalera. El nivel 1 retira dos filas k.
   Las `J − 1` salidas retiran `J − 1` filas de escalera. Quedan `r − 2` y `k − 1 − J = w − 1 ≥ t_2`.
   Si `t_2 ≤ B`: las salidas `1, …, t_2 − 1` ocupan sus filas. Las salidas `t_2, …, B` ocupan `t_2 + 1, …, B + 1`.
   Junto con el agujero, las filas `1, …, B + 1` quedan ocupadas. ∎

### 3.3 Lema CE: la Fase II pide poco

**Lema CE.** Valgan las hipótesis del Lema HE1. Sea `Φ = (k + J + 2 + [r impar])/2 + (B − t_2)^+`.
Al empezar la ronda 2 vale `W_1 + D_par ≤ Φ`.

*Prueba.* Sean `u_1 > … > u_σ` las filas de escalera libres. Sea `κ = r − 2`.
Vale `u_1 ≤ k − 1` y `σ = k − 1 − J`.
- Si `κ` es par, las filas k forman `κ/2` pares de diferencia 0. Luego `D_par = D_par(u_1, …, u_σ)`.
  El Lema DP(3) da `D_par ≤ u_1 − ⌊(σ − 1)/2⌋ − [σ par]·u_σ`.
- Si `κ` es impar, queda la sucesión `(k, u_1, …, u_σ)`. El Lema DP(1) da `D_par ≤ k − ⌊σ/2⌋ − [σ impar]·u_σ`.

Caso `t_2 ≤ B`. Valen `W_1 = B + 1 − t_2` y `u_σ ≥ B + 2` (Lema HE1).

| `κ` | `σ` | Cota de `W_1 + D_par` |
|---|---|---|
| par | impar | `B − t_2 + (k + J + 2)/2` |
| par | par | `(k + J − 1)/2 − t_2` |
| impar | par | `B − t_2 + (k + J + 3)/2` |
| impar | impar | `(k + J)/2 − t_2` |

Caso `t_2 > B`. Valen `W_1 ≤ 1` y `u_σ ≥ 1`.

| `κ` | `σ` | Cota de `W_1 + D_par` |
|---|---|---|
| par | impar | `(k + J + 2)/2` |
| par | par | `(k + J + 1)/2` |
| impar | par | `(k + J + 3)/2` |
| impar | impar | `(k + J + 2)/2` |

Cada fila sale de sustituir `σ = k − 1 − J`. Por ejemplo, `κ` par y `σ` impar con `t_2 ≤ B`:
`W_1 + D_par ≤ B + 1 − t_2 + k − 1 − (k − 2 − J)/2 = B − t_2 + (k + J + 2)/2`.
`κ` es par si y solo si `r` es par. En cada caso la cota es `≤ Φ`. ∎

Lectura. El Lema F(3) pediría `e ≥ W_1 + x_1 ≈ W_1 + k`. El Lema CE pide `e ≥ Φ ≈ (k + J)/2`.

### 3.4 Lema CG: cotas de `e`

Sea `N' = N ∖ p`. Sus rectas son las `e` externas, la recta `A` y las `t_2` rectas `B_i`.
Sea `w_r = w + r − 2 = |N' ∖ F_max|`.

**Lema CG.** Valgan las hipótesis del Lema HE1. Entonces:
- (b) `e ≥ k + r − t_2`;
- (c) `e ≥ (J + 2) w_r − C(w_r, 2) − t_2`;
- (d) `6e ≥ (k + r)(k + r − 1) − r(r − 1) − 2t_2 − (J + 4) ν_2`;
- (G) `2e ≥ r k − ν_2`;
- y en consecuencia `e ≥ Φ`.

*Prueba de (b).* `N'` tiene `k + r` puntos y `e + 1 + t_2` rectas.
`A` y `B_2` son rectas disjuntas de `N'`. En un plano proyectivo y en un casi-lápiz, dos rectas siempre se cortan.
Por el teorema de de Bruijn–Erdős con su caso de igualdad, `e + 1 + t_2 ≥ k + r + 1`. ∎

*Prueba de (c).* Sea `ℒ` el conjunto de rectas `ℓ ≠ F_max` de `N'` que cortan `F_max`.
Para `ℓ ∈ ℒ` sea `m_ℓ = |ℓ ∖ F_max|`.
Para cada `y ∈ F_max`, las rectas de `N'` por `y` distintas de `F_max` parten `N' ∖ F_max`.
Luego `Σ_ℓ m_ℓ = (J + 2) w_r`.
Cada par de puntos de `N' ∖ F_max` está en a lo sumo una `ℓ`. Luego `Σ_ℓ C(m_ℓ, 2) ≤ C(w_r, 2)`.
Para todo entero `m ≥ 1` vale `1 ≥ m − C(m, 2)`. Sumá sobre `ℒ`: `|ℒ| ≥ (J + 2) w_r − C(w_r, 2)`.
`N'` tiene además la recta `F_max`. Luego `e + 1 + t_2 ≥ 1 + |ℒ|`. ∎

*Prueba de (d).* Los pares de `N'` fuera de las rectas por `p` son `C(k + r, 2) − C(r, 2) − t_2`.
Cada uno está en una sola recta externa. Una recta de `s` puntos cubre `C(s, 2)` pares.
Para `2 ≤ s ≤ J + 2` vale `C(s, 2) ≤ 3 + (J + 4)(s − 3)^+/2`.
En efecto, para `s ≥ 4`: `C(s, 2) − 3 = (s − 3)(s + 2)/2` y `s + 2 ≤ J + 4`.
Sumá sobre las rectas externas y multiplicá por 2. ∎

*Prueba de (G).* Es el Lema G(5) de `R1`. ∎

*Prueba de `e ≥ Φ`.* Sea `M = máx(t_2, B)`. Escribí `k = J + w`. Sea `g(x) = (J + 2)x − x²/2 − J − 1`.

Caso `r = 2`. Vale `Φ = J + 1 + w/2 + (B − t_2)^+`.
- (b) da `e ≥ J + w + 2 − t_2`. Alcanza si `w ≥ 2M − 2`.
- (c) da `e − Φ ≥ g(w) − M`. Alcanza si `g(w) ≥ M`.

Subcaso `B > t_2`, es decir `M = B ≤ J − 1`.
- Si `w ≥ 2B − 2`, alcanza (b).
- Si no, `2 ≤ w ≤ 2B − 3 ≤ 2J − 5`, y `J ≥ 4`. La función `g` es cóncava.
  Vale `g(2) = J + 1` y `g(2J − 5) = 8J − 47/2`. Las dos son `≥ J − 1 ≥ B`. Alcanza (c).

Subcaso `B ≤ t_2`, es decir `M = t_2`.
- Si `w ≥ 2t_2 − 2`, alcanza (b).
- Si no, y `w ≤ 2J + 1`: vale `g(w) − (w − 1) = −(w² − 2(J + 1)w + 2J)/2`.
  Sus raíces son `J + 1 ± √(J² + 1)`. La menor es menor que 1. La mayor supera `2J + 1`.
  Luego `g(w) ≥ w − 1 ≥ t_2` por el Lema HE1(1). Alcanza (c).
- Si no, y `w ≥ 2J + 2 ≥ 6`: usá (d) con `ν_2 ≤ k − 2` y `t_2 ≤ w − 1`.
  Queda `6e ≥ k² − (J + 3)k + 4J + 10`. Además `6Φ = 3(k + J + 2)`.
  La diferencia es `k² − (J + 6)k + J + 4 = (w − 6)(J + w) + J + 4 > 0`. Alcanza (d).

Caso `r ≥ 3`. Vale `Φ ≤ (k + J + 3)/2 + (B − t_2)^+` y `ν_2 ≤ k − 1`.
(G) da `2e ≥ (r − 1)k + 1 ≥ 2k + 1`. Luego `e ≥ k + 1`.
- Subcaso `B ≤ t_2`: `k + 1 ≥ (k + J + 3)/2`, pues `k ≥ J + 1`. Alcanza (G).
- Subcaso `B > t_2`: (b) alcanza si `w + 2r − 3 ≥ 2B`.
  Si no, `w ≤ 2B − 2r + 2 ≤ 2J − 6`. Como `w ≥ 2`, vale `J ≥ 4`.
  Entonces `3 ≤ w_r ≤ 2J − r − 2 ≤ 2J − 5`.
  Con `k = J + w_r − r + 2 ≤ J + w_r − 1` vale `Φ ≤ J + 1 + w_r/2 + B − t_2`.
  Luego (c) da `e − Φ ≥ g(w_r) − B`. En `[3, 2J − 5]`, `g ≥ mín(2J + 1/2, 8J − 47/2) ≥ J − 1 ≥ B`. Alcanza (c). ∎

### 3.5 Teorema HE

**Teorema HE.** Supongamos `g_1 ≤ J`, `h = 1` y `q_1 = 1`.
Entonces D termina con cadenas (C1)+(C2). Por `MT`, vale el Teorema H para todo peso de `p`.

*Prueba.*
1. El Lema R2(2) de `R2` da una ronda 1 válida. Tras ella solo queda el nivel 1, con `μ = ν_1 − k`.
2. Si `μ = 0`, D termina.
3. Si `μ ≥ 1`, el Lema F(2) de `R1` con `W' = W_1` da `2(S_par − μ) = e − W_1 − D_par`.
4. Los Lemas CG y CE dan `e ≥ Φ ≥ W_1 + D_par`. Luego `μ ≤ S_par`.
5. El Lema F(1) de `R1` da que D termina con cadenas válidas. ∎

El caso pedido `g_1 = 2`, `h = 1` queda probado con `q_1 = 1`. El caso `q_1 = 0` es el Corolario P2a de `R2`.

**Corolario HE2.** Supongamos `g_1 ≤ J`, `h ≤ 1` y `q_1 ≤ 1`. Entonces D termina con (C1)+(C2).
En particular, esto vale si `g_1 ≤ 2` y `q_1 ≤ 1`.

*Prueba.* Si `q_1 = 0`, aplicá el Corolario P2a de `R2`.
Si `q_1 = 1` y `h = 0`, aplicá el Teorema HF(a) de `R2`. Si `q_1 = 1` y `h = 1`, aplicá el Teorema HE.
Si `g_1 ≤ 2`, vale `g_2 ≤ 2`. Luego `h ≤ 1`. ∎

**Corolario HE3.** Sea `(N, p)` un par del catálogo `|N| ≤ 10` sin (HM). Entonces vale el Teorema H para todo peso de `p`.

*Prueba.* Clasifiqué los 18.325 pares (`cobertura_fuera.log`).
- 8.602 cumplen `q_1 = 0`: Corolario P2a.
- 5.742 pagan todas las demandas en la ronda 1: basta el Lema R2.
- 708 cumplen `q_1 = 1` y `h = 0`: Teorema HF(a).
- 3.271 cumplen `q_1 = 1` y `h = 1`: Teorema HE.
- Quedan 2 pares con rayos `(3, 3, 1, 1, 1)`, `k = 6`, `ν = (7, 2, 1)` y `e = 13`.
  Traza: ofertas `(6, 6, 6, 5)`. El nivel 1 paga 6. Las salidas 2 y 1 caen en `Z = {1, 2}`.
  Toman las filas 3 y 4. Quedan las filas 6 y 5. Vale `μ = 1 ≤ S_par = 5`. D termina.
En cada par vale (C1)+(C2). Aplicá `MT`. ∎

Sumá el Corolario HA2 de `R1`. Todo el catálogo `|N| ≤ 10` queda cubierto por teoremas y dos trazas.

### 3.6 `q_1 ≥ 2`

- Ocurre en `PG(2,q)`: 158 casos con `r = 2` y 121 con `r = 3` (`control_resultado3.log`).
- Ocurre en la grilla abstracta `q × q` con filas y columnas como rectas (`grilla` en `control_resultado3.py`).
  Ahí `p` une pares de la grilla en rectas de 3 puntos. Para `q ≥ 6` vale `q_1 ≥ 2`.
  Ejemplo `q = 6`: `k = 34`, `ν = (48, 36, 24, 12)`, ofertas `(34, 34, 33, 32, 31)`, `q_1 = 2`.
- D termina y OD vale en los 299 casos medidos.
- Dónde se corta: tras la ronda 1 quedan varios niveles. Sus ofertas son filas de escalera.
  El Lema F solo trata un nivel. Hace falta una versión para varios niveles.

### 3.7 Cobertura medida

`control_resultado3.py`, parte A. Casos sin (HM) con `h = 1`. Todos cumplen las hipótesis de su lema.

| Fuente | `r = 2` | `r ≥ 3` | `q_1 = 1` | `q_1 = 1` con Fase II | D termina |
|---|---|---|---|---|---|
| Catálogo `|N| ≤ 10` | 15.169 | 258 | 8.309 | 3.271 | todos |
| `PG(2,q)`, `q ≤ 13`, con `g_1 ∈ {2, 3}` | 9.898 | 1.733 | 8.828 | 8.472 | todos |
| Abstractos con `g_1 ∈ {2, 3, 4}` | 3.009 | 2.725 | 4.943 | 4.682 | todos |
| Grillas `q × q`, `4 ≤ q ≤ 9` | 29 | 0 | 9 | 9 | todos |

Cota que usa la prueba del Lema CG en los 22.089 casos con `q_1 = 1`:
- `r = 2`: (b) 10.765, (c) 7.086, (d) 32.
- `r ≥ 3`: (G) 3.112, (b) 449, (c) 645.
- Margen mínimo de `e − Φ`: 2 con `r = 2` y 4 con `r ≥ 3`.

Fuera de (HM) y con `h ≥ 2` no hay teorema nuevo.
Las 751 restricciones de `PG(2,4)` al azar sin (HM) tienen `g_1 = 3`, `h = 2` y `q_1 = 1`.
Las de `PG(2,q)` con `q ≥ 5` tienen casi todas `q_1 ≥ 2` (`cobertura_fuera.log`).

## 4. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_resultado3.py` | A: Lemas HE1, CE, CG y Teorema HE. B: cuenta del Lema CG en una grilla. C: Lema DP. D: grillas. E: Lema EK, Conjetura FA, Lema DP2, Teorema HD | 0 fallas | `control_resultado3.log` |
| `cobertura_fuera.py` | Clasifica los pares sin (HM) por teorema | Catálogo: 18.323 por teoremas, 2 por traza | `cobertura_fuera.log` |
| `cargas_f.py` | Cargas `A × B_2`, Conjetura FA y Conjetura F con (HM) | 22.020 fallas de `A × B_2`. 0 de FA y de F | `cargas_f.log` |

Detalles del control.
- Parte A compara la ronda 1 simulada con las fórmulas del Lema HE1. Corre D y verifica (C1)+(C2).
- Parte A verifica las cotas (b), (c), (d), (G) sobre las rectas reales. No usa el perfil numérico.
- Parte B recorre `r ∈ {2, 3, 4, 5}`, `J ≤ 40`, `w ≤ 4J + 30`, `t_2 < w`, `B < J`.
  Usa el peor `ν_2` permitido. Verifica que la cota elegida por la prueba alcanza `Φ`. Son 33.377.912 casos.
- Parte C prueba el Lema DP con 40.000 conjuntos de filas al azar. Incluye filas k repetidas.
- Parte E usa catálogo, `PG(2,q)` al azar, F2 al azar, abstractos y F2(4), F3(4) exhaustivas.

`correr_todo.sh` regenera también estos registros.

## 5. Lectura para quien continúe

- Sin (HM), el próximo caso es `h = 2` con `q_1 = 1`. Ahí caen todas las restricciones al azar de `PG(2,4)`.
  La misma técnica parece viable: cola con dos agujeros, Lema DP y cotas (b), (c), (G).
- Sin (HM) con `q_1 ≥ 2`, hace falta un Lema F para varios niveles.
- Con (HM) y (RK), basta `e ≥ W(V') + Δ` (Corolario HD1). El Lema DP ya ahorró la mitad de `k`.
  Falta una cota de `W(V')` sensible a la posición de los valores frente a `Z`.
- Con (HM) fuera de (RK), hace falta probar FV. La Conjetura FA es el blanco para la Fase II.
- El Lema DP sirve en cualquier final con un nivel. Reemplaza `x_1` por casi `x_1/2` cuando quedan muchas filas.
