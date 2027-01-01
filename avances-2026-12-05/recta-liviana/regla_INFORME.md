5 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

# Una regla explícita para la recta fija con anfitriones livianos

Carpeta: `avances-2026-12-05/recta-liviana/`.
Referencias: `RL5` = `RESULTADO.md` de esta carpeta (Teorema RL5). `RF` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (pilas de recta fija, Lema de núcleos, Conjetura RLω). `HOM` = `avances-2026-12-05/homogeneo/RESULTADO.md`. `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (Teorema T, Lema de fichas). `INS` = `avances-2026-12-02/insercion/RESULTADO.md`. `CUB` = `avances-2026-12-05/cubrimiento/RESULTADO.md` (Lema de puntos libres).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| MIN | Los `ω` de los certificados de RL5 no tienen estructura visible. Los `σ` tienen la forma "primero libre, resto decreciente" en el 51 % de las construcciones | **Probado por cómputo** (§2): conteo sobre el paquete |
| R2 | **Teorema R2 (regla de dos órdenes)**: con `|R| ≤ 5` en posición general y la hipótesis de RL5, alguna de las construcciones `(σ, ω)` de la regla R2 es una pila de recta fija anidada | **Probado por cómputo** (§3): `12.483` cámaras, todas `unsat` con z3 |
| R2' | Alcanza con `r_1` entre los 4 puntos más pesados: 8 construcciones por cámara. Con `r_1` el más pesado no alcanza | **Probado por cómputo** (§3) |
| SON | La regla R2 con 6, 7 y 8 puntos | **Evidencia** (§4): `397/400`, `282/300`, `175/200`. Falla sobre todo con pesos de `R` casi iguales y fusiones densas |
| TP | **Teorema TP**: si los pares de cada lugar son incomparables en el orden de pares y el cociente por lugares no tiene ciclos, todo orden topológico cumple `(F)`. Vale para todo `k` y todo peso de `L` | **Probado** (§5.1). Control: `711` instancias |
| BOR | **Lema de bordes**: el criterio exacto de la recta fija escrito con las restas `D_s` de `(F)` | **Probado** (§5.2) |
| AE | **Lema AE (absorción exacta)**: el punto más liviano de `R`, si es privado, se agrega al final sin tocar la pila del resto. Vale para todo peso de `L` | **Probado** (§5.3). Control: `600` instancias |
| AE1 | Si el punto más liviano de `R` es privado y quedan 2 puntos de `L` fuera de sus rectas, RLω para `N` sale de RLω para una instancia con un punto menos | **Probado** (§5.3), sale de AE |
| PREV | La Conjetura RLω ya vale, para todo peso de `L`, en los casos de los Teoremas G1, G2 y D de `INS` y del Teorema RH7 de `HOM` | **Probado** (§5.4): esas pruebas dan `(F)` con un `ω` fijo |
| GEN | Una regla explícita, o una prueba, para todo `k` | **Abierto**. No lo logré (§6) |

Lectura corta.
- La regla R2 usa dos órdenes de los lugares, los dos sacados del Teorema T. Cada lugar fusionado va en la trayectoria de su ficha que muere primero.
- R2 no usa los pesos, salvo para armar `σ`. Con `k ≤ 5` alcanza siempre: es una prueba de RLω para `|R| ≤ 5` en posición general, sin búsqueda.
- Con más puntos R2 falla en un 6 % (`k = 7`) y en un 12 % (`k = 8`) de las muestras. Hay pila de recta fija en todos esos casos: falla la regla, no la conjetura.
- Lo que sí vale para todo `k`: un criterio combinatorio (Teorema TP) que da `(F)` y explica por qué sirven las dos reglas.
- Las fallas de R2 caen donde el problema se parece a la Conjetura HI de `HOM`: pesos de `R` casi iguales y patrones densos.

---

## 1. Marco y reglas

Uso la notación de `RF` §6.12. `σ = (r_1, …, r_k)`. Escribo los puntos por su posición en `σ`: el par `(s, t)` con `s < t` es la recta `r_s r_t`.
En la etapa `s` la ficha `t` está en el lugar del par `(s, t)`. La **distancia** del par es `g = t − s`.
La hipótesis es la de RL5: cada anfitrión pesa a lo sumo lo que pesa cada punto de `R`.

**Forma de `σ`.** `r_1` cualquiera. El resto en el orden de la cámara, del más pesado al más liviano.
Con pesos enteros y empates, el orden de los empatados es el de los índices.

**Representante de un lugar.** Para un lugar `u`, su representante es el par de `u` con la ficha que muere primero: el menor `t`, y entre esos el menor `s`.
Un lugar sin fusión tiene un solo par: es su representante. Un punto libre no tiene pares y va primero.

**Regla `tmin` (trayectorias).** Ordená los lugares por la clave `(−t, s)` de su representante.
Sin fusiones es el orden del Teorema T de `H4R`: los bloques `B_k, B_{k−1}, …, B_2`, cada uno en orden de etapas.

**Regla `diag_tmin` (diagonales).** Ordená los lugares por la clave `(−g, −t)` de su representante: distancia decreciente y, a igual distancia, `t` decreciente.
Sin fusiones también cumple `(F)`: es otra extensión lineal del orden de pares de §5.1.

**Regla R2.** Para cada `r_1` posible, las construcciones `(σ, tmin(σ))` y `(σ, diag_tmin(σ))`. Son a lo sumo `2k` construcciones por cámara.

Otras reglas que probé están en `regla_reglas.py`: `tmax` (el representante es el par de la ficha que muere última), `tmax_smax`, `smin`, `smax`, `ult` (cebolla por última etapa de uso), `topo` y `topo_tmax` (orden topológico de §5.1 con ruptura de ciclos), `diag_tmax`, `tmin_inv`.

---

## 2. Minería de los certificados

Programa: `regla_mineria.py`. Registro: `regla_mineria.log`. Paquete: `certs_liviano_gp.jsonl.gz`, `12.483` cámaras (`8` con `k = 3`, `125` con `k = 4`, `12.350` con `k = 5`), `90.806` construcciones.

**Forma de `σ`.**
- `46.222` construcciones (51 %) tienen la forma "primero libre, resto en el orden de la cámara".
- Las otras `44.584` tienen inversiones respecto de ese orden: 1 inversión en `22.818`, 2 en `10.216`, hasta 6.
- Causa probable: el punto de z3 tiene empates, y el buscador desempata por nombre. No lo puedo confirmar: el paquete no guarda el punto. Es una conjetura.
- Primer punto, cuando la forma vale: el más pesado en `33.893`; el segundo en `8.359`; el tercero en `3.152`; el cuarto en `622`; el más liviano en `196`.
- Lo que sí está probado (§3): la forma estricta "primero libre, resto decreciente" alcanza en todas las cámaras.

**Estructura de `ω`.** Los `ω` del paquete salen de una búsqueda local al azar. No muestran estructura.
- Distancia a `tmin` (inversiones sobre el total de pares de lugares): la moda está en 0,4, como dos órdenes al azar.
- Solo `15` construcciones coinciden con `tmin` o su inverso.
- Solo `4.115` de `86.369` construcciones de `k = 5` son "cebolla" por última etapa de uso.
- El anfitrión de la ficha que muere queda en un extremo de las clases con ficha en `195.018` casos y en el medio en `64.659`.
- Lectura: los órdenes válidos son muchos. `RF` §6.14 da la fracción: `0,74` con `k = 5`. La búsqueda local devuelve uno cualquiera. La regla no sale de mirar el paquete. Salió de probar reglas (§3).

---

## 3. Prueba exacta con `k ≤ 5`

**Método.** `regla_exacta.py` reutiliza `configuraciones` y `camaras` de `barrer_liviano.py`, y `formula_pila` y `filas_om` de `../cubrimiento/cubrir_exacto.py`.
- Para cada cámara: pesos reales positivos, el orden de la cámara con `≥`, y `a(u) ≤` el punto más liviano de `R` para cada anfitrión.
- Para cada construcción de la regla se agrega la negación de su región exacta (Lema 4 entre etapas seguidas).
- `unsat` dice: todo vector de la cámara con la hipótesis está en la región de alguna construcción de la regla.
- La regla depende solo de la configuración y del orden de la cámara. No hay búsqueda.
- Agregar construcciones solo achica lo que queda sin cubrir. Por eso `regla_exacta_resto.py` repite solo las cámaras que una lista menor no cubrió.

**Resultados** (`k = 5` es `gp5`, `12.350` cámaras).

| Reglas | Primer punto `r_1` | Cámaras `unsat` | Sin cubrir | Registro |
|---|---|---|---|---|
| `tmin` | cualquiera | 11.699 | 651, en 87 configuraciones | `regla_exacta_tmin.log` |
| `diag_tmin` | cualquiera | 12.344 | 6, en 5 configuraciones con 3 o 4 fusiones | `regla_exacta_diag.log` |
| `tmin, tmax, tmax_smax` | cualquiera | 12.291 | 59 | `regla_exacta_T3.log` |
| `tmin, diag_tmin` (R2) | cualquiera | **12.350** | **0** | `regla_exacta_tmin.log` + `regla_exacta_L2_resto.log` |
| siete reglas (`tmin, tmax, tmax_smax, topo, topo_tmax, diag_tmin, diag_tmax`) | cualquiera | 12.350 | 0 | `regla_exacta_L7_resto.log` |
| R2 | el más pesado | 10.845 | 1.505 | `regla_exacta_L2p.log` |
| R2 | uno de los 2 más pesados | 11.712 | 638 | `regla_exacta_L2r2.log` |
| R2 | uno de los 3 más pesados | 12.314 | 36 | `regla_exacta_L2r3.log` |
| R2 | uno de los 4 más pesados | **12.350** | **0** | `regla_exacta_L2r4.log` |

Con `k = 3` y `k = 4`: R2 cubre las `8` y las `125` cámaras, también con `r_1` el más pesado (`regla_exacta_L2_k34.log`). Las siete reglas también (`regla_exacta_L7_k34.log`).
Ninguna cámara dio `unknown` ni se cortó por tope.

**Teorema R2 (asistido por computadora).** Sea `N = L ∪ R` con `R` en posición general, `1 ≤ |R| ≤ 5`, y cada anfitrión de peso a lo sumo el de cada punto de `R`. Entonces alguna construcción de la regla R2 con `r_1` entre los 4 puntos más pesados es una pila de recta fija anidada.

*Prueba.* Es la prueba de RL5 (`RL5` §3) con las construcciones de la regla en lugar de las halladas por búsqueda. Simetría: la regla se define con la configuración y el orden de la cámara; un automorfismo lleva la regla de una cámara a la regla de su imagen.
Los puntos libres van primero, como en el Lema de puntos libres de `CUB` §4. La regla los pone primero. ∎ (por cómputo)

Qué agrega frente a RL5. RL5 dice que hay pila. R2 dice cuál: una de a lo sumo 8 construcciones explícitas, la misma familia en todas las cámaras.

**Controles** (`regla_control.py`, registro `regla_control.log`).
- C1: en cada punto `sat` de las corridas, ninguna construcción de la regla pasa el Lema 4 con el chequeo propio de `regla_lib.py`. Puntos: `651` (`tmin`), `59` (tres reglas), `1.505` (R2 con el más pesado), `6` (`diag_tmin`). Errores de traducción: `0`.
- C2: `1.500` puntos enteros al azar de cámaras al azar de `gp5`, con la hipótesis y con empates frecuentes. R2 da pila en los `1.500`. Las `1.500` pilas pasan `check_1axis`, el verificador de otra IA. `1.221` ideales completos coinciden con `h`.
- `regla_sanidad.py`: el chequeo de `regla_lib.py` coincide con `recta_fija.fallas` del autor en `3.000` pares al azar (`711` con pila, `0` diferencias).
- Límite: las respuestas `unsat` dependen de z3 y de `formula_pila`, que ya pasó la verificación de otra IA en RL5. Nadie más revisó estos programas.

---

## 4. Muestreo con 6, 7 y 8 puntos

`regla_muestreo.py` arma las instancias como `sondeo_cotas.py`: patrones al azar, cuatro regímenes de pesos de `R`, anfitriones bajo la cota del punto más liviano. Cada pila de la regla pasa `check_1axis`. Si la regla falla, corre la búsqueda local del autor.
Registros: `regla_muestreo.log` y `regla_muestreo_factor.log`.

| Reglas | `k = 6` | `k = 7` | `k = 8` |
|---|---|---|---|
| R2 | 397 de 400 | 282 de 300 | 175 de 200 |
| siete reglas | 399 de 400 | 294 de 300 | 178 de 200 |

En todas las fallas la búsqueda local sí halló pila de recta fija.
Dónde falla: de los 34 ejemplos impresos, 32 tienen pesos de `R` entre 20 y 23 y entre 6 y 14 fusiones. Es el régimen de pesos casi iguales.
Ahí el orden `σ` por peso es casi arbitrario frente al patrón. `HOM` §6.2 muestra que, con pesos iguales y patrones densos, un `σ` al azar casi nunca sirve para `(F)`.

**Con anfitriones más livianos** (variable `FACTOR`: cota `FACTOR` por el punto más liviano de `R`).

| `FACTOR` | `k = 7` | `k = 8` | `k = 10` |
|---|---|---|---|
| 0,5 | 300 de 300 | 193 de 200 | 124 de 150 |
| 0,25 | 300 de 300 | 199 de 200 | 142 de 150 |
| 0,1 | | | 150 de 150 |

Lectura: la regla mejora al achicar los anfitriones, pero ninguna cota fija la hace universal en esta muestra. Una cota que baja con `k` sí parece alcanzar. Es coherente con el Teorema γ de `RF`, que pide `a(L) ≤ γ(R)`.

---

## 5. Lo que vale para todo `k`

### 5.1 Teorema TP: trayectorias compatibles

**Orden de pares.** Para dos pares `p = (s, t)` y `q = (s', t')` distintos, escribo `p ⊏ q` si `t' ≤ t` y `t' − s' ≤ t − s`.
Es el orden producto, invertido, sobre `(t, g)`: un par va antes si su ficha muere después y su distancia es mayor o igual. Es un orden parcial.
Para dos lugares distintos `u` y `v`, escribo `u ≺ v` si algún par de `u` va antes que algún par de `v`.

