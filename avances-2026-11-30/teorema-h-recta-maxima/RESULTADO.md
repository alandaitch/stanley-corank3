# Teorema H con `p` en una recta máxima

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`.
Abreviaturas: `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.
`RY` = `avances-2026-11-29/rayos/RESULTADO.md`. `PA` = `avances-2026-11-30/punto-arriba/RESULTADO.md`.

Nota de integración: renombré los Teoremas A y B de esta nota como HA y HB. Así no chocan con los Teoremas A y B del proyecto.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| G | Lema G: rectas por un punto de `L_0 ∖ p`. Da `e ≥ g_1 g_2` y `2e ≥ g_1 k − ν_2` | Probado sin computadora. Control: 44.106 geometrías, 0 fallas |
| C | Lema C: salidas por menor fila suficiente. Fórmula de cola. Cota `n'(h + m' − η)` | Probado sin computadora. Control: 40.000 casos al azar y 32.586 rondas 1, 0 fallas |
| R | Lema R: ronda 1 simbólica en el subcaso. `W_1 ≤ n(h + m − n) ≤ h m` | Probado sin computadora. Control: 32.586 casos, 0 fallas |
| F | Lema F: nivel 1 solo. D termina si y solo si `μ ≤ S_par` | Probado sin computadora. Control: 30.000 casos puros y 48.054 casos, 0 fallas |
| HA | **Teorema HA**: subcaso y `ν_2 < k` (o `J ≤ 1`) implican que D termina con (C1)+(C2) | **Probado sin computadora.** Control: 54.986 casos con la hipótesis, 0 fallas |
| HA1 | Corolario HA1: Teorema H para `S_q` en todo plano proyectivo de orden `q ≥ 2`, todo peso | Probado sin computadora |
| HA2 | Corolario HA2: Teorema H para los 38.159 pares del subcaso con `|N| ≤ 10` | Probado por cómputo (hipótesis del Teorema HA verificada) |
| K | Lema K: régimen k. Salidas `ν_i mod k`. D termina si y solo si `e − W_K ≥ D_par` | Probado sin computadora |
| HB | **Teorema HB**: subcaso, `ν_2 ≥ k`, régimen k y `e ≥ W(V') + k` implican que D termina | **Probado sin computadora.** Control: 743 de 743 y 977 de 977 casos en régimen k la cumplen |
| HB1 | Corolario HB1: régimen k, `V'` sin repetidos y `k ≤ 2g_2 + J − 1` implican que D termina | Probado sin computadora |
| E1 | D termina en todo caso probado del subcaso | Evidencia: todos los casos de §9, 0 fallas |
| E2 | En cada caso probado vale HA, HB (forma exacta) u OD | Evidencia: 44.746 casos (`cobertura_criterios.log`) y 4.837 casos con `ν_2 ≥ k` (`mapa_od.log`) |
| E3 | Fuera del régimen k vale OD. Todas las fallas de OD caen en el régimen k | Evidencia: 3.860 y 13 casos (`mapa_od.log`) |
| E4 | Al comenzar la Fase II vale `e ≥ W' + x_1'` (Conjetura F) | Evidencia: 0 violaciones en tres controles (48.054, 39.239 y 4.837 casos con Fase II). Mínimo adversario 2 |
| X1 | "En el régimen k vale `W_K ≤ (J − 1) h`" | Falso: ejemplo X1 (`PG(2,7)`), `W_K = 32 > 30` |
| X2 | "El criterio OD cubre todo el subcaso" | Falso: ejemplo X2 (`PG(2,13)`), margen de OD-1 igual a `−1` |
| X3 | "Vale `e ≥ (J − 1) h + k` en todo el subcaso" | Falso: `PG(2,q)` con `q ≥ 3` |
| X4 | "OD-1 falla solo en `p = 1`" | Falso: 7 de 13 fallas incluyen `p = 2` (`mapa_od.log`) |
| H | Teorema H vía D en el subcaso con `ν_2 ≥ k`, sin hipótesis extra | Abierto |

Lectura corta.
El subcaso queda probado cuando `ν_2 < k`.
Esa clase contiene la familia extremal `S_q` y todo el catálogo `|N| ≤ 10`.
Con `ν_2 ≥ k` queda un criterio cerrado en el régimen k (Teorema HB).
Fuera del régimen k, todos los casos probados cumplen OD.
Falta probar que siempre vale el Teorema HB o el criterio OD.

## 1. Marco

