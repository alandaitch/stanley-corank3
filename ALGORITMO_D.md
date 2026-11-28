# Algoritmo D: una variante demostrable de la regla voraz

Fecha: 27 de noviembre de 2026. Código del autor: carpeta `agente_prueba/`. Código del revisor: carpeta `revision/algoritmo_D/`.

## 0. Resumen

- La Conjetura G es falsa para el Algoritmo G. El coordinador dio contraejemplos reales.
- Este documento define una variante: el **Algoritmo D** ("salida descendente").
- D resuelve los tres contraejemplos de G. D no falla en ninguna prueba hecha con datos admisibles.
- Queda demostrado (secciones 4 y 5):
  - **Teorema A y Teorema A′**: dos criterios a priori. Si los datos los cumplen, D termina bien.
  - **Teorema B**: D termina bien en todo espacio lineal con `k ≥ 2J² − 2J − 2`. Alcanza `n ≥ 2K² − 9K + 10`.
  - **Teorema C**: D termina bien si hay muchas rectas largas. Cubre todo diseño `2-(v,m,1)` y todo plano proyectivo o afín, de cualquier orden.
  - **Corolario C3**: D termina bien en `c` rectas concurrentes de un plano de orden `q`. Esa familia contiene el contraejemplo 1.
  - **Corolario B2**: D termina bien en todo espacio lineal con `K ≤ 6`. Usa el Teorema B y un cómputo finito.
- No queda demostrado: que D termine bien en **todo** espacio lineal. Es la Conjetura D (sección 7).
- Cada lema se verificó por código en cada corrida (sección 6).
- La sección 9 es posterior. Mejora los criterios: fusiona los Teoremas A y A′, prueba que (S2) vale siempre y agrega dos teoremas.
- Ningún humano revisó este documento. Lo leyeron el coordinador y un agente revisor independiente (sección 6).

## 1. Datos y notación

Datos: enteros `K ≥ 3`, `k ≥ 1`, `n = K + k`. Un multiconjunto de enteros `m_L`, con `1 ≤ m_L ≤ K − 1`.
Sea `J = max m_L − 1`. Suponemos `J ≥ 1`.

Para `0 ≤ j ≤ J`:

```
β_j = cantidad de rectas con m_L ≥ j + 1.        b = β_0.
R_j = β_j + β_(j+1) + … + β_J     (1 ≤ j ≤ J).
```

Vale `β_0 ≥ β_1 ≥ … ≥ β_J ≥ 1`. Vale `R_j = Σ_L (m_L − j)^+`. Vale `R_j − R_(j+1) = β_j`.

**Tablero.** Tiene `K` filas de largo `k` (el "bloque"). Tiene una fila de cada largo `k−1, …, 1` (la "escalera").
Tiene `n − s` filas de largo `≥ s`, para `1 ≤ s ≤ k`. El área es `kK + C(k,2)`.

Hipótesis usadas:

- (F1) `Σ_(j=0..J) (j+1) β_j = kK + C(k,2)`. Equivale a: `área − (2R_1 + R_2 + … + R_J) = b`.
- (F2) `b ≥ n − 1`. Solo se usa en los Teoremas B y C.
- (F3) `J ≤ K − 2` y `J ≤ k − 1`.

Todo espacio lineal de rango 3 cumple (F1), (F2) y (F3). `L_0` es una recta mayor. (F2) es el teorema de de Bruijn y Erdős.
(F3): una recta `L ≠ L_0` tiene `m_L ≤ K − 1`. Tiene al menos `m_L` puntos fuera de `L_0`.

Objetivo: cadenas `t_1 ≥ t_2 ≥ … ≥ t_p`, con `p ≤ J`, enteros en `[1, k]`, con:

- (E1) `t_j > t_(j+1)`, salvo `t_j = t_(j+1) = k`.
- (E2) La suma de las etiquetas de nivel `j` vale `R_j`.
- (E3) Cada etiqueta ocupa una fila propia de largo `≥` etiqueta. Cada `t_1` ocupa dos filas.

## 2. El Algoritmo D

Estado: necesidades `ν_1, …, ν_J` (al inicio `ν_j = R_j`). Un conjunto `Λ` de filas libres (al inicio, todo el tablero).
Un entero `p` (al inicio `p = J`). Los niveles `1, …, p` están **activos**.
`|f|` es el largo de la fila `f`.

Repetí rondas `t = 1, 2, …` mientras `p ≥ 1`:

1. Ordená las filas libres por largo decreciente: `f_0, f_1, f_2, …`. La fila `f_j` es la fila **ofrecida** al nivel `j`.
2. Sea `q` el mayor índice `≤ p` tal que, para todo `i` con `1 ≤ i ≤ q`: `f_i` existe y `ν_i ≥ |f_i|`. Si el nivel 1 no cumple, `q = 0`.
3. Etiquetas **regulares**. Si `q ≥ 1`: para `i = 1, …, q`, el nivel `i` recibe la etiqueta `|f_i|`. Restá `|f_i|` de `ν_i`. Sacá `f_0, …, f_q` de `Λ`. `f_0` es la fila doble.
4. **Salidas**. Para `i = q+1, …, p`, en ese orden: sea `ρ_i = ν_i` (el **resto**).
   - Si `ρ_i = 0`: no hagas nada.
   - Si `ρ_i ≥ 1`: tomá la menor fila libre de largo `≥ ρ_i`. Si `i = 1`, tomá las dos menores. El nivel `i` recibe la etiqueta **final** `ρ_i`. Sacá esas filas de `Λ` (filas **reservadas**). Poné `ν_i = 0`.
5. La cadena de la ronda es: las etiquetas regulares de los niveles `1..q` y después las finales de los niveles `q+1..p`. Poné `p = q`.

D **termina bien** si en cada ronda: los restos cumplen `ρ_i > ρ_(i+1)`, o `ρ_i = ρ_(i+1) = 0`, para `q < i < p`; y el paso 4 encuentra cada fila que busca.

Diferencias con G: todos los niveles arrancan activos. Cada ronda es una cadena de filas consecutivas.
Un nivel sale cuando él, o un nivel anterior, no llena su fila. Paga el resto con una fila de largo casi exacto.
Los niveles profundos salen primero. Ningún nivel deja una etiqueta chica en una cadena que otro nivel necesita.

**Proposición 1.** Si D termina bien, sus cadenas cumplen (E1), (E2) y (E3).

*Demostración.* (E2): cada nivel `j` recibe etiquetas hasta que `ν_j = 0`. La suma es `R_j`.
(E1), parte regular: `|f_1| ≥ … ≥ |f_q|`. Dos filas distintas de igual largo miden `k`.
(E1), parte final: si `ρ_(q+1) ≥ 1` y `q ≥ 1`, la fila `f_(q+1)` existe. Si no existiera, no quedarían filas libres y el paso 4 fallaría.
Entonces `ρ_(q+1) < |f_(q+1)| ≤ |f_q|`. Los restos decrecen estrictamente. Un resto nulo no da etiqueta, y los siguientes son nulos.
La cadena usa los niveles `1, 2, …` sin saltos. Tiene a lo sumo `J` etiquetas, entre 1 y `k`.
(E3): cada etiqueta tiene su fila, de largo mayor o igual. La etiqueta regular de nivel 1 usa `f_0` y `f_1`. La final de nivel 1 usa dos filas. ∎