**Teorema TP.** Sea `N = L ∪ R` con `R` en posición general y `σ = (r_1, …, r_k)` con `a(r_2) ≥ … ≥ a(r_k)`. Suponé:
- (TP1) los pares de un mismo lugar son incomparables en `⊏`;
- (TP2) la relación `≺` no tiene ciclos.

Sea `ω` cualquier orden de los lugares que extienda a `≺`. Los puntos libres van en cualquier lugar. Entonces `(σ, ω)` cumple `(F)`.
En consecuencia la pila de recta fija de `(σ, ω)` es anidada para **todo** peso de `L`, y vale la Conjetura A literal para `(N, a)`.

*Prueba.* Sea `P` un segmento inicial de `ω` y `Π` el conjunto de pares cuyos lugares están en `P`.
`Π` es cerrado hacia abajo en `⊏`. Si `q ∈ Π` y `p ⊏ q`: por (TP1) los dos pares están en lugares distintos, y el lugar de `p` es `≺` el de `q`. Como `ω` extiende a `≺`, el lugar de `p` está en `P`.
Fijá `s < k`. Con la notación de `INS` §1,
$$D_s(P) = \sum_{t ≥ s+1} a(r_t)\big([(s,t) ∈ Π] − [(s+1,t) ∈ Π]\big),$$
donde el término de `t = s + 1` es solo `a(r_{s+1})[(s, s+1) ∈ Π]`.
- Para `t ≥ s + 2` vale `(s, t) ⊏ (s+1, t)`: misma ficha, distancia menor. Entonces `(s+1, t) ∈ Π` implica `(s, t) ∈ Π`. Cada término es `≥ 0`, y `D_s(P) ≥ 0`.
- Suponé dos términos positivos, de `t > t' ≥ s + 1`. Entonces `(s, t') ∈ Π` y `(s+1, t) ∉ Π`. Pero `(s+1, t) ⊏ (s, t')`: vale `t' ≤ t` y `t' − s ≤ t − s − 1`. Como `Π` es cerrado hacia abajo, `(s+1, t) ∈ Π`. Absurdo.
- Entonces a lo sumo un término es positivo. Vale `a(r_t)` con `t ≥ s + 1`, y `a(r_t) ≤ a(r_{s+1})`.