- `N` es un espacio lineal simple de rango 3. El punto `p` pesa `a_p`. Los demás pesan 1.
- `L_0` es la recta más larga por `p`. Sea `A = L_0 ∖ p` y `g_1 = |A|`.
- Los rayos son las demás rectas por `p`: `R_2, …, R_d`. Sea `B_i = R_i ∖ p` y `G_i = |B_i|`.
- Ordená los rayos con `g_2 = G_2 ≥ G_3 ≥ …`. Sea `h = g_2 − 1`.
- `k = Σ_{i≥2} G_i` es la cantidad de puntos fuera de `L_0`.
- Agujeros: `z_c = Σ_{i≥2} (G_i − c)^+` para `1 ≤ c ≤ h`. Sea `Z = {z_1 > … > z_h}`.
- Vale `z_c − z_{c+1} = #{i : G_i ≥ c + 1} ≥ 1`.
- Una recta externa es una recta que no pasa por `p`. Sea `ℱ` su conjunto y `e = |ℱ|`.
- `J = máx_{F∈ℱ} |F| − 2`. Demandas: `ν_i = Σ_{F∈ℱ} (|F| − 1 − i)^+` para `1 ≤ i ≤ J`.
- Vale `ν_i − ν_{i+1} = #{F ∈ ℱ : |F| ≥ i + 2} ≥ 1`, con `ν_{J+1} = 0`.
- Tablero: `r = g_1` filas de largo `k` y una fila de cada largo de `[1, k − 1] ∖ Z`.
- Una fila k mide `k`. Una fila de escalera mide menos que `k`.
- Identidad de área: `área = 2ν_1 + Σ_{i≥2} ν_i + e` (`MT`, Lema MT-Tablero (1)).
- En toda ronda `t` de D vale `2ν_1(t) + Σ_{i≥2} ν_i(t) + e = área libre + W(t)` (`OD` §2.1, paso 1).
- `W(t)` es el desperdicio acumulado. Una salida de valor `v` toma la menor fila libre de largo `≥ v`.
- (N1): `k ≥ h + J + 1` (`RY`, Lema 5(a)).
- Subcaso (HM): `p` está en una recta de longitud máxima de `N`.
- (HM) equivale a `g_1 ≥ J + 1`. Si `L_0` es máxima, `g_1 + 1 ≥ |F|` para toda `F`.
- Recíprocamente, `g_1 + 1 ≥ J + 2` y `g_1 ≥ G_i` dicen que `L_0` es máxima.
- Sea `q_1 = #{i : ν_i ≥ k}`. Como `ν` decrece, esos niveles son `1, …, q_1`.

Reducción. Supongamos que D termina con cadenas válidas (C1)+(C2).
Aplicá el Teorema MT con un punto pesado. Usá el Lema MT-Tablero con `φ` identidad. Sale el Teorema H.
Es decir: `h(N(a)^*)` es una O-sucesión pura para todo peso `a ≥ 1` de `p`.
La condición `u_0 ≥ 1` de `MT` vale: `u_0 = g_1 ≥ 1`.

## 2. Lema G: rectas por un punto de `L_0 ∖ p`

**Lema G.** Sea `a ∈ A`. Sea `N_a` la cantidad de rectas externas por `a`.
Sea `n_1(a)` la cantidad de esas rectas con 2 puntos.
Para `i ≥ 1` sea `ν_i(a) = Σ (|F| − 1 − i)^+` sobre las rectas externas `F` por `a`.

1. Las rectas externas por `a` parten `N ∖ L_0`. Cada una corta cada `B_i` en a lo sumo un punto.
2. `N_a ≥ g_2`.
3. `2 N_a = k + n_1(a) − ν_2(a)`. Para todo `s ≥ 1` vale `s N_a ≥ k − ν_s(a)`.
4. `e ≥ Σ_{a∈A} N_a` y `Σ_{a∈A} ν_i(a) ≤ ν_i`.
5. En consecuencia, `e ≥ g_1 g_2` y `2e ≥ g_1 k − ν_2`.

*Prueba.*

1. Una recta por `a` distinta de `L_0` no contiene a `p`. Corta a `L_0` solo en `a`.
   Cada punto `x ∉ L_0` está en la recta `ax`. Dos de esas rectas solo comparten `a`.
   Una recta externa con dos puntos de `B_i` sería `R_i`. Pero `R_i` contiene a `p`.
2. Por (1), los `g_2` puntos de `B_2` están en rectas distintas por `a`.
3. Sea `π_F = |F| − 1` para cada recta externa `F` por `a`. Por (1), `Σ_F π_F = k`.
   Para todo entero `j ≥ 1` vale `j + [j = 1] − (j − 2)^+ = 2`.
   Aplicá esa igualdad con `j = π_F` y sumá sobre las `N_a` rectas.
   Para la desigualdad, sumá `π_F ≤ s + (π_F − s)^+`.