Por el Corolario 9 de `RESULTADO.md`: si D termina bien, el h-vector de `M` es una O-sucesión pura.

Ejemplo. Plano proyectivo de orden 3: `K = 4`, `k = 9`, `R = (24, 12)`. D da las cadenas `(9, 9)`, `(8, 3)`, `(6)`, `(1)`.
Ronda 1: tres filas de largo 9. Ronda 2: filas 9 y 8; el nivel 2 sale con resto 3 y toma la fila 3.
Ronda 3: filas 7 y 6. Ronda 4: el nivel 1 sale con resto 1 y toma las filas 1 y 2.

## 3. Lemas de la corrida

### Notación de la corrida

- `p_t`: cantidad de niveles activos al inicio de la ronda `t`. `q_t`: el valor de `q` en la ronda `t`. Vale `p_1 = J` y `p_(t+1) = q_t`.
- **Vida** `t_j`: cantidad de etiquetas regulares del nivel `j`. El nivel `j` es regular en las rondas `1, …, t_j`. Sale en la ronda `t_j + 1`. Vale `t_1 ≥ t_2 ≥ … ≥ t_J`.
- `z_t`: cantidad de filas reservadas antes de la ronda `t`. Cada nivel `≥ 2` reserva a lo sumo una fila. El nivel 1 sale en la última ronda. Entonces `z_t ≤ J − p_t`.
- `Δ_j(t) = ν_j − ν_(j+1)` al inicio de la ronda `t`, para `1 ≤ j < p_t`.
- `g_j(t) = |f_j(t)| − |f_(j+1)(t)|`, para `j ≥ 0`, si las dos filas existen.
- `r_j(t)`: cantidad de filas reservadas con largo estrictamente entre `|f_(j+1)(t)|` y `|f_j(t)|`.
- `c_j(t)`: cantidad de rondas `s < t` con `|f_(j+1)(s)| < k`. Son las **rondas de escalera** del nivel `j + 1`.
- **Desperdicio** `W`: largo total de las filas sacadas, menos lo pagado con peso (el nivel 1 pesa 2). Una ronda con `q ≥ 1` desperdicia `|f_0| − |f_1|`. Una fila reservada desperdicia (fila − resto).
- `T_w`: cantidad de rondas con `q ≥ 1` y `|f_1| < k`.
- Símbolos: `t_j` con subíndice de nivel es la vida, no una etiqueta. En el Lema 4, `e_1, e_2, …` son niveles. Desde el Lema 7, `e_j` es una cota.

### Hecho O (orden de consumo)

El paso 3 saca siempre las filas libres más largas. Una fila sacada no vuelve a estar libre.

- (O1) Una fila sacada en el paso 3 es al menos tan larga como toda fila libre posterior.
- (O2) Si una fila `c` no está libre y hay una fila libre más larga que `c`, entonces `c` está reservada.
- (O3) Si `f_(j+1)(t)` mide `k`, `g_j(t) = 0`. Si no, `g_j(t) = 1 + r_j(t)`.
- (O4) Con `j` fijo, cada fila reservada cuenta en `r_j(t)` para a lo sumo una ronda `t`.

*Demostración.* (O1) es la regla del paso 3.
(O2): suponé que `c` salió en el paso 3 de la ronda `s`. La fila libre más larga estaba libre en la ronda `s`. El paso 3 la habría sacado antes que `c`. Contradicción.
(O3): si `|f_(j+1)| = k`, también `|f_j| = k`. Si no: `f_j` y `f_(j+1)` son filas libres consecutivas. Una fila de largo estrictamente intermedio no está libre. Por (O2) está reservada.
Los largos de la escalera son distintos. Si `|f_j| < k`, hay `g_j − 1` largos intermedios. Si `|f_j| = k`, los largos intermedios son `|f_(j+1)| + 1, …, k − 1`. Son `g_j − 1`.
(O4): si el nivel `j+1` es regular en la ronda `t`, la fila `f_(j+1)(t)` sale en el paso 3. Por (O1), `|f_j(t+1)| ≤ |f_(j+1)(t)|`. Los intervalos abiertos de rondas distintas son disjuntos.
(O4) se usa solo en rondas donde el nivel `j+1` es regular, y en la ronda siguiente a la última de ellas. ∎

### Lema 1 (ronda 1)

En la ronda 1 las filas `f_0, …, f_J` miden `k`. Las etiquetas regulares de la ronda 1 valen `k`. Vale `g_j(1) = 0`.

*Demostración.* Por (F3), `J + 1 ≤ K − 1`. El bloque tiene `K` filas de largo `k`. ∎

### Lema 2 (diferencias)

Sea `1 ≤ j < p_t`. Entonces:

- (i) `Δ_j(t) = β_j − Σ_(s<t) g_j(s)`.
- (ii) `Δ_j(t) ≥ β_j − c_j(t) − z_t`.
- (iii) Si `f_j(t)` y `f_(j+1)(t)` existen: `Δ_j(t) − g_j(t) ≥ β_j − c_j(t) − 1 − z_t`.

*Demostración.* (i): al inicio `Δ_j = R_j − R_(j+1) = β_j`. En cada ronda `s < t` los niveles `j` y `j+1` son regulares. `Δ_j` baja `g_j(s)`.
(ii): por (O3), `g_j(s) = 0` salvo en las `c_j(t)` rondas de escalera. En ellas `g_j(s) = 1 + r_j(s)`.
Las filas contadas en `r_j(s)` se reservaron antes de la ronda `s`. Por (O4), `Σ_(s<t) r_j(s) ≤ z_t`.
(iii): el mismo conteo, con la ronda `t` incluida. Vale `g_j(t) ≤ 1 + r_j(t)`. ∎

### Lema 3 (identidad de área)

Al inicio de cada ronda: `área(Λ) = 2ν_1 + ν_2 + … + ν_p + b − W`.

*Demostración.* El área del tablero es área(Λ) más el largo de las filas sacadas. Ese largo vale lo pagado con peso más `W`.
Lo pagado con peso vale `(2R_1 + R_2 + … + R_J) − (2ν_1 + ν_2 + … + ν_p)`. Los niveles que salieron tienen necesidad 0. Usá (F1). ∎

### Lema 4 (el paso 4 elige bien)

Mirá el paso 4 de una ronda. Sean `e_1 < e_2 < …` los niveles que salen con resto positivo.

- (i) Suponé `ρ_(e_1) > ρ_(e_2) > …`. Suponé que existe una asignación inyectiva de esos niveles a filas libres, con fila `≥` resto, y dos filas para el nivel 1. Entonces el paso 4 encuentra todas sus filas.
- (ii) Sin otra hipótesis: si el paso 4 elige la fila `c` para el resto `ρ`: `|c| − ρ` es a lo sumo la cantidad de filas reservadas antes de esa elección.

*Demostración.* (i): el primer nivel toma la menor fila libre `c` con `|c| ≥ ρ_(e_1)`. Si la asignación dada no usa `c`, cambiá la fila del primer nivel por `c`.
Si la usa para otro nivel `e_i`, intercambiá. `e_i` recibe la fila vieja del primer nivel. Su largo es `≥ ρ_(e_1) > ρ_(e_i)`.
Queda una asignación válida que coincide con el paso 4 en el primer nivel. Repetí con los niveles siguientes. Para el nivel 1, tratá sus dos filas como dos pedidos con el mismo resto.
(ii): `c` es la menor fila libre con `|c| ≥ ρ`. Las filas de largo en `[ρ, |c|)` no están libres. Hay una por cada largo. `c` está libre y es más larga. Por (O2) están reservadas. ∎