Queda `0 ≤ D_s(P) ≤ a(r_{s+1})`: es `(F)`. Por `RF` §6.12, `(F)` hace anidada la pila de recta fija, con cualquier peso de `L`. El Lema de fichas de `H4R` da la Conjetura A literal. ∎

Lecturas.
- Sin fusiones, (TP1) y (TP2) valen siempre. El orden de trayectorias `(−t, s)` extiende a `⊏`: es el Teorema T de `H4R`. El orden diagonal `(−g, −t)` también. Es una segunda prueba del Teorema T, con otro `ω`.
- Las reglas `tmin` y `diag_tmin` son esas dos extensiones lineales, con cada lugar fusionado puesto en su representante. Cuando una fusión rompe (TP1) o (TP2), la regla viola `(F)`. Lo que la salva es la holgura del criterio exacto con anfitriones livianos (§5.2).
- Una fusión de dos pares `(s_1, t_1)` y `(s_2, t_2)` con `t_1 < t_2` cumple (TP1) si y solo si `s_2 − s_1 > t_2 − t_1`. Una fusión anidada, con un par dentro del otro (`s < s' < t' < t`), nunca la cumple.
- No usa la hipótesis liviana. En `gp5`, la condición vale para algún `r_1` en `2.560` de las `12.350` cámaras: las `1.024` sin fusiones, `1.280` con una fusión y `256` con dos (`regla_tp.log`).