4. Una recta externa corta a `A` en a lo sumo un punto.
   Luego las rectas externas por puntos distintos de `A` son distintas.
5. Sumá (2) sobre `a ∈ A`. Sumá (3) sobre `a ∈ A` y usá (4). ∎

## 3. Lema C: salidas por menor fila suficiente

Marco. Hay una fila de escalera por cada largo de `[1, k − 1] ∖ Z`.
Además cada salida tiene una fila k libre de reserva.
Sea `V` un multiconjunto de valores de salida en `[1, k − 1]`.
Procesá las salidas de `V` en cualquier orden.
Sea `a(l)` la multiplicidad de `l` en `V` y `s(l) = [l ∉ Z]`.

**Lema C.**

1. (Cola) Definí `Q(0) = 0` y `Q(l) = máx(0, Q(l − 1) + a(l) − s(l))` para `1 ≤ l ≤ k − 1`.
   La fila de escalera `l` se usa si y solo si `s(l) = 1` y `Q(l − 1) + a(l) ≥ 1`.
   El desperdicio total es `W(V) = Σ_{l=1}^{k−1} Q(l)`.
   Las filas usadas y `W(V)` no dependen del orden.
2. (Cota) Sea `m' = |V|`. Sea `η` la cantidad de agujeros que son valores de `V`.
   Sea `n' = m' − #{valores distintos de V fuera de Z}`. Entonces `W(V) ≤ n'(h + m' − η)`.
3. (Conjuntos) Si `V` no repite valores, sean `m = |V|` y `n = |V ∩ Z|`.
   Entonces `W(V) ≤ n(h + m − n) ≤ h m`.

*Prueba de (1).* Sea `w(v)` la fila que toma la salida de valor `v`.
Sea `Q*(l) = #{v ∈ V : v ≤ l < w(v)}`.
Si la fila `l` se usa, la usa un valor `v ≤ l`. Ese valor cuenta en `Q*(l − 1)` o en `a(l)`.
Supongamos `s(l) = 1` y un valor `v ≤ l` con `w(v) ≥ l`.
Si la fila `l` quedara libre siempre, `v` la habría tomado antes que `w(v)`. Luego se usa.
Cada largo menor que `k` tiene una sola fila.
Así `Q*(l) = Q*(l − 1) + a(l) − s(l)·[Q*(l − 1) + a(l) ≥ 1]`. Es la recursión de `Q`.
Cada salida aporta `w(v) − v` largos `l` con `v ≤ l < w(v)`. Sumá sobre `l`. ∎

*Prueba de (2).* El total `Σ (w(v) − v)` solo depende de las filas usadas.
Asigná valores a filas así. Un largo de escalera con llegadas atiende primero un valor propio.
Los demás valores esperan en una fila de espera FIFO.
Los atienden las filas de escalera sin llegadas, o una fila k al final.
Llamá excedentes a los valores que esperan. Su cantidad es `n'`. Los demás desperdician 0.
Fijá un excedente `j`, con llegada `a_j` y atención `d_j`. Todo largo de `[a_j, d_j)` es de un tipo:
- α: recibe excedentes. Es un agujero con llegadas o un largo de escalera con dos llegadas o más.
- β: es una fila de escalera sin llegadas. Atiende a un excedente anterior a `j`.
- γ: es neutro. Es un agujero sin llegadas o un largo de escalera con una sola llegada.

Contá cada tipo en `[a_j, d_j)`.
- Largos α: a lo sumo `1 +` los excedentes posteriores a `j` que llegan en `(a_j, d_j)`.
- Largos β: a lo sumo los excedentes anteriores a `j` que esperan en `a_j`.
- Largos γ: a lo sumo `N_γ ≤ (h − η) + (m' − n')`.

Un par de excedentes que esperan a la vez cuenta a lo sumo dos veces. Hay `C(n', 2)` pares.
Sumá sobre los excedentes: `W(V) ≤ n' + 2C(n', 2) + n' N_γ ≤ n'(h + m' − η)`. ∎

*Prueba de (3).* Sin repetidos, los excedentes son los valores en `Z`. Luego `n' = η = n`.
La función `t ↦ t(h + m − t)` crece en `[0, (h + m)/2]`.
Vale `n ≤ mín(h, m) ≤ (h + m)/2`. Luego `W(V) ≤ mín(h, m)·máx(h, m) = h m`. ∎

## 4. Lema R: la ronda 1 en el subcaso

**Lema R.** Valgan (HM) y `J ≥ 1`.