### Lema 5 (cota del desperdicio)

Vale `T_w ≤ ⌊k/2⌋`. Mientras el nivel 1 no salió: `W ≤ T_w + C(J, 2)`.

*Demostración.* Una ronda con desperdicio tiene `f_1` en la escalera. Tiene `f_0` en la escalera, salvo que `f_0` sea la última fila libre del bloque. Eso pasa a lo sumo una vez. La escalera tiene `k − 1` filas. Entonces `2T_w − 1 ≤ k − 1`.
Pares: una ronda con `|f_1| = k` no desperdicia. Otra desperdicia `g_0 = 1 + r_0` por (O3). Por (O4) los `r_0` suman a lo sumo `J − 1`.
Finales: los niveles `2..J` reservan a lo sumo `J − 1` filas. La `l`-ésima desperdicia a lo sumo `l − 1` (Lema 4 ii). La suma es a lo sumo `C(J−1, 2)`.
Total: `T_w + (J − 1) + C(J−1, 2) = T_w + C(J, 2)`. ∎

### Lema 6 (no se agotan las filas)

Mirá el inicio de una ronda con `p ≥ 1`.

- (i) Suponé `W ≤ b − J + 1`. Sea `q + 1 ≤ p` el primer nivel que no cumple el paso 2. Si `ν_(q+1) ≥ 1`, entonces `f_(q+1)` existe y `ν_(q+1) < |f_(q+1)|`.
- (ii) Suponé `W ≤ b − C(J+1, 2)` y que algún nivel activo tiene necesidad positiva. Entonces existen `f_0, …, f_p`.

*Demostración.* (i) Suponé que `f_(q+1)` no existe. Hay `m ≤ q + 1` filas libres.
Caso `q ≥ 1`: `m = q + 1` y `ν_i ≥ |f_i|` para `1 ≤ i ≤ q`. Por el Lema 3:
`|f_0| + … + |f_q| ≥ 2|f_1| + |f_2| + … + |f_q| + ν_(q+1) + b − W`. Entonces `|f_0| − |f_1| ≥ 1 + b − W ≥ J`.
Pero `|f_0| − |f_1| ≤ 1 + r_0 ≤ 1 + z ≤ 1 + J − p ≤ J − 1`, porque `p ≥ q + 1 ≥ 2`. Contradicción.
Caso `q = 0` y `m = 1`: por el Lema 3, `|f_0| ≥ 2ν_1 + b − W ≥ J + 1`. Toda fila más corta que `f_0` está reservada (O2). Son a lo sumo `J − 1`.
Si `|f_0| < k`, sale `|f_0| − 1 ≤ J − 1`. Contradicción. Si `|f_0| = k`, sale `k − 1 ≤ J − 1`. Contradice (F3).
Caso `m = 0`: por el Lema 3, `0 ≥ 2 + b − W`. Contradicción.
(ii) Por el Lema 3, `área(Λ) ≥ 1 + C(J+1, 2)`. Las filas de largo `≤ J` tienen largos distintos, porque `J < k`. Suman a lo sumo `C(J+1, 2)`. Entonces `|f_0| ≥ J + 1`.
Toda fila más corta que `f_0` está libre o reservada (O2). Hay `z ≤ J − p` reservadas.
Si `|f_0| < k`, hay al menos `|f_0| − z ≥ p + 1` filas libres. Si `|f_0| = k`, hay al menos `1 + (k − 1) − z ≥ p + 1`. ∎

### Lema 7 (cotas de vida)

Sea `1 ≤ j ≤ J − 1`.

- (a) Si `R_(j+1) < k`, el nivel `j + 1` no es regular nunca: `t_(j+1) = 0`.
- (c) `t_(j+1) ≤ ⌊(n − 1)/(j + 2)⌋`.
- (e) Suponé `R_(j+1) ≥ k`. Sea `ĉ_j` el mayor `c ≥ 0` con `k + c + (j+2)·C(c, 2) ≤ R_(j+1)`. Si el nivel `j+1` está activo al inicio de la ronda `t`, entonces `c_j(t) ≤ ĉ_j`.

Definí, cuando `R_(j+1) ≥ k`: `e_j = min( ⌊(n−1)/(j+2)⌋ − 1 , ĉ_j )`. Entonces `c_j(t) ≤ e_j` para toda ronda `t ≥ 2` con el nivel `j+1` activo.

*Demostración.* (a): en la ronda 1 la fila ofrecida mide `k` (Lema 1). El nivel `j+1` no la llena.
(c): una ronda donde el nivel `j+1` es regular saca `j + 2` filas o más. El tablero tiene `n − 1` filas.
(e): sean `s_1 < s_2 < … < s_c` las rondas de escalera del nivel `j+1` anteriores a `t`. Ahí `c = c_j(t)`.
Afirmación: `|f_(j+1)(s_i)| ≥ |f_(j+1)(s_(i+1))| + j + 2`. En la ronda `s_(i+1)` las filas `f_0, …, f_(j+1)` están libres. Por (O1) no superan a `f_(j+1)(s_i)`, que ya salió.
Esa fila está en la escalera. Entonces las `j + 2` filas tienen largos distintos y menores que `|f_(j+1)(s_i)|`. La menor es `f_(j+1)(s_(i+1))`. Sale la afirmación.
La última mide al menos 1. Entonces las `c` etiquetas suman al menos `c + (j+2)·C(c, 2)`. La etiqueta de la ronda 1 vale `k`.
Las etiquetas regulares del nivel `j+1` suman a lo sumo `R_(j+1)`. Sale `c ≤ ĉ_j`.
Cota con `e_j`: la ronda 1 no es de escalera. Entonces `c_j(t) ≤ t − 2 ≤ t_(j+1) − 1`. Usá (c) y (e). ∎

## 4. Dos criterios: Teorema A y Teorema A′

Recordá: `e_j = min( ⌊(n−1)/(j+2)⌋ − 1 , ĉ_j )`, definido si `R_(j+1) ≥ k`. Depende solo de los datos.

**Teorema A.** Suponé (F1) y (F3). Suponé además:

- (S2) `⌊k/2⌋ + (J−1)(J+2)/2 ≤ b`.
- (S1) Para cada `j` con `1 ≤ j ≤ J − 1`: `R_(j+1) < k`, o `e_j + 2(J − j − 1) + 1 ≤ β_j`.

Entonces el Algoritmo D termina bien.

**Teorema A′.** Suponé (F1) y (F3). Suponé además:

- (S2′) `⌊k/2⌋ + J² ≤ b`.
- (S1′) Para cada `j` con `1 ≤ j ≤ J − 1`: `R_(j+1) < k`, o `e_j + (J − j) ≤ β_j`.

Entonces el Algoritmo D termina bien.

*Demostración del Teorema A.* Inducción en la ronda `t`. Suponé que las rondas anteriores no fallaron.
Por el Lema 5 y (S2): `W ≤ ⌊k/2⌋ + C(J,2) = ⌊k/2⌋ + (J−1)(J+2)/2 − (J − 1) ≤ b − J + 1`.