**Control.** `regla_tp.py`: `3.000` instancias con `k` de 4 a 9. En las `711` donde valen (TP1) y (TP2), el orden topológico cumple `(F)` por su definición, y la pila de recta fija pasa `check_1axis` con pesos de `L` entre 1 y 60.

Qué es nuevo. El Teorema T y el Lema de fichas son de `H4R`. Los Teoremas G1, G2 y D de `INS` dan `(F)` con fusiones de dos rectas por recetas propias. TP da un criterio único, para fusiones de cualquier tamaño, con el `σ` decreciente fijo. No lo hallé escrito en el repositorio. No cubre todo lo que cubren G1, G2 y D, porque ellos eligen `σ`.

### 5.2 Lema de bordes

Fijá la transición `s → s + 1`, con `δ = a(r_{s+1})`. Sea `X` una clase de la etapa `s` en el lugar `u`, con exceso `e = a(X) − δ > 0`. Sean `q_u` y `q_u^+` los bordes de `u`. Sea `D_s(q) = B_s(q) − B_{s+1}(q)`.

**Lema de bordes.** Un corte `f_{s+1}(q')` cae en el núcleo de `X` si y solo si pasa una de estas dos cosas:
- `q'` está a la izquierda de `u` y `−D_s(q') ∈ (m, m + e)`, con `m` la masa de la etapa `s` estrictamente entre `q'` y `q_u`;
- `q'` está a la derecha de `u` y `D_s(q') − δ ∈ (m', m' + e)`, con `m'` la masa de la etapa `s` entre `q_u^+` y `q'`.