1. En la ronda 1, D ofrece `f_0 = … = f_J = k`.
2. Los niveles `1, …, q_1` pagan `k`. Los niveles `q_1 + 1, …, J` salen con valores `ν_i < k`.
3. Si `q_1 = 0`, D termina en la ronda 1 con la cadena `(ν_1, …, ν_J)`.
4. Si `q_1 ≥ 1`, toda salida encuentra fila. La cadena `(k^{q_1}, ν_{q_1+1}, …, ν_J)` es válida.
   Quedan las demandas `ν_i − k` para `i ≤ q_1`. Sus diferencias son las iniciales.
5. Sean `V = {ν_i : q_1 < i ≤ J}`, `m = J − q_1` y `n = |V ∩ Z|`.
   El desperdicio de la ronda 1 cumple `W_1 ≤ n(h + m − n) ≤ h m`.

*Prueba.*

1. Hay `g_1 ≥ J + 1` filas k.
2. Es la regla del prefijo de D con `f_i = k`.
3. Las salidas piden `J + 1` filas. Las `g_1 ≥ J + 1` filas k alcanzan. Los valores decrecen.
4. La parte regular retira `q_1 + 1` filas k. Quedan `g_1 − q_1 − 1 ≥ J − q_1` filas k.
   Hay una fila k por salida. Los valores de salida decrecen y son menores que `k`.
   Los niveles regulares pagan lo mismo. Sus diferencias no cambian.
5. La parte regular solo retira filas k. Queda una fila k de reserva para cada salida.
   Los valores de `V` son distintos. Aplicá el Lema C(3). ∎

## 5. Lema F: el nivel 1 solo

**Lema F.** Al comenzar una ronda, solo el nivel 1 está activo, con demanda `μ ≥ 1`.
Sean `x_1 ≥ … ≥ x_N` las filas libres y `W'` el desperdicio acumulado.
Definí `S_par = Σ_{j=1}^{⌊N/2⌋} x_{2j}`.
Definí `D_par = Σ_{j=1}^{⌊N/2⌋} (x_{2j−1} − x_{2j}) + [N impar]·x_N`.

1. D termina con cadenas válidas si y solo si `μ ≤ S_par`.
2. `2(S_par − μ) = e − W' − D_par`.
3. `D_par ≤ x_1`. Luego `e ≥ W' + x_1` implica que D termina.

*Prueba.*

1. Cada ronda regular retira las dos filas mayores y paga la segunda.
   La ronda `j` ofrece `x_{2j−1} ≥ x_{2j}`.
   Si el resto es menor que `x_{2j}`, el nivel sale. Toma dos filas `≥` resto. Termina.
   Si `μ ≤ S_par`, alguna ronda sale o el resto llega a 0.
   Si `μ > S_par`, todas las rondas pagan. Queda resto positivo con a lo sumo una fila. D falla.
   Las cadenas son `(x_{2j})` y la etiqueta final. Ocupan filas distintas y suficientes.
2. La identidad de área da `Σ x_i = 2μ + e − W'`. Además `2 S_par = Σ x_i − D_par`.
3. Vale `D_par = x_1 − Σ_{2j+1≤N} (x_{2j} − x_{2j+1}) − [N par]·x_N ≤ x_1`.
   Por (2), `e ≥ W' + x_1` da `S_par ≥ μ`. ∎

## 6. Teorema HA

**Teorema HA.** Valga (HM). Supongamos `J ≤ 1` o `ν_2 < k`.
Entonces D original termina en el tablero de `MT` con cadenas válidas (C1)+(C2).
Por la reducción de §1, `h(N(a)^*)` es una O-sucesión pura para todo `a ≥ 1`.

*Prueba.* Si `J = 0`, no hay demandas. Sea `J ≥ 1`. La hipótesis da `q_1 ≤ 1`.
Si `q_1 = 0`, aplicá el Lema R(3).
Sea `q_1 = 1`. Tras la ronda 1 solo queda el nivel 1, con demanda `μ = ν_1 − k`.
Si `μ = 0`, D termina. Si no, por el Lema F(3) basta `e ≥ W_1 + x_1`.
Vale `x_1 ≤ k`. Probamos `e ≥ W_1 + k`. Usamos tres cotas:

- (a) `W_1 ≤ (J − 1) h`, por el Lema R(5) con `m = J − 1`.
- (b) `e ≥ g_1 (h + 1)`, por el Lema G.
- (c) `2e ≥ g_1 k − ν_2 ≥ (g_1 − 1) k + 1`, por el Lema G y `ν_2 ≤ k − 1`.