Paso 1. Sean `j` y `j+1` dos niveles que salen en la ronda `t`. Afirmación: `Δ_j(t) ≥ z_t + 1`.
Si `t = 1`: `Δ_j(1) = β_j ≥ 1` y `z_1 = 0`.
Si `t ≥ 2`: el nivel `j+1` fue regular en la ronda 1. Por el Lema 7 (a), `R_(j+1) ≥ k`. Por (S1), `e_j + 2(J − j − 1) + 1 ≤ β_j`.
Por los Lemas 2 (ii) y 7: `Δ_j(t) ≥ β_j − e_j − z_t ≥ 2(J − j − 1) + 1 − z_t ≥ z_t + 1`. Se usó `z_t ≤ J − p_t ≤ J − j − 1`.

Paso 2. Sea `q = q_t`. Si `q = p`, no sale nadie. Si no, el nivel `q + 1` no cumple el paso 2 del algoritmo.
Caso `ν_(q+1) = 0`: por el paso 1 y `ν ≥ 0`, vale `p = q + 1`. No hay nada que ubicar.
Caso `ν_(q+1) ≥ 1`: por el Lema 6 (i), `f_(q+1)` existe y `ν_(q+1) < |f_(q+1)|`. Por el paso 1, los restos decrecen. Las diferencias consecutivas son `≥ z_t + 1`. Solo el último resto puede ser 0.
Armá una asignación. El nivel `q + 1` recibe `f_(q+1)`. Si es el nivel 1, recibe `f_0` y `f_1`.
Sea `e` otro nivel que sale, con `ρ_e ≥ 1`. Los `z_t + 1` largos `ρ_e, …, ρ_e + z_t` son menores que `ρ_(e−1) ≤ ρ_(q+1) < |f_(q+1)|`.
Cada fila de esos largos está libre o reservada (O2). Hay a lo sumo `z_t` reservadas. Elegí una libre para `e`.
Las filas elegidas son distintas: sus rangos de largo son disjuntos. La asignación es inyectiva. Por el Lema 4 (i), el paso 4 encuentra sus filas.

Paso 3. La ronda `t` no falla. Cada ronda con `q ≥ 1` saca al menos dos filas. Una ronda con `q = 0` es la última.
El tablero es finito. Entonces la corrida termina con `p = 0`. Todas las necesidades valen 0. ∎

*Demostración del Teorema A′.* Inducción en la ronda `t`. Por el Lema 5 y (S2′): `W ≤ ⌊k/2⌋ + C(J,2) ≤ b − J² + C(J,2) = b − C(J+1, 2)`.

Paso 1′. Sean `j` y `j+1` dos niveles que salen en la ronda `t`. Afirmación: `Δ_j(t) ≥ 1`. Si `f_j(t)` y `f_(j+1)(t)` existen, `Δ_j(t) ≥ g_j(t)`.
Si `t = 1`: `Δ_j(1) = β_j ≥ 1` y `g_j(1) = 0`.
Si `t ≥ 2`: como antes, `R_(j+1) ≥ k`. Por (S1′), `e_j + (J − j) ≤ β_j`. Lema 2 (ii): `Δ_j(t) ≥ β_j − e_j − z_t ≥ (J − j) − (J − j − 1) = 1`.
Lema 2 (iii): `Δ_j(t) − g_j(t) ≥ β_j − e_j − 1 − z_t ≥ 0`.

Paso 2′. Sea `q = q_t < p`. Si `ν_(q+1) = 0`, vale `p = q + 1` por el paso 1′. No hay nada que ubicar.
Si `ν_(q+1) ≥ 1`: por el Lema 6 (ii) existen `f_0, …, f_p`. El nivel `q+1` falla por necesidad: `ν_(q+1) < |f_(q+1)|`.
Para dos niveles consecutivos que salen: `ν_(j+1) = ν_j − Δ_j(t) ≤ ν_j − g_j(t) < |f_j| − g_j(t) = |f_(j+1)|`.
Entonces cada nivel que sale tiene resto menor que su propia fila ofrecida. Asigná a cada nivel su fila ofrecida. Al nivel 1, `f_0` y `f_1`.
Por el Lema 4 (i), el paso 4 encuentra sus filas. Los restos decrecen por el paso 1′.

El paso 3 es igual al del Teorema A. ∎

## 5. Teoremas B y C

### Teorema B (régimen ralo)

**Teorema B.** Suponé (F1) y (F3). Suponé `b ≥ ⌊k/2⌋ + J²` y `k > (J−1)(J−2) + (J − 1/2)²/6`. Entonces D termina bien.
Con (F2), las dos condiciones valen si `k ≥ 2J² − 2J − 2`.
Entonces D termina bien en todo espacio lineal de rango 3 con `k ≥ 2J² − 2J − 2`.

*Demostración.* Se verifican las hipótesis del Teorema A′. (S2′) es la primera condición.
(S1′): fijá `j` con `R_(j+1) ≥ k`. Sea `d = J − j` y `β = β_j`. Vale `R_(j+1) = β_(j+1) + … + β_J ≤ d β`.
Si `β ≤ d − 1`: `R_(j+1) ≤ d(d − 1) ≤ (J−1)(J−2) < k`. Contradicción. Entonces `β ≥ d`. Sea `c_0 = β − d + 1 ≥ 1`.
Suponé `ĉ_j ≥ c_0`. Por la definición de `ĉ_j`: `k + c_0 + (j+2)·C(c_0, 2) ≤ R_(j+1) ≤ d (c_0 + d − 1)`.
Como `j + 2 ≥ 3`: `k ≤ d(d − 1) + (d + 1/2) c_0 − (3/2) c_0²`. El máximo de esa cuadrática en `c_0` es `(d + 1/2)²/6`.
Entonces `k ≤ d(d−1) + (d + 1/2)²/6 ≤ (J−1)(J−2) + (J − 1/2)²/6`. Contradicción.
Entonces `ĉ_j ≤ β − d`. Sale `e_j + (J − j) ≤ ĉ_j + d ≤ β_j`.
Con (F2): `b ≥ n − 1 = k + K − 1 ≥ k + J + 1`. Si `k ≥ 2J² − 2J − 2`, `k − ⌊k/2⌋ ≥ J² − J − 1`. Sale `b ≥ ⌊k/2⌋ + J²`.
Para `J ≥ 2`: `2J² − 2J − 2 − (J−1)(J−2) − (J − 1/2)²/6 = J² + J − 4 − (J − 1/2)²/6 > 0`. Para `J = 1` no hay pares `j`. ∎

**Corolario B1 (en términos de `n` y `K`).** Sea `n_0(K) = 2K² − 9K + 10`.
D termina bien en todo espacio lineal de rango 3 con `n ≥ n_0(K)`. `K` es el tamaño de la recta mayor.

*Demostración.* `J ≤ K − 2` y `2J² − 2J − 2` crece con `J`. Con `J = K − 2` vale `2K² − 10K + 10`. Sumá `K`. ∎

Valores: `n_0(4) = 6`, `n_0(5) = 15`, `n_0(6) = 28`, `n_0(7) = 45`, `n_0(8) = 66`, `n_0(10) = 120`, `n_0(12) = 190`.

### Teorema C (muchas rectas largas)

**Teorema C.** Suponé (F1), (F2) y (F3). Si `J = 1`, D termina bien.
Si `J ≥ 2`, `k ≥ J² − J − 4` y `β_(J−1) ≥ ⌊(n−1)/3⌋ + 2J − 4`, D termina bien.