La pila es anidada si y solo si eso no pasa para ninguna clase con exceso y ningún borde.

*Prueba.* Los puntos de `L` pesan lo mismo en las dos etapas. Entonces `f_{s+1}(q) = f_s(q) − D_s(q)` en todo borde.
El núcleo de `X` es el intervalo abierto `(f_s(q_u), f_s(q_u^+) − δ)`, y `f_s(q_u^+) = f_s(q_u) + a(X)` (`RF` §6.11).
- Izquierda: `f_s(q_u) = f_s(q') + m`. La condición `f_s(q_u) < f_s(q') − D_s(q') < f_s(q_u) + e` es `m < −D_s(q') < m + e`.
- Derecha: `f_s(q') = f_s(q_u^+) + m'`. La condición `f_s(q_u^+) − a(X) < f_s(q_u^+) + m' − D_s(q') < f_s(q_u^+) − δ` es `δ < D_s(q') − m' < a(X)`, o sea `D_s(q') − δ ∈ (m', m' + e)`.
Los cortes `0` y `M_{s+1}` no caen en ningún núcleo. Por el Lema de núcleos (`RF` §6.11), la pila es anidada si y solo si no hay ningún caso. ∎

Lecturas.
- `(F)` dice `D_s ∈ [0, δ]`: los dos casos son imposibles porque `m, m' ≥ 0`. Es la frase "(F) es suficiente" de `RF` §6.12.
- Una violación de `(F)` en `q'` daña solo a las clases con exceso que están a una distancia de masa dentro de una ventana de ancho `e`.
- **Clase pegada.** Si la violación es el peso de una sola ficha `x` (`−D_s(q') = x` o `D_s(q') − δ = x`) y la clase está pegada al borde (`m = 0`), no hay daño: `e ≤ a(u) ≤ x` con la hipótesis liviana.
- Es la forma exacta de la idea "evento malo con flujos" de `RF` §7. Allí estaba sin prueba.