Además `J ≤ g_1 − 1` por (HM) y `h ≤ g_1 − 1` porque `g_2 ≤ g_1`.

Caso `J = 1`. No hay salidas: `W_1 = 0`. Todas las rectas externas tienen 3 puntos o menos.
Luego `ν_2 = 0`, y (c) da `e ≥ g_1 k/2 ≥ k`.

Caso `J ≥ 2` y `g_1 ≥ 5`. Sea `λ = (g_1 − 3)/(g_1 − 1)`.
Combiná (b) con peso `λ` y (c) con peso `1 − λ`. Queda `e ≥ λ g_1 (h + 1) + k + 1/(g_1 − 1)`.
La desigualdad `λ g_1 (h + 1) ≥ (g_1 − 2) h` equivale a `g_1² − 3g_1 ≥ 2h`.
Vale, pues `2h ≤ 2g_1 − 2 ≤ g_1² − 3g_1` para `g_1 ≥ 5`.
Luego `e > (g_1 − 2) h + k ≥ (J − 1) h + k ≥ W_1 + k`.

Caso `J ≥ 2` y `g_1 = 4`. Entonces `J ≤ 3` y `h ≤ 3`.
Con peso `1/3` en (b) y `2/3` en (c) queda `e ≥ k + (4h + 5)/3`.
- Si `J = 2`: `(4h + 5)/3 ≥ h`. Luego `e ≥ k + h ≥ k + W_1`.
- Si `J = 3` y `h ≤ 2`: `(4h + 5)/3 ≥ 2h`. Luego `e ≥ k + 2h`.
- Si `J = 3`, `h = 3` y `k ≤ 10`: (b) da `e ≥ 16 ≥ k + 6`.
- Si `J = 3`, `h = 3` y `k ≥ 11`: (c) da `e ≥ (3k + 1)/2 ≥ k + 6`.

Caso `J = 2` y `g_1 = 3`. Entonces `h ≤ 2` y hay una sola salida, de valor `ν_2`.
`W_1` es el largo del tramo de agujeros consecutivos que empieza en `ν_2`.
Por (c), `e ≥ k + 1/2`. Como `e` es entero, `e ≥ k + 1`.
- Si `W_1 ≤ 1`, listo.
- Si `W_1 = 2`, los dos agujeros son consecutivos: `z_1 − z_2 = 1`.
  Entonces solo `B_2` tiene dos puntos o más. Luego `Z = {1, 2}` y `ν_2 = 1`.
  Por (N1), `k ≥ 5`. Por (c), `2e ≥ 3k − 1 ≥ 2k + 4`. Luego `e ≥ k + 2`.

Si `J ≥ 2`, (HM) da `g_1 ≥ 3`. Los casos cubren todo.
Las cadenas de la ronda 1 (Lema R) y del Lema F cumplen (C1)+(C2). ∎

Notas.
- La prueba solo usa la ronda 1 y el final con el nivel 1 solo. No usa los Lemas OD-1 ni OD-2.
- La hipótesis `ν_2 < k` mide las rectas externas de 4 puntos o más. Su exceso total es menor que `k`.
- Si además `k ≤ 2g_2 + J − 1`, la cota (b) sola alcanza.
  Ahí `e ≥ (J + 1)(h + 1) = (J − 1) h + 2g_2 + J − 1 ≥ (J − 1) h + k`.

**Corolario HA1 (familia `S_q`).** Sea Π un plano proyectivo de orden `q ≥ 2`, desarguesiano o no.
Sean `L_0`, `R_2` rectas por `p` y `F*` una recta sin `p`. Sea `S_q = {p} ∪ L_0 ∪ R_2 ∪ F*`.
Para todo peso `a ≥ 1` de `p`, `h(S_q(a)^*)` es una O-sucesión pura.

*Prueba.* Los rayos de `p` en `S_q` miden `(q, q, 1^{q−1})`. Luego `k = 2q − 1` y `Z = {1, …, q − 1}`.
Toda recta de Π sin `p` corta a `L_0 ∖ p` en un punto. Lo mismo vale para `R_2 ∖ p`.
Las rectas externas de `S_q` son tres clases. `F*` tiene `q + 1` puntos.
Hay `(q − 1)²` rectas de 3 puntos y `2(q − 1)` rectas de 2 puntos.
Luego `J = q − 1`, `ν_2 = q − 2 < k` y `g_1 = q = J + 1`. Aplicá el Teorema HA. ∎

Datos de `S_q`: `W_1 = (q − 1)(q − 2)` exacto, igual a la cota del Lema R(5). `e = q²`.
`PA` §5 verificó esta familia por cómputo hasta `q = 23`. El Corolario HA1 la cierra para todo `q`.