`β_(J−1)` cuenta las rectas distintas de `L_0` con `m_L ≥ J`. Son las rectas con al menos `J + 1` puntos.

*Demostración.* Se verifican las hipótesis del Teorema A.
(S2): `b ≥ k + J + 1`. Alcanza `k + J + 1 − (J−1)(J+2)/2 ≥ k/2`. Equivale a `k ≥ J² − J − 4`. Con `J = 1` vale siempre.
(S1): sea `1 ≤ j ≤ J − 1` con `R_(j+1) ≥ k`. Entonces `e_j + 2(J − j − 1) + 1 ≤ ⌊(n−1)/(j+2)⌋ + 2(J − j − 1)`.
Eso es a lo sumo `⌊(n−1)/3⌋ + 2J − 4 ≤ β_(J−1) ≤ β_j`. ∎

**Corolario C1 (diseños y planos).** D termina bien para los parámetros de todo diseño `2-(v, m, 1)` con `m ≥ 3` y `v > m`.
Incluye todo plano proyectivo y todo plano afín, de cualquier orden.

*Demostración.* `K = m`, `J = m − 2`, `k = v − m`. Toda recta distinta de `L_0` tiene `m_L = m − 1 = J + 1`. Entonces `β_j = b` para `1 ≤ j ≤ J`.
El diseño tiene `b + 1` rectas: `b` no cuenta a `L_0`. Fisher: `b + 1 ≥ v`. Eso da `v − 1 ≥ m(m−1)`. Entonces `k ≥ (m−1)² = (J+1)² ≥ J² − J − 4`.
Además `β_(J−1) = b ≥ n − 1`. Y `(n−1) − ⌊(n−1)/3⌋ ≥ 2(n−1)/3 ≥ 2J − 4`, porque `n − 1 ≥ (J+2)(J+1)`.
Aplicá el Teorema C. Solo se usaron los tamaños de las rectas. ∎

Consecuencia: la conjetura de Stanley vale para el dual de todo diseño `2-(v, m, 1)`. Vale para el dual de todo plano proyectivo o afín, desarguesiano o no.
El Corolario 10 de `RESULTADO.md` lo da solo para `v ≤ 1000` y para planos de orden `≤ 64`.

**Corolario C2 (planos pinchados y extendidos).** D termina bien en estos espacios lineales, con `q ≥ 3`:

- un plano proyectivo de orden `q` menos `s` puntos de una recta, `0 ≤ s ≤ q − 1`;
- un plano afín de orden `q` más `s` puntos impropios, `1 ≤ s ≤ q + 1`.

*Demostración.* En los dos casos `K = q + 1`, `J = q − 1` y `n − 1 ≤ q² + q`. Vale `k ≥ q² − q ≥ J² − J − 4`.
Las rectas distintas de `L_0` con `q` puntos o más son al menos `q² + q − 1`.
Y `q² + q − 1 ≥ (q² + q)/3 + 2q − 6`. Aplicá el Teorema C. ∎

**Corolario C3 (rectas concurrentes).** Sea `q ≥ 2` y `3 ≤ c ≤ q + 1`. Tomá `c` rectas concurrentes de un plano proyectivo de orden `q`.
D termina bien en ese espacio lineal. El caso `q = 11`, `c = 4` es el contraejemplo 1 del Algoritmo G.

*Demostración.* `n = cq + 1`, `K = q + 1`, `k = (c−1)q`. Las rectas distintas de `L_0`: `c − 1` de `q + 1` puntos y `q²` de `c` puntos.
Entonces `J = q − 1` y `b = q² + c − 1`. `β_j = q² + c − 1` si `j ≤ c − 2`. `β_j = c − 1` si `c − 1 ≤ j ≤ q − 1`.
Se verifican las hipótesis del Teorema A.
(S2): `⌊k/2⌋ + (J−1)(J+2)/2 ≤ q²/2 + (q² − q − 2)/2 < q² ≤ b`.
(S1) con `j ≥ c − 2`: `R_(j+1) = (c−1)(q − 1 − j) < (c−1) q = k`.
(S1) con `j ≤ c − 3`: `e_j + 2(J − j − 1) + 1 ≤ ⌊cq/(j+2)⌋ + 2(q − j − 2) ≤ (q² + q)/3 + 2q − 6`.
Eso es a lo sumo `q² + 2 ≤ β_j`, porque `2q² − 7q + 24 > 0`. ∎

### Rectas de a lo sumo 6 puntos

**Corolario B2.** D termina bien en todo espacio lineal de rango 3 con `K ≤ 6`.
Entonces la conjetura de Stanley vale para toda matroide de corrango 3 cuyo dual es simple y tiene rectas de a lo sumo 6 puntos.

*Demostración.* El Corolario B1 cubre `n ≥ n_0(K)`, con `n_0(K) ≤ 28` para `K ≤ 6`.
El cómputo cubre todo multiconjunto admisible con `n ≤ 21`. Cubre también `K = 6` con `22 ≤ n ≤ 33` (sección 6).
Todo espacio lineal da un multiconjunto admisible (Lema 12 de `RESULTADO.md`). ∎

Para `K = 7` falta el rango `22 ≤ n ≤ 44`. Son unos `10^8` multiconjuntos admisibles. No se corrió acá. El coordinador lo corre aparte.

## 6. Verificación por computadora

Todo el código está en `agente_prueba/`. Los registros son los archivos `.log`.

### Archivos

- `algoD.py`: el Algoritmo D. Función `algoD(K, k, big)`.
- `pruebas.py`: corre una variante y chequea (E1), (E2), (E3) con `virtual_labels.check_labels`.
- `familias.py`, `corre_familias.py`: 364 juegos de parámetros de espacios reales y casos admisibles al azar.
- `teoremaA.py`: corre D y chequea con `assert` cada lema. Calcula las hipótesis de los Teoremas A y A′.
- `corolarios.py`: chequea que cada corolario implica las hipótesis de A o de A′.
- `adversario.py`, `fallasD.py`: datos al azar que cumplen solo (F1) y (F3).
- `kcuentas.py`, `k5.py`: todos los admisibles con `K` fijo.
- `rutaalfa.py`, `statsD.py`, `explora1.py`: mediciones de exploración.

### Resultados: D termina bien y pasa `check_labels`

| Prueba | Casos | Fallas de D |
|---|---|---|
| Contraejemplos de G (dos reales, uno admisible con `n = 34`) | 3 | 0 |
| Todos los admisibles con `4 ≤ n ≤ 21` | 361.524 | 0 |
| Todos los admisibles con `K = 5`, `22 ≤ n ≤ 36` | 1.262.974 | 0 |
| Todos los admisibles con `K = 6`, `22 ≤ n ≤ 33` | 4.979.211 | 0 |
| Planos proyectivos y afines de orden `≤ 30` | 57 | 0 |
| Diseños `2-(v, m, 1)` con `v ≤ 200` | 171 | 0 |
| Familias reales (planos pinchados, rectas concurrentes y otras) | 364 | 0 |
| Admisibles al azar (`K ≤ 16`, `k ≤ 90`) | 5.000 | 0 |

En las familias reales G falla en 2 casos. En los casos al azar G falla en 1.
Registros: `verif_exito.log`, `k5.log`, `k6.log`.

### Resultados: lemas y teoremas