### 5.3 Lema AE: absorción exacta del punto más liviano

**Lema AE.** Sea `N = L ∪ R` con `R` en posición general y `e ∈ R` privado: ninguna recta por `e` está en una fusión.
Sea `H_e` el conjunto de anfitriones de las rectas por `e`. Sea `N'' = N ∖ (\{e\} ∪ H_e)`, con `L'' = L ∖ H_e` de al menos 2 puntos.
Sea `(σ', ω'')` una pila de recta fija anidada de `N''`, con `σ' = (r_1, …, r_{k−1})`. Suponé `a(e) ≤ a(r_i)` para `2 ≤ i ≤ k − 1`.
Sea `b_s` el lugar del par `(r_s, e)`. Entonces `σ = (r_1, …, r_{k−1}, e)` y `ω = (b_1, b_2, …, b_{k−1}, ω'')` dan una pila de recta fija anidada de `N`. Los pesos de `L` son cualesquiera.

*Prueba.* `e` es privado: los `b_s` alojan solo el par `(r_s, e)`. Las clases de `N` en la parte `ω''` son las de `N''`. La ficha `e` está en `b_s` durante la etapa `s ≤ k − 1`.
Sea `c = λ(B) + a(e)`, con `λ(B)` el peso de los `b_s` que son puntos de `L`. En la etapa `s ≤ k − 1`, un borde `q` de la parte `ω''` tiene `f_s(q) = c + f''_s(q)`.
*Transición `s → s + 1` con `s ≤ k − 2`.* Sea `l'` un corte propio de la etapa `s + 1`.
- Si su borde está dentro del bloque `B`: `D_s(q) = a(e)([b_s ∈ P] − [b_{s+1} ∈ P]) ∈ \{0, a(e)\}`, y `a(e) ≤ a(r_{s+1})`. El corte `f_s(q)` sirve. Es propio: es positivo, y es a lo sumo `c`, menor que la masa total porque `L''` pesa algo.
- Si su borde es el que separa `B` de `ω''`: `f_s = f_{s+1} = c`.
- Si su borde está dentro de `ω''`: `l' = c + l''` con `l''` corte propio de `N''`. La pila de `N''` da `l` con `l'' ≤ l ≤ l'' + a(r_{s+1})`. El corte `c + l` sirve.
*Transición `k − 1 → k`.* Muere `e`. En el bloque `B`: `D ∈ \{0, a(e)\}`. En la parte `ω''`: `f_{k−1}(q) = f_k(q) + a(e)`, con `δ = a(e)`. Los dos cortes son propios a la vez.
El Lema 4 vale en todas las transiciones. ∎