**Corolario HA2 (catálogo).** Los 38.159 pares `(N, p)` del subcaso con `|N| ≤ 10` cumplen `ν_2 < k` o `J ≤ 1`.
Para ellos vale el Teorema H por el Teorema HA. La hipótesis se verificó por cómputo (`control_teorema_a.log`).

La familia abstracta F1 de `scan_f1.py` cumple `ν_2 = t − 1 < k`. El Teorema HA la cubre entera.

## 7. Régimen k y Teorema HB (`ν_2 ≥ k`)

Definiciones.
- La Fase I son las rondas con dos niveles activos o más. La Fase II son las rondas con solo el nivel 1.
- Régimen k (RK): en toda ronda de la Fase I, las `p + 1` filas libres mayores miden `k`.
- `V' = {ν_i mod k : 2 ≤ i ≤ J}` sin los ceros, como multiconjunto.
- `W(V')` es la suma de cola del Lema C(1). Se calcula con `ν`, `k` y `Z`, sin simular D.
- (RK) se decide con la parte k de D: cuentas de filas k y salidas en orden. No exige la Fase II.

**Lema K.** Valgan (HM) y (RK).

1. La Fase I es válida: descenso estricto, salidas con fila y cadenas válidas.
2. El nivel `i ≥ 2` paga `k` exactamente `⌊ν_i / k⌋` veces. Luego sale con `ν_i mod k`, o se recorta si vale 0.
3. El desperdicio de la Fase I es `W_K = W(V')`. No depende del orden de las salidas.
4. D termina si y solo si vale una de dos condiciones.
   El nivel 1 termina en la Fase I. O vale `e − W_K ≥ D_par` al comenzar la Fase II.

*Prueba.*

1. En la ronda `t` de la Fase I vale `f_0 = … = f_p = k`.
   Los niveles con demanda `≥ k` forman un prefijo `1, …, q`. Pagan `k`.
   Todos los niveles activos pagaron lo mismo. Sus diferencias siguen iguales a las iniciales.
   Tras la parte regular quedan `p − q` filas k o más. Alcanzan para las salidas.
   Si `q = 0`, salen todos los niveles. Las `p + 1` filas k alcanzan.
2. Sigue de (1).
3. La parte regular solo retira filas k. Cada salida tiene una fila k de reserva.
   No hay desperdicio regular, pues `f_0 = f_1 = k`. Aplicá el Lema C(1) a `V'`.
4. Aplicá el Lema F con `W' = W_K`. ∎

**Teorema HB.** Valgan (HM), `ν_2 ≥ k` y (RK). Si `e ≥ W(V') + k`, D termina con (C1)+(C2).
En particular basta `e ≥ n'(h + m' − η) + k`, con `m'`, `η` y `n'` del Lema C(2) para `V'`.

*Prueba.* Por el Lema K(3), `W_K = W(V')`. Al comenzar la Fase II vale `x_1 ≤ k`.
Aplicá el Lema F(3). La segunda forma sigue del Lema C(2). ∎

**Corolario HB1.** Valgan (HM), `ν_2 ≥ k` y (RK). Supongamos `V'` sin repetidos y `k ≤ 2g_2 + J − 1`.
Entonces D termina con (C1)+(C2).

*Prueba.* Por el Lema C(3), `W(V') ≤ h m' ≤ h (J − 1)`.
Por el Lema G, `e ≥ g_1 g_2 ≥ (J + 1)(h + 1) = (J − 1) h + 2g_2 + J − 1 ≥ (J − 1) h + k`.
Aplicá el Teorema HB. ∎

Cobertura medida.
- `control_teorema_a.log`: 743 casos con `ν_2 ≥ k` en (RK). Los 743 cumplen las dos formas del Teorema HB.
- `mapa_od.log`: 977 casos en (RK). La forma exacta cubre 977. La forma con cota cubre 915.
- El menor valor de `e − W(V') − k` en (RK) fue 2 (`mapa_od.log`, ejemplo X1).

## 8. Dónde falla el argumento

### 8.1 Qué queda abierto

Queda abierto el caso `ν_2 ≥ k`, es decir `q_1 ≥ 2`, sin hipótesis extra.
Hay dos obstáculos precisos.

- (O1) Desigualdad del régimen k. Falta probar `e ≥ W(V') + k` desde la geometría.
  `V'` puede repetir un valor: `ν_i ≡ ν_j (mod k)`.
  Un valor repetido sobre el bloque de agujeros bajos salta el bloque entero.
  Entonces `W(V')` supera `(J − 1) h` (ejemplo X1). El Lema C(3) deja de valer.