- `teoremaA.py` chequea en cada ronda los Lemas 1, 2, 3 y 7. Chequea los Lemas 4 (ii) y 5 mientras vale (α) en la corrida; (α) valió en todas.
- Chequea el Lema 6 y las conclusiones de los pasos 1 y 1′ cuando valen las hipótesis de A o de A′.
- Corrió en todos los admisibles con `8 ≤ n ≤ 19` (105.227 casos), en las 364 familias y en 5.000 casos al azar. Ningún `assert` falló.
- `adversario.py`: 162.123 datos al azar con (F1) y (F3), sin pedir admisibilidad. En 124.374 valen las hipótesis de A o de A′. D termina bien en todos. D falla en 106; ninguno cumple las hipótesis.
- `corolarios.py`: las hipótesis de A o de A′ valen en: 2.280 juegos de parámetros de diseños (`m ≤ 40`); planos de orden `2..300`; 3.160 casos de rectas concurrentes (`q ≤ 80`); 400.000 vectores `β` al azar para cada uno de: Teorema B, Corolario B1, Teorema C.
- `estres.py`: 1.500 admisibles al azar con `K ≤ 30` y `k ≤ 400` (hasta `n = 427`). D termina bien y pasa todos los chequeos.
- Registro: `verif_lemas.log`.

### Revisión independiente

Un agente revisor leyó las secciones 1 a 5 y escribió código propio en `revision/algoritmo_D/`. Según su informe:

- No halló errores matemáticos ni huecos en la Proposición 1, el Hecho O, los Lemas 1–7 ni los Teoremas A, A′, B, C y sus corolarios.
- Reimplementó D. Las cadenas coinciden con `algoD.py`.
- Chequeó todos los lemas sin condición en 2.074.071 datos exhaustivos y 1.500.000 al azar con (F1) y (F3). Cero violaciones. Cero contraejemplos a A o A′.
- Reprodujo el cómputo del Corolario B2. Los conteos coinciden con `k6.log`.
- Las cotas de los Lemas 2, 4 (ii), 5 y 7 (e) se alcanzan con igualdad.

### Cobertura de los criterios

- Las 364 familias reales cumplen las hipótesis del Teorema A. Incluye los dos contraejemplos reales de G.
- Admisibles con (F2): los Teoremas A y A′ cubren todos los casos con `n ≤ 15`. Quedan sin cubrir 5, 6, 17 y 31 casos con `n = 16, 17, 18, 19`.
- Los casos sin cubrir tienen `b` cercano a `n − 1`. Fallan (S2) y (S2′). D termina bien igual.

## 7. Qué queda abierto

**Conjetura D.** El Algoritmo D termina bien para todo espacio lineal de rango 3.

Evidencia: la sección 6. Además, `fallasD.py` probó 296.528 datos al azar con (F1) y (F3).
D falló solo en datos que violan (F2) y (F4) a la vez: 192 fallas en 16.332 casos.
Con (F2), D no falló en 279.595 casos. (F4) es la condición diagonal: `Σ_(j≥0) min(j+1, β_j) ≤ k`.
Este documento no usa (F4) en ninguna demostración.

**Hecho observado (α), sin demostración.** En toda corrida probada, cada nivel que sale tiene resto menor que su propia fila ofrecida.
Equivale a: si el nivel `j` no llena su fila, el nivel `j + 1` tampoco llena la suya. `rutaalfa.py` lo midió en todos los admisibles con `10 ≤ n ≤ 18`, en 4.000 casos al azar y en las 364 familias.
En símbolos: `Σ_(s≤t) g_j(s) ≤ β_j` cuando los niveles `j` y `j+1` salen en la ronda `t`.

**Qué falta para demostrar la Conjetura D.** Dos desigualdades.

1. Vida corta con pocas rectas largas. Falta probar (α) cuando `R_(j+1) ≥ k` y `β_j < e_j + (J − j)`.
   Eso pide `k ≤ (J−1)(J−2) + (J−1/2)²/6`: es el régimen denso. La cota `z_t ≤ J − j − 1` es gruesa.
   Hay que contar solo las filas reservadas que caen entre las filas de los niveles `j` y `j+1`.
   (F4) debería entrar acá: da `R_(j+1) − k ≤ Σ_(i>j) (β_i − i − 1)^+ − Σ_(i≤j) min(i+1, β_i)`.
2. Desperdicio con `b` chico. Falta una cota mejor que `T_w ≤ ⌊k/2⌋` cuando `b < ⌊k/2⌋ + (J−1)(J+2)/2`.
   Con (F2) eso pide `k < J² − J − 4`. Las rondas profundas sacan muchas filas: `T_w` real es mucho menor.

**Rango finito pendiente.** El Corolario B1 cubre `n ≥ 2K² − 9K + 10`. El cómputo cubre `n ≤ 21`, y `K ≤ 6` completo.
Queda: `K = 7` con `22 ≤ n ≤ 44`; `K = 8` con `22 ≤ n ≤ 65`; en general `22 ≤ n < 2K² − 9K + 10`.
En ese rango, los Teoremas A, A′ y C cubren muchos casos: diseños, planos, planos pinchados, rectas concurrentes.

**Sobre el Algoritmo G.** No se demostró nada sobre G. G es falso en general. D lo reemplaza.
Los tres riesgos de G quedan resueltos por diseño en D:
(i) los niveles salen de abajo hacia arriba; (ii) el resto de un nivel va a la cadena de su propia ronda; (iii) no hay regla de disponibilidad.

**Advertencia.** Ningún humano revisó estas demostraciones. La verificación numérica cubre cada lema, no reemplaza la revisión humana.

## 8. Cambios por la revisión

El revisor no refutó ningún enunciado. No cambió ningún lema, teorema ni corolario. Cambios hechos:

1. Sección 5: se corrigió la cita de `RESULTADO.md`. El Corolario 10 llega a `v ≤ 1000` y a planos de orden `≤ 64`.
2. Sección 2: la frase sobre cuándo sale un nivel ya no afirma el hecho (α).
3. Lema 4: la hipótesis de restos decrecientes quedó solo en (i). El punto (ii) no la usa.
4. Hecho O: se aclaró en qué rondas se usa (O4).
5. Corolario C1: se agregó `v > m` y se aclaró que `b` no cuenta a `L_0`.
6. Notación: se avisó de los símbolos con dos usos (`t_j`, `e_j`).
7. Sección 6: se precisó qué lemas chequea `teoremaA.py` y bajo qué condición. Se agregó `estres.py` y la revisión independiente.

## 9. Mejoras del coordinador (27 de noviembre de 2026)

Esta sección es posterior a la revisión de las secciones 1 a 8. Usa su notación y sus lemas.
Estado de revisión: un segundo agente revisor independiente leyó esta sección y escribió un motor propio del algoritmo (`revision/seccion9/`). No encontró errores ni huecos. Señaló cuatro detalles de redacción, ya corregidos. Ningún humano la revisó.

### Lema SK (cota de Stanton y Kalbfleisch)

Sea `S` un espacio lineal de rango 3. Sea `L_0` una recta de `K` puntos. Sea `k = n − K`. Entonces `b ≥ K² k / (K + k − 1)`.