**Corolario AE1.** Sea `e` el punto más liviano de `R`, privado, y suponé que `L` tiene al menos 2 puntos fuera de las rectas por `e`. Si RLω vale para `N''`, vale para `N`.
*Prueba.* `N''` cumple la hipótesis de RLω: sus anfitriones son anfitriones de `N`, y sus puntos de `R` pesan al menos `a(e)`. Su patrón es el de `R ∖ e`, porque los `b_s` solo alojaban pares con `e`. Como `e` es el más liviano, vale `a(e) ≤ a(r_i)` para todo `σ'`. El Lema AE da la pila de `N`. ∎

Lectura: RLω se reduce a las instancias donde el punto más liviano está en un par fusionado, mientras queden 2 puntos de `L` fuera de sus rectas. Sin esa condición la inducción sale del marco (`L''` deja de ser una recta), y no lo resolví.

**Control.** `regla_absorcion.py`: `600` instancias con `k` de 4 a 7, pesos de `L` de 1 a 60. La pila de `N''` sale de la búsqueda local. Las `600` pilas armadas pasan `check_1axis`. Control negativo, con el bloque `B` al revés: fallan `509` de `600`.

Relación. Es el Lema de absorción de `H4R` §3 con el criterio exacto en lugar de `(F)`. El Lema INS de `INS` agrega privados en cualquier rango, pero solo con `(F)`. No logré una versión exacta de INS: el bloque nuevo mete puntos de `L` en el medio de `ω'`, y eso puede mover núcleos.

### 5.4 Casos de RLω que ya estaban probados

Toda construcción que cumple `(F)` con un `σ` y un `ω` fijos es una pila de recta fija anidada (`RF` §6.12), para todo peso de `L`.
Las pruebas de estos resultados dan exactamente eso:
- Teoremas G1 y G2 de `INS`: a lo sumo dos fusiones, de dos rectas cada una.
- Teorema D de `INS`: fusiones de dos rectas sobre cuádruplas disjuntas, en cualquier cantidad.
- Teorema RH7 de `HOM`: pesos de `R` iguales y `|R| ≤ 7`. Y las tres familias de `HOM` §6.1, con pesos iguales.

En esos casos RLω vale sin la hipótesis liviana. La lista de casos probados del encargo no los nombraba.

---

## 6. Intentos que no alcanzaron

- **Una sola regla.** `tmin` sola deja `651` cámaras de `gp5` sin cubrir. `diag_tmin` sola deja `6`, con 3 o 4 fusiones. Ninguna de las reglas de §1 sirve sola.
- **Cebolla por última etapa de uso** (`ult`, `RF` §7). Peor que `tmin` en todas las muestras (`k = 7`: 320 de 400 contra 342). La idea de armar `ω` de adentro hacia afuera es correcta para las transiciones ya armadas: la arena en los extremos no rompe nada. Pero el paso que agrega la capa `s` no siempre tiene solución con la capa interior ya fija. No hallé cómo elegir el lado.
- **Órdenes de disparo de `HOM`** (soluciones de (E1) con pesos iguales): con `σ` por peso, alcanzan menos que `tmin` (`k = 8`: 163 de 300 contra 245 de las tres reglas).
- **Orden topológico de `≺` con ruptura de ciclos** (`topo`): igual que `tmin` en las muestras. Las fallas no vienen de romper mal los ciclos.
- **Funcionales lineales** `t + c·g` con `c` entre 0 y 100, y el lugar en el mínimo, el máximo o el promedio de sus pares: la mejor es `c` grande con el mínimo, que es `diag_tmin`. La unión de las 21 variantes deja 17 de 300 sin pila con `k = 8`.
- **Prueba para todo `k`.** El Lema de bordes dice dónde duele una violación de `(F)`: en una ventana de masa de ancho `e` junto a una clase con exceso. Con fusiones que rompen (TP1), las reglas producen violaciones del tamaño de una ficha en bordes lejanos. La arena entre el borde y la clase puede caer en la ventana. No hallé un orden que lo evite siempre.
- **Una fusión sola.** Con `k = 5`, una fusión anidada (`(0, 3)` con `(1, 2)`, por ejemplo) no tiene ninguna posición buena dentro del orden de trayectorias de los demás lugares: hay que mover lugares privados. Igual hay muchos órdenes que sirven para todos los pesos muestreados (30 distintos en 30 búsquedas). El caso de una fusión ya está probado por el Teorema G1 de `INS`, con otro `σ`.