- (O2) Salida del régimen k. Si las filas k se agotan con dos niveles activos, las ofertas bajan de `k`.
  Aparecen desperdicios regulares y salidas sobre reservas nuevas.
  Ahí solo queda el criterio OD. No tengo cota cerrada propia.

Además, la cota (c) del Lema G pierde fuerza. Con `ν_2 ≥ k` solo queda (b): `e ≥ g_1 g_2`.
El Lema G(3) con `s = q_1 + 1` da `e > (g_1 − 1) k/(q_1 + 1)`.
Para `q_1 ≥ 2` y `g_1 = J + 1`, esa cota no alcanza `(J − 1) h + k`.

### 8.2 Ejemplo X1: salida repetida en `PG(2,7)`

Coordenadas en `ejemplos.py` (`E1`). Lo halló `descenso.py`. Datos (`ejemplos.log`):

- Rayos `(7, 7, 2, 2, 1, 1, 1, 1)`. `k = 15`, `r = 7`, `J = 6`, `h = 6`, `Z = {1, 2, 3, 4, 5, 8}`, `e = 49`.
- `ν = (56, 16, 4, 3, 2, 1)`. `q_1 = 2`, pues `ν_2 = 16 = k + 1`.
- `V' = (1, 4, 3, 2, 1)`. El resto `ν_2 mod k = 1` repite `ν_6 = 1`.
- La salida repetida (valor 1) salta seis agujeros y cuatro reservas. Desperdicia 10.
- `W_K = 32 > (J − 1) h = 30`. Esto refuta X1.
- Fase II: `μ = 26`, `S_par = 28`, `D_par = 13`. Margen `e − W_K − D_par = 4`.
- Vale OD (margen de OD-1 igual a 3). Vale el Teorema HB exacto: `49 ≥ 32 + 15`.
- No vale la forma con cota: `35 + 15 > 49`.

### 8.3 Ejemplo X2: falla OD en `PG(2,13)`

Coordenadas en `ejemplos.py` (`E2_L0`, `E2_R2`, `E2_X`). Datos (`ejemplos.log`):

- 48 puntos. Rayos `(13, 13, 3, 3, 3, 2, 2, 2, 1^6)`. `k = 34`, `r = 13`, `J = 12`, `h = 12`, `e = 169`.
- `Z = {1, …, 10, 14, 21}`. `ν = (273, 114, 38, 10, 8, 7, 6, 5, 4, 3, 2, 1)`. `q_1 = 3`.
- OD-0 falla (margen `−43`). OD-1 falla (margen `−1`) en `p = 1`. OD-2 vale.
- (RK) vale. `V' = (12, 4, 10, 8, 7, 6, 5, 4, 3, 2, 1)`. El resto `ν_3 mod k = 4` repite `ν_9 = 4`.
- `W_K = 124`. El Teorema HB exacto vale: `169 ≥ 124 + 34`. La forma con cota no vale: `140 + 34 > 169`.
- Lema K exacto: `D_par = 29` y `e − W_K − D_par = 16`.

X2 refuta "OD cubre todo el subcaso". El Teorema HB lo cubre.

### 8.4 Ejemplo X3: `PG(2,q)`

En `PG(2,q)` todas las rectas son máximas: vale (HM). Los rayos miden `q`. `k = q²`, `h = J = q − 1`, `e = q²`.
Luego `(J − 1) h + k = (q − 2)(q − 1) + q² > e` para `q ≥ 3`.
Además `ν_2 = q²(q − 2) ≥ k`. El Teorema H ya vale ahí por el Corolario OD-PG.
Moraleja: la ruta "`W' ≤ (J − 1) h` más `e ≥ (J − 1) h + k`" no sirve en los casos densos.

### 8.5 Mapa empírico de los casos con `ν_2 ≥ k`

Fuente: `mapa_od.log`, 4.837 casos de la familia F2 (mismas semillas que `explora_f2.py`).
- 3.860 casos están fuera de (RK). Los 3.860 cumplen OD.
- 977 casos están en (RK). El Teorema HB exacto cubre los 977.
- OD falla en 13 casos. Los 13 están en (RK). El Teorema HB exacto cubre los 13.
- OD-1 falla en `p = 1` en los 13. También falla en `p = 2` en 7 y en `p = 3` en 3.
- El menor margen de Fase II en (RK) fue 4.

Fuente: `descenso_b.log`, búsqueda adversaria contra `e − W' − x_1'`.
- Los mínimos fueron 4, 2, 3, 4 y 6 para `q = 5, 7, 8, 9, 11`. Nunca negativos.