*Demostración.* Sean `L_1, …, L_c` las rectas que cortan a `L_0` en un punto. Sea `x_i` la cantidad de puntos de `L_i` fuera de `L_0`.
Cada punto exterior está en `K` de esas rectas: una por cada punto de `L_0`. Entonces `Σ x_i = K k`.
Cada par de puntos exteriores está en una sola recta. Entonces `Σ x_i (x_i − 1) ≤ k (k − 1)`.
Por Cauchy–Schwarz, `Σ x_i² ≥ (K k)² / c`. Entonces `(K k)² / c ≤ k (k − 1) + K k`. Sale `c ≥ K² k / (K + k − 1)`. Además `b ≥ c`. ∎

### Proposición S2

Todo espacio lineal de rango 3 con `J ≥ 1` cumple (S2): `⌊k/2⌋ + (J−1)(J+2)/2 ≤ b`.

*Demostración.* `(J−1)(J+2)` crece con `J`. Hay tres casos.

Caso `k ≤ K`. Por (F3), `J ≤ k − 1`. El lado izquierdo es a lo sumo `k/2 + (k−2)(k+1)/2 = (k² − 2)/2`.
Por el Lema SK, `b ≥ K² k / (2K − 1) > K k / 2 ≥ k² / 2`.

Caso `K ≤ k ≤ K²`. Por (F3), `J ≤ K − 2`. El lado izquierdo es a lo sumo `k/2 + K(K−3)/2`.
Por el Lema SK alcanza `K² k / (K + k − 1) ≥ k/2 + K(K−3)/2`. Multiplicá por `2(K + k − 1)`.
Queda `G(k) ≥ 0`, con `G(k) = −k² + (K+1)² k − K(K−1)(K−3)`.
`G` es cóncava. `G(K) = K(5K − 2) > 0`. `G(K²) = K³ + 5K² − 3K > 0`. Entonces `G ≥ 0` en `[K, K²]`.

Caso `k ≥ K²`. Por (F2), `b ≥ k + K − 1`. Alcanza `k/2 + K − 1 ≥ K(K−3)/2`. Vale porque `k ≥ K²`. ∎

### Teorema A* (fusión de los Teoremas A y A′)

Condición nueva:

- (S1*) Para cada `j` con `1 ≤ j ≤ J − 1`: `R_(j+1) ≤ k`, o `e_j + (J − j) ≤ β_j`.

**Teorema A*.** Suponé (F1), (F3), (S2) y (S1*). Entonces el Algoritmo D termina bien.

(S1) implica (S1′). (S1′) implica (S1*). (S2′) implica (S2). Entonces el Teorema A* contiene a los Teoremas A y A′.
Con la Proposición S2: en un espacio lineal de rango 3, (S1*) sola alcanza.

*Demostración.* Inducción en la ronda `t`. Suponé que las rondas anteriores no fallaron.
Por el Lema 5 y (S2): `W ≤ ⌊k/2⌋ + C(J,2) ≤ b − J + 1`. Es la misma cuenta del Teorema A.

Hecho 1 (nivel con `R = k`). Sea `2 ≤ i ≤ J` con `R_i = k`. Suponé que la ronda 1 no falló. Entonces `R_1 ≥ … ≥ R_i = k > R_(i+1)`.
En la ronda 1 las filas miden `k` (Lema 1). Los niveles `1, …, i` reciben la etiqueta `k`. Los niveles más profundos salen. Entonces `p_2 = i`.
Desde la ronda 2, la necesidad del nivel `i` vale 0. El nivel `i` sale en la ronda 2 con resto 0.

Hecho 2 (diferencia exacta). Sea `1 ≤ j < p_t`. Sea `S_j(t)` el conjunto de filas reservadas contadas en `r_j(s)` para alguna ronda `s < t`.
Por el Lema 2 (i), (O3) y (O4): `Δ_j(t) = β_j − c_j(t) − |S_j(t)|`.
Cada fila de `S_j(t)` es más larga que `f_(j+1)(s)` para su ronda `s`. Esa fila salió en el paso 3. Por (O1), mide al menos lo que mide cada fila libre de la ronda `t`.
Entonces cada fila de `S_j(t)` es más larga que toda fila libre de la ronda `t`.

Sea `N_t` el conjunto de filas reservadas antes de la ronda `t` que son más cortas que alguna fila libre de la ronda `t`.
`S_j(t)` y `N_t` son disjuntos. Los dos contienen solo filas reservadas antes de la ronda `t`. Entonces `|S_j(t)| + |N_t| ≤ z_t ≤ J − p_t`.

Paso 1. Sean `j` y `j+1` dos niveles que salen en la ronda `t`, con `ν_(j+1)(t) ≥ 1`. Afirmación: `Δ_j(t) ≥ |N_t| + 1`.
Si `t = 1`: `Δ_j(1) = β_j ≥ 1` y no hay filas reservadas.
Si `t ≥ 2`: el nivel `j+1` fue regular en la ronda 1. Por el Lema 7 (a), `R_(j+1) ≥ k`. Si `R_(j+1) = k`, el Hecho 1 da `ν_(j+1)(t) = 0`. Entonces `R_(j+1) > k`.
Por (S1*), `e_j + (J − j) ≤ β_j`. Por el Hecho 2 y el Lema 7: `Δ_j(t) ≥ β_j − e_j − |S_j(t)| ≥ (J − j) − |S_j(t)|`.
Como `j + 1 ≤ p_t`: `|S_j(t)| + |N_t| ≤ J − j − 1`. Sale `Δ_j(t) ≥ |N_t| + 1`.

Paso 2. Sea `q = q_t < p`. Sea `i` con `q < i < p`. Si `ν_(i+1) ≥ 1`, el paso 1 da `ρ_i > ρ_(i+1)`.
Si `ν_(i+1) = 0`, vale `ρ_i > ρ_(i+1)` o los dos restos valen 0. Entonces los restos cumplen la condición del algoritmo.
Los restos positivos forman un tramo inicial estrictamente decreciente. Los demás valen 0.
Si `ν_(q+1) = 0`, todos los restos valen 0. No hay nada que ubicar.
Si `ν_(q+1) ≥ 1`: por el Lema 6 (i), `f_(q+1)` existe y `ν_(q+1) < |f_(q+1)|`. Armá una asignación.
El nivel `q+1` recibe `f_(q+1)`. Si es el nivel 1, recibe `f_0` y `f_1`.
Sea `e ≥ q + 2` un nivel que sale con `ρ_e ≥ 1`. Mirá los largos del intervalo `[ρ_e, ρ_(e−1))`. Son `Δ_(e−1)(t)` largos.
Todos son menores que `ρ_(q+1) < |f_(q+1)| ≤ k`. Hay una sola fila de cada largo. Cada una está libre o reservada (O2).
Las reservadas están en `N_t`. Por el paso 1, `Δ_(e−1)(t) ≥ |N_t| + 1`. Entonces el intervalo tiene una fila libre. Elegila para `e`.
Los intervalos de niveles distintos son disjuntos. Las filas elegidas son distintas y más cortas que `f_(q+1)`. El paso 3 no las saca.
La asignación es inyectiva. Por el Lema 4 (i), el paso 4 encuentra sus filas.

Paso 3. Es igual al paso 3 del Teorema A. ∎

### Teorema B* (régimen ralo, cota mejorada)

**Teorema B*.** El Algoritmo D termina bien en todo espacio lineal de rango 3 con `k > (J−1)(J−2) + (J − 1/2)²/6`.
En particular, termina bien si `6n ≥ 7K² − 41K + 79`.