---

## 7. Ideas sin verificar

- **`σ` según el patrón cuando los pesos son casi iguales.** Las fallas de §4 están en ese régimen. Con empates exactos el orden de los empatados es libre. Una regla podría elegirlo como en `HOM`, con el patrón. Falta ver qué pasa con casi empates: ahí el orden lo fijan los pesos.
- **Cota que baja con `k`.** Con anfitriones de a lo sumo `0,1` por el punto más liviano, R2 alcanzó en las 150 muestras con `k = 10`. Puede haber un teorema con una cota del tipo `a(u) ≤ a_mín / k`. No lo intenté probar.
- **TP con holgura.** Reemplazar (TP1) y (TP2) por una condición que solo mire los pares de los lugares con exceso, usando el Lema de bordes. Sería un puente entre TP y RLω.
- **INS exacto.** Una versión del Lema INS para el criterio exacto daría la reducción a núcleos, como el Teorema NUC de `INS`. El obstáculo está en §5.3.

---

## 8. Archivos

Programas, todos nuevos:
- `regla_lib.py`: instancias, chequeo propio del Lema 4, generadores al azar.
- `regla_reglas.py`: las reglas de §1, el orden de pares y el orden topológico.
- `regla_exacta.py` y `regla_exacta_resto.py`: prueba exacta con z3.
- `regla_control.py`: controles C1 y C2. `regla_sanidad.py`: chequeo propio contra el del autor.
- `regla_muestreo.py`: muestreo con `k ≥ 6`.
- `regla_mineria.py`: minería de los certificados.
- `regla_tp.py`: control del Teorema TP y conteo de cámaras. `regla_absorcion.py`: control del Lema AE.

Registros: `regla_mineria.log`, `regla_exacta_*.log`, `regla_control.log`, `regla_sanidad.log`, `regla_muestreo.log`, `regla_muestreo_factor.log`, `regla_tp.log`, `regla_absorcion.log`.
Datos de las corridas exactas: `regla_exacta_*.jsonl`, una línea por cámara, con el punto `sat` cuando lo hay.

Cómo correr.
```
python3 regla_exacta.py tmin,diag_tmin 5 0 1 SALIDA.jsonl todos      # R2 en gp5; unos 4 minutos; usar la cola
python3 regla_exacta.py tmin 5 0 1 regla_exacta_tmin.jsonl todos      # tmin sola
python3 regla_exacta_resto.py regla_exacta_tmin.jsonl tmin,diag_tmin 5 SALIDA.jsonl todos
python3 regla_control.py C1 regla_exacta_tmin.jsonl tmin todos
python3 regla_control.py C2 tmin,diag_tmin todos 1500 1
python3 regla_muestreo.py tmin,diag_tmin 8 200 5 todos 110
FACTOR=0.5 python3 regla_muestreo.py tmin,diag_tmin 8 200 5 todos 110
python3 regla_tp.py 3000 1; python3 regla_absorcion.py 600 1; python3 regla_mineria.py
```