Conjetura F. En el subcaso, al comenzar la Fase II vale `e ≥ W' + x_1'`.
Supongamos la Conjetura F y la validez de la Fase I. Entonces el Lema F(3) cierra el subcaso.
Control de la Conjetura F: 48.054 casos (`control_teorema_a.log`), 39.239 (`cobertura_criterios.log`) y 4.837 (`mapa_od.log`).
No hay violaciones. El menor margen es 0, en un caso del catálogo cubierto por el Teorema HA.

## 9. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_teorema_a.py` | Lemas G, C, R, F y K; Teoremas A y B; grilla de la prueba de A; D en cada caso | 56.927 casos del subcaso, 40.000 del Lema C, 30.000 del Lema F, 23.050 de grilla. 0 fallas | `control_teorema_a.log` |
| `cobertura_criterios.py` | Cobertura de A, B y OD; D con (C1)+(C2) | 44.746 casos. A, B u OD cubren todos. D termina en todos | `cobertura_criterios.log` |
| `mapa_od.py` | Casos con `ν_2 ≥ k` en F2: (RK), OD por nivel, Teorema HB | 4.837 casos. Ver §8.5 | `mapa_od.log` |
| `ejemplos.py` | `S_5`, `S_7`, X1 y X2 con coordenadas, trazas y criterios | Ver §6 y §8 | `ejemplos.log` |
| `explora.py` | Catálogo (531 perfiles únicos) y 4.392 casos de `PG(2,q)` al azar | D termina en todos. OD vale en todos | `explora.log` |
| `explora_f2.py` | Familia F2: `L_0`, `R_2` completas en `PG(2,q)`, `q ≤ 17` | 5.962 casos. D termina en todos. OD falla en 13 | `explora_f2.log` |
| `scan_f1.py` | Familia abstracta F1 con `g_1 ≤ 20` | 161.804 perfiles. D y OD valen en todos | `scan_f1.log` |
| `caza_abstracta.py` | Espacios lineales abstractos al azar (`abstracto.py`) | 6.996 casos. D y OD valen en todos | `caza_abstracta.log` |
| `descenso.py` | Búsqueda adversaria del margen de Fase II en `PG(2,q)`, `q ≤ 13` | Sin fallas de D. Mínimos 8, 4, 8, 6, 8 y 10 | `descenso.log` |
| `descenso_b.py` | Búsqueda adversaria de `e − W' − x_1'` en `PG(2,q)`, `q ≤ 11` | Sin valores negativos. Mínimo 2 | `descenso_b.log` |

Programas auxiliares: `comun.py` (tablero, geometrías, ronda 1), `fase1.py` (Fase I y Fase II), `traza.py` (traza de D),
`busqueda_local.py` (evaluación y búsqueda simple), `abstracto.py` (generador abstracto).
`correr_todo.sh` regenera todos los registros en unos 15 minutos.
El código de D y de los criterios OD es el de `avances-2026-11-29/algoritmo-t/control_teorema_od.py`.

Comprobaciones independientes dentro de los controles:
- (C1)+(C2) se verifican con `verify_chains_C1_C2`, sin usar el algoritmo.
- El Lema G se verifica sobre las rectas reales de cada geometría. No usa el perfil numérico.
- El Lema F se prueba en 30.000 casos puros, con filas arbitrarias.
- En (RK), el desperdicio simulado de la Fase I es igual a `W(V')`.

## 10. Lectura para quien continúe

- El caso `ν_2 < k` queda cerrado. La prueba es corta: ronda 1, Lema C y final con un nivel.
- Para `ν_2 ≥ k` en (RK), probá `e ≥ W(V') + k` desde la geometría. Alcanza con `e ≥ W(V') + D_par`.
  El enemigo son los restos repetidos `ν_i ≡ ν_j (mod k)` sobre el bloque `{1, …, g_2 − g_3}`.
- Fuera de (RK), probá que valen OD-1 y OD-2. En toda la muestra valen.
- Ruta alternativa: probá la Conjetura F directamente. Cubre los dos regímenes.
- Otra alternativa: cambiá D en la parte k para evitar restos repetidos.
  `MT` acepta cualquier familia con (C1)+(C2). Pagar una vez con una fila `k − 1` corre el resto. No lo exploré.
- Los peores casos adversarios tienen rayos `(q, q, 2, 2, 1, …)`.
  Tienen una recta externa de `q + 1` puntos y muchas de 4 puntos.
  En ellos `ν_2 = k + 1`. El resto 1 cae en el agujero más bajo.