*Demostración.* La Proposición S2 da (S2). La prueba del Teorema B obtiene (S1′) con esa sola hipótesis sobre `k`. (S1′) implica (S1*). Aplicá el Teorema A*.
Segunda frase: `J ≤ K − 2` y la cota crece con `J`. Con `J = K − 2` la hipótesis es `6k > 7K² − 47K + 78,25`.
Con enteros equivale a `6k ≥ 7K² − 47K + 79`. Sumá `6K`. ∎

Menor `n` cubierto para cada `K`: todo `n` si `K ≤ 4`; 9 si `K = 5`; 15 si `K = 6`; 23 si `K = 7`; 34 si `K = 8`; 47 si `K = 9`; 62 si `K = 10`; 100 si `K = 12`.
El Teorema B daba 15, 28, 45, 66, 91, 120 y 190 para `K = 5, 6, 7, 8, 9, 10, 12`.

### Lema F4 (cota diagonal)

En todo espacio lineal de rango 3, para `0 ≤ j ≤ J − 1`: `R_(j+1) ≤ k + C(u, 2)`, con `u = β_(j+1) − j − 1`. Si `u ≤ 1`, el término `C(u, 2)` vale 0.

*Demostración.* Ordená las rectas distintas de `L_0`: `m_1 ≥ m_2 ≥ …`. La recta `i` tiene al menos `m_i` puntos fuera de `L_0`.
Comparte a lo sumo un punto con cada recta anterior. Entonces aporta al menos `m_i − i + 1` puntos exteriores nuevos. Sale `Σ_i (m_i − i + 1)^+ ≤ k`.
Las rectas con `m_i ≥ j + 2` son las primeras `β_(j+1)`. Para cada una: `m_i − j − 1 ≤ (m_i − i + 1)^+ + (i − j − 2)^+`.
Sumá sobre `i ≤ β_(j+1)`: `R_(j+1) ≤ k + Σ_(i=j+3..β_(j+1)) (i − j − 2) = k + C(β_(j+1) − j − 1, 2)`. ∎

### Teorema E (a lo sumo una recta larga)

**Teorema E.** En todo espacio lineal de rango 3, (S1*) vale para cada `j ≥ (J − 2)/2`.
Entonces el Algoritmo D termina bien en todo espacio lineal de rango 3 con `J ≤ 4`.

`J ≤ 4` dice: toda recta distinta de `L_0` tiene a lo sumo 6 puntos. `L_0` puede tener cualquier tamaño.

*Demostración.* Sea `j ≥ (J − 2)/2` con `R_(j+1) > k`. Sea `u = β_(j+1) − j − 1`. Por el Lema F4, `C(u, 2) ≥ 1`. Entonces `u ≥ 2`.
Por definición de `ĉ_j`: `ĉ_j + (j+2)·C(ĉ_j, 2) ≤ R_(j+1) − k ≤ C(u, 2)`.
Si `ĉ_j ≥ u`, el lado izquierdo es al menos `u + 3·C(u, 2) > C(u, 2)`. Entonces `ĉ_j ≤ u − 1`.
Sale `e_j + (J − j) ≤ u − 1 + J − j = β_(j+1) + (J − 2j − 2) ≤ β_(j+1) ≤ β_j`. Eso es (S1*) para `j`.
Si `J ≤ 4`, todo `j ≥ 1` cumple `j ≥ (J − 2)/2`. La Proposición S2 da (S2). Aplicá el Teorema A*. ∎

### Corolario F (rectas de a lo sumo 7 puntos)

El Algoritmo D termina bien en todo espacio lineal de rango 3 con `K ≤ 7`, salvo en casos de a lo sumo 22 puntos. El Teorema 10 de `RESULTADO.md` cubre esos casos con el Algoritmo G.
Entonces la conjetura de Stanley vale para toda matroide de corrango 3 cuyo dual es simple y tiene rectas de a lo sumo 7 puntos.

*Demostración.* Si `K ≤ 6`, vale `J ≤ 4`: aplicá el Teorema E. Sea `K = 7`. Si `J ≤ 4`, aplicá el Teorema E.
Si `J = 5`, el Teorema B* cubre `k ≥ 16`, es decir `n ≥ 23`. El Teorema 10 cubre `n ≤ 29`. ∎

Para `K = 8`: `J ≤ 6`. El Teorema B* cubre `n ≥ 34`. El Teorema 10 cubre `n ≤ 29`. Queda `30 ≤ n ≤ 33`.
Una corrida cubre ese rango: el Algoritmo D termina bien en los 44.305.124 multiconjuntos admisibles con `K = 8` y `30 ≤ n ≤ 33` (`logs/virtual_d_k8_30_33.log`). Entonces la conjetura vale también con rectas de a lo sumo 8 puntos.

### Qué queda abierto después de estas mejoras

La Conjetura D queda reducida a un solo hueco: los pares `j < (J − 2)/2` con `R_(j+1) > k` y `β_j < e_j + (J − j)`.
El hueco 2 de la sección 7 (desperdicio con `b` chico) ya no existe en espacios lineales: lo cierra la Proposición S2.
La condición (S1′) no es necesaria. Ejemplo: 6 rectas de `K ≥ 9` puntos en posición general, con sus 15 puntos de cruce. Ahí `R_2 = k` y `β_1 = 5`.
El par `j = 1` no cumple (S1′). Cumple (S1*) porque `R_2 ≤ k`.
La condición (S1*) tampoco es necesaria. El revisor halló 754 espacios lineales reales donde no vale. El Algoritmo D termina bien en todos.
Rango pendiente: `J ≥ 5`, `K ≥ 9`, `n ≥ 30` y `6n < 7K² − 41K + 79`.

### Verificación numérica de esta sección

Script: `virtual_d_hip.py`, en la carpeta principal. Registros: `logs/virtual_d_hip_*.log`.

- `python3 virtual_d_hip.py azar 1 60000` y `azar 2 60000`: 120.000 datos al azar con (F1) y (F3). En 89.211 valen (S2) y (S1*). El Algoritmo D termina bien en todos. En 1.728 de ellos (S2) vale con igualdad. Sin las hipótesis, el Algoritmo D falla en 1.218.
- `python3 virtual_d_hip.py chico 40`: los 1.053 datos de área hasta 40. Sin contraejemplos al Teorema A*.
- `python3 virtual_d_hip.py sk 45`: (S2) vale con `b = max(n − 1, cota SK)` en 1.081.278 ternas `(K, k, J)` con `K ≤ 45`.
- `python3 virtual_d_hip.py adm 6 18`: admisibles con (F2) y la cota SK. (S2) vale en todos. (S1*) vale en todos los casos con `J ≤ 4` y en todos los ralos. El Teorema A* cubre los 46.251 casos.
- Revisor de esta sección (`revision/seccion9/`): motor propio que chequea cada hecho en cada ronda. 634.113 datos exhaustivos de área hasta 140 y 600.000 al azar hacia los bordes de (S2) y (S1*): sin contraejemplos. 405.861 espacios lineales reales: el Lema SK, la Proposición S2, el Lema F4 y los Teoremas B* y E no fallan.
- `virtual_d.py` es una implementación del Algoritmo D escrita por el coordinador. Coincide con `agente_prueba/algoD.py` en los 195.101 admisibles con `4 ≤ n ≤ 20`.
