# Qué puntos de `L` importan: necesidad de `(F)`, recta pesada, recta liviana y pelado W2

Fecha: 4 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-04/w2-fichas/`.
Referencias: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (modelo de fichas). `H2R` = `avances-2026-11-30/herramientas/RESULTADO_2.md` (Teoremas E1, E2 y L4). `R8` = `avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md` (Teoremas W1 y W2).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| N | **Lema N**: si toda recta de `R` tiene su punto en `L` y los pesos de `L` están separados, hay pila `(P1)` en 1 eje con orden `σ` si y solo si `(F)` tiene solución con ese `σ` | **Probado** (§2). Prueba corta. Revisión por otra IA: ver §9 |
| NX | La clase `gp5` 4 tiene pesos **sin** pila `(P1)` en 1 eje | **Probado por cómputo** más el Lema N: 16 instancias (§2.3). Tres de ellas confirmadas por un tercer buscador, independiente (§9). Corrige una evidencia de `insercion/gp5_4_INFORME.md` |
| RP | **Teorema RP (recta pesada)**: `R` en posición general; los puntos no libres de `L` pesan `≥ a(R) − máx a(r)`, salvo uno. Entonces hay pila anidada en 1 eje | **Probado** (§3). Revisado por otra IA: correcto. Controles: `1.198` pilas propias, `7.000` del revisor y `1.800` de un control independiente; `0` fallas |
| W2F | Fichas con pelado W2 de puntos de fusión, sin usar pesos de `L`, válidas en toda una cámara | **Resultado negativo por cómputo** (§4): no agregan ninguna cámara en `gp5` 4 a 10. Un solo programa |
| F′ | Con posiciones ausentes, `(F)` no es necesaria para `(P1)` | **Observación** con 9 ejemplos (§2.4) |
| LD | **Lema de densidad**: si toda clase de una etapa pesa a lo sumo `a(r_{s+1}) + 1`, la transición vale con cualquier orden | **Probado** (§6.1). Revisado por otra IA: correcto |
| H2 | **Teorema H2**: `R` en posición general y a lo sumo dos puntos de `L` con peso distinto de 1. Hay pila `(P1)` en 1 eje, con cualquier patrón de fusiones | **Probado** (§6.2). Revisado por otra IA: correcto. Controles: `1.500` pilas propias y `3.000` del revisor, `0` fallas |
| LU | **Teorema LU**: todas las posiciones presentes y todos los puntos de `L` del mismo peso. Hay pila `(P1)` para todo orden `σ` | **Probado** (§6.3). Revisado por otra IA: correcto. Controles: `800` pilas propias y `2.000` del revisor, `0` fallas |
| RS | **Teorema RS**: puntos de `L` livianos y pesos de `R` separados. Hay pila `(P1)` | **Probado** (§6.4). Revisado por otra IA: correcto. Control del revisor: `2.000` pilas en el borde de la hipótesis, `0` fallas |
| LA | **Lema de lados**: criterio suficiente que solo mira los puntos pesados de `L` | **Probado** (§6.5). Revisado por otra IA: correcto. Contiene a LD y a H2 |
| HX | **Teorema HX**: todo punto de `L` pesa 1 o al menos `a(R)`, salvo a lo sumo dos de peso cualquiera. Vale la conjetura de Stanley, por 3 ejes | **Probado** (§6.7), con el Teorema W1 de `R8` y el Teorema H2. Revisado por otra IA: correcto. Control propio: `1.200` ideales completos, `0` fallas |
| CW | **Teorema CW**: una cadena de pelados W1 por el eje `z`, otra por el eje `x`, y una pila H2 en el medio dan un certificado si valen condiciones de sumas prefijas | **Probado** (§6.8), con W1 y H2. Revisado por otra IA: correcto. Controles: más de `2.900` ideales completos propios y `1.000` del revisor, `0` fallas |
| HX′ | **Teorema HX′**: todo punto de `L` pesa 1 o al menos `ρ − 1`, salvo a lo sumo dos. `ρ` es el mayor peso de un rayo. Vale Stanley. Caso particular: `R` con todos los pesos 1 y `L` con pesos cualesquiera | **Probado** (§6.8), como corolario de CW. Revisado por otra IA: **la primera versión definía mal `ρ`**; corregido. Control del revisor con `ρ` corregido: `800` certificados en el borde y `800` con `R` unitario, `0` fallas |
| GP | **Conjetura GP**: Stanley vale para todo `N = L ∪ R` con `R` en posición general, con todo peso | **Evidencia** (§6.9): `2.300` instancias de `gp5` 4 y `3.100` de configuraciones generales con `k = 4` a `7`. Todas tienen certificado CW o pila `(P1)`, salvo 7 sin decidir por tope de tiempo. El 5 de diciembre se sumaron la búsqueda de otra IA (`4.500`) y el censo de familias (`3.400`), sin ninguna instancia sin decidir (§6.14) |
| RL | **Conjetura RL**: si todo punto de `L` pesa menos que todo punto de `R`, hay pila `(P1)` | **Evidencia**: `2.000` instancias de `gp5` 4 con búsqueda exhaustiva, `0` sin pila (§6.6) |
| NU | **Lema de núcleos**: el Lema 4 vale si y solo si ningún corte de la etapa siguiente cae en el núcleo de una clase | **Probado** (§6.11). Revisado por otra IA: correcto. Control del revisor: exhaustivo hasta masa 11, `2.794.155` pares de composiciones |
| RF | **Pilas de recta fija**: los puntos de `L` guardan un orden fijo `ω` en todas las etapas. Criterio exacto de validez | Definición y criterio (§6.12). Revisado por otra IA: correcto; dos imprecisiones de notación, corregidas. Programa `recta_fija.py` |
| NI | **Lema NI**: en una pila de recta fija, `(F)` solo hace falta en los dos bordes de cada clase con exceso `≥ 2` | **Probado** (§6.12 bis). Revisado por otra IA: correcto. Controles: `15.000` pares propios y `20.000` del revisor, `0` fallas |
| γ | **Teorema γ**: si toda diferencia positiva entre sumas de pesos de `R` es `≥ a(L)`, toda pila de recta fija con `σ` decreciente es anidada, para todo `ω`. Incluye `R` con todos los pesos iguales | **Probado** (§6.13). Revisado por otra IA: correcto, y la hipótesis es justa. Controles: `3.800` pilas propias y `324.953` del revisor, `0` fallas |
| SEP | **Teorema SEP**: vale para **todo** matroide simple de rango 3. Si cada recta por `p_s` que no pasa por `p_{s+1}` pesa a lo sumo `a(p_{s+1}) + 1` entre los puntos posteriores, hay pila anidada en 1 eje | **Probado** (§6.15). Revisado por otra IA: correcto. Controles: `3.000` instancias propias y `4.997` del revisor en `PG(2,2)`, `PG(2,3)` y `PG(2,5)`, `0` fallas. Es una variante del Teorema 3 y del Corolario B2 de sesiones anteriores, no un régimen nuevo |
| RLω | **Conjetura RLω**: si todo punto de `L` pesa a lo sumo lo que cada punto de `R`, hay pila de recta fija | **Evidencia** (§6.14): `2.000` instancias con `k = 5` a `8`; las 21 pendientes de CWR; las 11 cortadas por tope en la búsqueda de otra IA |
| CEN | Censo de tres familias de certificados, sin buscador exhaustivo | **Cómputo** (§6.14): `3.400` instancias; `3.394` con recta fija y las otras `6` con CW |
| MZ | Lema de mezcla de dos filas con `(NA)` y `(ND)` | **Idea sin verificar** (§7). No la cites como resultado |

Lectura corta.
- El modelo de fichas no era solo suficiente. Con `L` pesado y genérico es **necesario** para las pilas `(P1)`.
- Entonces hay pesos de `gp5` 4 sin pila `(P1)`. La evidencia "3.449 de 3.449" del informe de esa clase venía de una muestra sin esos pesos.
- En ese mismo régimen (todo `L` muy pesado) hay otra pila en 1 eje: borrar primero `L`. Es el Teorema RP. Vale con cualquier patrón de fusiones.
- Probé una familia nueva de certificados en 3 ejes que no usa los pesos de `L`. No aporta nada en cámaras enteras.
- Conclusión para el Teorema L5: en las clases abiertas el certificado tiene que depender de los pesos de `L`. §5 dice qué regímenes quedan.
- Hallazgo de la tarde (§6): los puntos de `L` de peso 1 no molestan nunca. Con a lo sumo dos puntos de `L` de otro peso hay pila `(P1)`, para cualquier patrón de fusiones (Teorema H2).
- Entonces la dificultad de `N = L ∪ R` con `R` en posición general está en tener tres o más puntos pesados en `L`.
- Con el pelado W1 se llega más lejos (Teorema HX, §6.7): alcanza con que a lo sumo dos puntos de `L` tengan peso estrictamente entre `1` y `a(R)`. Es Stanley en 3 ejes.
- La familia CW (§6.8) generaliza eso. En los sondeos cubre casi todo: también las instancias sin pila `(P1)` de §2.3 y el cuadrángulo tipo Fano duro.
- Lo que CW no cubre son puntos de `L` livianos pero no unitarios, con pesos de `R` grandes. Ahí apareció siempre una pila `(P1)`. Ver la Conjetura GP en §6.9.
- Hallazgo del 5 de diciembre (§6.11 a §6.16): las pilas `(P1)` que hacían falta son **pilas de recta fija**. Los puntos de `L` no cambian de orden; solo saltan las fichas. Se hallan en milésimas de segundo.
- Con eso, ninguna instancia de los sondeos necesita ya el buscador exhaustivo. Quedan tres familias baratas: recta fija, CW y CWR.
- Dos teoremas nuevos de régimen: el Teorema γ (`R` empatado o sin diferencias chicas) y el Teorema SEP (pesos separados, para todo matroide de rango 3).

---

## 1. Marco

Usá las definiciones de `H4R` §2. `N = L ∪ R`, `σ = (r_1, …, r_k)` es un orden de `R`.
Una pila `(P1)` borra solo puntos de `R`, en el orden `σ`. En la etapa `s` ordena las clases de `N_s / r_s` con un orden `π_s`.
`(F)` es la condición del Lema de fichas: `0 ≤ D_s(P) ≤ a(r_{s+1})` para todo segmento inicial `P` de un orden común `ω`.
`a(R)` es el peso total de `R`. Un punto de `L` es **libre** si no está en ninguna recta de `R`.

---

## 2. Lema N: cuándo `(F)` es necesaria

### 2.1 Enunciado

**Hipótesis (N1).** Toda recta de `R` tiene su punto en `L`. No hay fantasmas.
**Hipótesis (N2).** Los pesos de `L` están separados: si `S ≠ S'` son subconjuntos de `L`, entonces `|a(S) − a(S')| > a(R)`.
Ejemplo de (N2): `L = {u_1, …, u_n}` con `a(u_1) > a(R)` y `a(u_{i+1}) > a(u_1) + … + a(u_i) + a(R)`.

**Lema N.** Con (N1) y (N2), para todo orden `σ` de `R` son equivalentes:
1. existen órdenes `π_1, …, π_k` tales que `(σ; π_1, …, π_k)` es una pila anidada en 1 eje con `(P1)`. Una pila `(P1)` borra todo `R`: su resto final es colineal y contiene a `L`, así que es `L`;
2. existe un orden `ω` de `L` tal que `(σ, ω)` cumple `(F)`.

### 2.2 Prueba

`2 ⇒ 1` es el Lema de fichas de `H4R`. No usa (N1) ni (N2).

`1 ⇒ 2`. Fijá una pila como en 1.
*Paso 1.* Cada clase de `N_s / r_s` contiene exactamente un punto de `L`.
Sea `ℓ` la recta de `N` que da la clase. La clase es `ℓ ∩ N_s` sin `r_s`.
Si `ℓ` tiene dos puntos de `R` en `N`, es una recta de `R` y tiene su punto en `L` por (N1).
Si no, `ℓ` tiene un solo punto de `R`. Toda recta tiene al menos dos puntos. El otro está en `L`.
Ninguna recta por `r_s` tiene dos puntos de `L`, porque sería `L`.
La pila no borra puntos de `L`. Luego la clase contiene a `ℓ ∩ L`, que es un solo punto.
Cada punto `u ∈ L` está en la clase de la recta `r_s u`. Entonces `π_s` induce un orden total `ω_s` de `L`.

*Paso 2.* El corte de `π_s` que termina en la clase número `i` vale `a(S) + t`.
`S` es el conjunto de los primeros `i` puntos de `ω_s`. `t` es el peso de las fichas de esas clases, con `0 ≤ t ≤ a(R)`.

*Paso 3.* Sea `1 ≤ i ≤ |L| − 1`. Sea `l' = a(S') + t'` el corte número `i` de `π_{s+1}`.
Por el Lema 4 hay un corte `l = a(S) + t` de `π_s` con `0 ≤ l − l' ≤ a(r_{s+1})`.
Entonces `a(S) − a(S') = (l − l') + t' − t`.
Las fichas de la etapa `s + 1` pesan en total `a(R)` menos `a(r_1) + … + a(r_{s+1})`. Luego `t' + a(r_{s+1}) ≤ a(R)`.
Queda `−a(R) ≤ −t ≤ a(S) − a(S') ≤ a(r_{s+1}) + t' ≤ a(R)`.
Por (N2), `S = S'`.

*Paso 4.* Los primeros `i` puntos de `ω_{s+1}` son los primeros `i` puntos de `ω_s`, para todo `i`. Luego `ω_{s+1} = ω_s`.
Hay un solo orden `ω` de `L`. Las posiciones de `H4R` son los puntos de `L`.
El testigo del segmento inicial `P` en la etapa `s + 1` es el mismo segmento `P` en la etapa `s`.
Su diferencia es `l − l' = D_s(P)`. Luego `0 ≤ D_s(P) ≤ a(r_{s+1})` para `1 ≤ |P| ≤ |L| − 1`.
Para `P = ∅` vale `D_s = 0`. Para `P = L` vale `D_s = a(r_{s+1})`. Entonces `(σ, ω)` cumple `(F)`. ∎

Esto prueba la observación de `H4R` §2 bajo (N1). Sin (N1) esa observación es falsa: ver §2.4.

### 2.3 Consecuencia: `gp5` 4 no siempre tiene pila `(P1)`

`H4R` §7 ya decía que `(F)` no tiene solución para algunos pesos de `R` con 3 fusiones o más.
Con el Lema N, esos pesos de `R` más pesos separados en `L` dan una matroide sin pila `(P1)` en 1 eje.

Programa: `prueba_necesidad.py`. Registro: `prueba_necesidad.log`.
- Toma pesos de `R` al azar entre 1 y 9 en la clase `gp5` 4 (cuadrángulo tipo Fano más un punto).
- Decide `(F)` con una búsqueda exhaustiva propia sobre los 120 órdenes `σ` y todos los `ω`.
- Pone pesos separados en `L`. Modo "todos": están `A`, `B`, `C` y los cuatro `h_i`. Modo "solo_ABC": faltan los `h_i`.
- Busca pila `(P1)` con el buscador exhaustivo de otra IA (`insercion/gp5_4_ag_buscar.py`).

| Caso | Instancias |
|---|---|
| `(F)` sin solución y **sin** pila `(P1)` | 16 |
| `(F)` sin solución y con pila `(P1)` | 9, todas en modo "solo_ABC" |
| `(F)` con solución y con pila `(P1)` | 25 |
| `(F)` con solución y sin pila `(P1)` | 0 |

Tres instancias sin pila `(P1)`, con las siete posiciones presentes. Orden de los pesos: `r_1, r_2, r_3, r_4, e; A, B, C; h_1, h_2, h_3, h_4`.
- `3, 2, 7, 7, 9; 640074, 161670, 79065; 9126, 38908, 318160, 19285`.
- `5, 7, 9, 3, 1; 9315, 19362, 317792; 38895, 162031, 641147, 78572`.
- `8, 4, 7, 6, 9; 78589, 639987, 318022; 19406, 39233, 161879, 9273`.

**Corrección a `insercion/gp5_4_INFORME.md`.** Su fila EV dice que `gp5` 4 tuvo pila `(P1)` en 1 eje en 3.449 de 3.449 instancias.
El dato es cierto para esa muestra. No vale como regla: su modo "L pesado" usaba pesos de `L` hasta `3` veces el máximo de `R`. No eran separados.
Las tres instancias de arriba tienen pila anidada en 1 eje que no es `(P1)`: la del Teorema RP.

Respaldo: el Lema N tiene prueba. Las cuentas usan dos buscadores exhaustivos de autores distintos, uno para `(F)` y otro para las pilas.
En las instancias con las siete posiciones presentes los dos coincidieron siempre, como pide el Lema N.

### 2.4 Observación F′: las posiciones ausentes dan más libertad

En modo "solo_ABC" faltan los cuatro `h_i`. Falla (N1). Ahí 9 instancias tienen pila `(P1)` sin solución de `(F)`.
Ejemplo: `r = (7, 1, 8, 6)`, `e = 9`, `A = 78827`, `B = 640538`, `C = 19252`. Sirve `σ = (r_1, r_3, e, r_2, r_4)`.
Razón: `(F)` pide la cota para todo segmento inicial `P`. El Lema 4 solo pide un testigo para cada corte de la etapa `s + 1`.
Un fantasma vive en una sola etapa. Un segmento que termina en un fantasma de la etapa `s` no es un corte de la etapa `s + 1`.
Condición más débil, sin prueba escrita: para cada segmento `P` que termina en una posición viva en la etapa `s + 1`, alcanza con que **algún** segmento `Q` con las mismas posiciones vivas en `s + 1` cumpla `0 ≤ D_s(Q) ≤ a(r_{s+1})`.
No cambia los teoremas "para toda `L`": el peor caso es el de todas las posiciones presentes.

---

## 3. Teorema RP: recta pesada

### 3.1 Enunciado

**Teorema RP.** Sea `N = L ∪ R` con `R` en posición general, `|R| = k ≥ 3` y `|L| ≥ 2`. Sea `j_1` un punto de `R` de peso máximo.
Atención a la notación: acá `j_1, …, j_k` es el orden en que se borra `R`. No es el orden de toda la pila, como en `H2R`.
Suponé que los puntos no libres de `L` admiten un orden `u_1, …, u_m` con
$$a(u_i) \ge a(R) - a(j_1) \qquad \text{para todo } i \ge 2.$$
Entonces `(N, a)` admite una pila anidada en 1 eje. Vale la Conjetura A literal y la conjetura de Stanley para `(N, a)`.
No hay condición sobre `a(u_1)`, ni sobre los puntos libres, ni sobre cuántas fusiones hay, ni sobre `|L|`.

La pila no es `(P1)`. Borra primero todo `L` y después `R`.

### 3.2 Construcción

Los **rayos** de `u ∈ L` son las rectas por `u` cortadas con `R`. Como `R` está en posición general, cada rayo tiene 1 o 2 puntos.
Ordená los rayos de cada `u_i` con el rayo de `j_1` primero. Llamá `B_1(u), B_2(u), …` a ese orden.

Orden de borrado: los puntos libres `v_1, …, v_t` en cualquier orden; después `u_1, …, u_m`; después `R` en el orden `j_1, j_2, …, j_k` definido así.
- Si `m ≥ 1`: después de `j_1` va su compañero en `B_1(u_m)`, si lo tiene. Después los puntos de `B_2(u_m)`, en cualquier orden. Después los de `B_3(u_m)`, y así.
- Si `m = 0`: cualquier orden que empiece en `j_1`.

Órdenes de clases.
- Etapa `u_i`: `π = (B_1(u_i), B_2(u_i), …, L_i)`, con `L_i` la clase de los puntos de `L` que quedan. Si no queda ninguno, no hay `L_i`.
- Etapa `v_j` (libre): sus rayos son los puntos sueltos de `R`. Ponelos en el orden `τ` y después la clase de `L` que queda.
  `τ` es el orden de `R` que recorre `B_1(u_1), B_2(u_1), …` con `j_1` primero. Si `m = 0`, `τ = (j_1, …, j_k)`.
- Etapa `j_s` (`1 ≤ s ≤ k − 2`): `π = (\{j_{s+1}\}, \{j_{s+2}\}, …, \{j_k\})`. El resto final `\{j_{k−1}, j_k\}` es colineal.

Las clases son correctas. Al borrar `u ∈ L`, las rectas por `u` son `L` y las que dan los rayos. Después de borrar `L`, `R` es uniforme.

### 3.3 Prueba

Hay que ver el Lema 4 en cada transición. Escribo `l'` por un corte de la etapa posterior y `l` por su testigo.

**Libre a libre** (`v_j → v_{j+1}`). Los dos órdenes son `τ` y después la clase de `L`. Los cortes coinciden: `l = l'`.

**Libre a `u_1`.** `τ` refina el orden de rayos de `u_1`. Cada suma prefija de rayos de `u_1` es una suma prefija de `τ`. `l = l'`.
El corte `a(R)`, anterior a la clase de `L`, está en las dos etapas si queda algún punto de `L`.

**`u_i → u_{i+1}`**, ventana `a(u_{i+1})`. En la etapa `u_i` la clase `L_i` contiene a `u_{i+1}`. No es vacía y va última. Luego `a(R)` es un corte de la etapa `u_i`.
Todo corte `l'` de la etapa `u_{i+1}` es una suma de rayos que incluye a `B_1`. Entonces `a(j_1) ≤ l' ≤ a(R)`.
Tomá `l = a(R)`. Vale `l' ≤ l` y `l − l' ≤ a(R) − a(j_1) ≤ a(u_{i+1})`, por la hipótesis.
El peso `a(u_1)` no aparece nunca. Solo sería la ventana de una transición que llega a `u_1`. Si `u_1` es la primera etapa, esa transición no existe. Si antes hay un punto libre, es el caso anterior, que no usa pesos.

**Unión `u_m → j_1`**, ventana `a(j_1)`. Etapa `u_m`: `(B_1, B_2, …, B_q)`, sin clase de `L`. Etapa `j_1`: `(j_2, …, j_k)`, que recorre `B_1 ∖ j_1`, `B_2`, …, `B_q` en orden.
- Corte de `j_1` al terminar el rayo `B_i`, con `i < q`: `l' = a(B_1) + … + a(B_i) − a(j_1)`. Testigo `l = a(B_1) + … + a(B_i)`. Diferencia `a(j_1)`.
- Corte de `j_1` después del primer punto `x` de un rayo `B_i = \{x, y\}`, con `i ≥ 2`: `l' = a(B_1) + … + a(B_{i−1}) − a(j_1) + a(x)`. Testigo `l = a(B_1) + … + a(B_{i−1})`. Diferencia `a(j_1) − a(x) ∈ [0, a(j_1)]`, porque `j_1` es de peso máximo.
- Al terminar `B_q` no hay corte: es el total.

**Unión libre a `j_1`** (solo si `m = 0`). Etapa `v_t`: `(j_1, j_2, …, j_k)`. Etapa `j_1`: `(j_2, …, j_k)`. Cada corte sube en `a(j_1)`.

**Dentro de `R`** (`j_s → j_{s+1}`). Cada corte de la etapa `j_{s+1}` sube en `a(j_{s+1})` en la etapa `j_s`. Es el Teorema E1 de `H2R`. ∎

### 3.4 Control

Programa: `recta_pesada.py`. Arma la pila y la controla con el verificador de otra IA (`insercion/gp5_4_ag_lib.py`): clases de cada etapa, rango, Lema 4 y, con masa total `≤ 70`, el ideal `Γ` completo (ideal de orden, pureza y conteo por grado contra la fórmula de `h`).
Geometrías: la de `gp5` 4 con cada punto de `L` presente con probabilidad `0,7`, y de 0 a 2 puntos libres. Pesos de `R` entre 1 y 5.
- Semillas 1 y 2: `1.198` pilas, `0` fallas del Lema 4. `589` chequeos completos de `Γ`, `0` fallas.
- Control negativo: bajo el peso de un `u_i` con `i ≥ 2`. La misma construcción falla en `590` de `1.194` casos.
- Una primera versión del programa ordenaba mal los puntos libres seguidos. Falló en 14 de 600. Era un error del programa; el enunciado ya decía "el mismo orden `τ`".

Límites. El control usa una sola familia de geometrías, con `|R| = 5`. La prueba vale para todo `k`. El verificador es de otro autor, pero la construcción la programé yo.

### 3.5 Notas

- Con todos los puntos de `L` libres, la hipótesis es vacía. Se parece al caso (P2) del Teorema E2 de `H2R`, que pide `|L| ≥ 3` y una pila base `(P2)`.
- Si `m = 1`, hay al menos un punto libre, porque `|L| ≥ 2`. Entonces la etapa `u_1` nunca es la única de `L`.
- Si `R` no está en posición general, la prueba falla solo en la unión `u_m → j_1`. Ahí hace falta que la pila de `R` empiece de forma compatible con los rayos de `u_m`.
  Si el último punto borrado de `L` es libre y pesa `≥ a(R) − a(j_1)`, la unión vale para cualquier pila de `R`. No lo escribí con detalle.
- El Teorema RP y el Lema N se complementan. Con `L` separado y `(F)` sin solución no hay pila `(P1)`, y RP da otra pila.

---

## 4. Fichas con pelado W2: resultado negativo

### 4.1 La idea

El Teorema W2 de `R8` §4 pela dos puntos `p_1, p_2` de una recta. Sus pesos quedan libres.
Tomá `p_1, p_2 ∈ L`, puntos de fusión. En `N'' = N ∖ \{p_1, p_2\}` sus rectas pasan a ser fantasmas separados. `N''` tiene dos fusiones menos.
Sea `Γ''` una pila de fichas `(σ, ω)` de `N''`, apilada por el eje `y`. Las condiciones de `H2R` §1 quedan así, con `C_s = a(r_1) + … + a(r_s)`:
- `(W2-x)`: hay un orden de los rayos de `p_2` tal que, para cada `s`, alguna suma prefija `M` cumple `C_s ≤ M ≤ C_s + f_s`;
- `(W2-z)`: lo mismo para `p_1` con `u_s`.
`f_s` y `u_s` son las masas de la primera y de la última clase viva de la etapa `s`.
Si se acota `f_s` por el peso de una ficha, todas las condiciones usan solo pesos de `R`. El certificado valdría para todo peso de `L`.

### 4.2 La búsqueda

Programa: `w2fichas.py`. Para cada clase y cada orden total de los 5 pesos de `R` (cámara) busca un certificado válido en toda la cámara.
- Elige 0, 1 o 2 puntos de fusión para pelar, el orden `σ` (los 120), el orden de los rayos y, en cada etapa, una ficha **designada**.
- La ficha designada de `(W2-x)` debe estar antes que toda posición que pueda tener punto de `L` y antes que las demás fichas de su etapa. La de `(W2-z)`, después.
- Las posiciones designadas primeras van antes que las designadas últimas. Así los puntos libres caben en el medio.
- `(F)` para `N''` y las condiciones de pared se prueban con sumas prefijas (Lema de cámara), sobre los 5 pesos.
- `ω` sale de una programación dinámica sobre subconjuntos de posiciones, con las precedencias.

Sin pelar, el programa reproduce la tabla de `H4R` §7. Es un control del buscador.

### 4.3 Resultado

| Clase | Órdenes con certificado sin pelar (de 120) | Con un pelado | Con dos pelados |
|---|---|---|---|
| `gp5` 4 | 48 | 0 más | 0 más |
| `gp5` 5 | 108 | 0 más | 0 más |
| `gp5` 6 | 106 | 0 más | 0 más |
| `gp5` 7 | 102 | 0 más | 0 más |
| `gp5` 8 | 20 | 0 más | 0 más |
| `gp5` 9 | 20 | 0 más | 0 más |
| `gp5` 10 | 0 | 0 más | 0 más |
| cuadrángulo tipo Fano (`|R| = 4`, de 24) | 0 | 0 más | 0 más |

El pelado no agrega ninguna cámara. Archivos: `cert_<clase>_p2.json`.

Por qué falla. La ficha designada tiene que estar en la primera clase de su etapa. Llega ahí desde otra posición.
En esa transición cruza hacia la izquierda todas las posiciones con punto de `L`. La ficha que muere está a la derecha de ese cruce. Entonces `D_s < 0` en algún corte.

### 4.4 Variante "dos finales": mismo obstáculo

Otra familia en 1 eje, también sin pesos de `L`. Borra `k − 2` puntos de `R` con un orden común `ω`, después todo `L`, y deja dos puntos `y, z` de `R`.
- El bloque de `L` no pide nada: con el orden `(y, resto de L, z)` en cada etapa, los cortes coinciden o bajan justo en la ventana.
- La unión entre la última etapa de `R` y la primera de `L` no pide pesos si las posiciones de `y` y de `z` en esa etapa son la primera y la última de `ω`.
- Programa `dos_finales.py`: busca `ω` con `(F)` en las transiciones anteriores y esa condición de extremos, en toda una cámara.
- Resultado: `0` cámaras en las ocho clases de la tabla, también donde `(F)` completa sí tiene solución.
- Razón: la ficha `y` llega a la primera posición en la transición anterior. El segmento `{Y}` da `D = −a(y) < 0`.

Regla que sale de los dos intentos: en una pila de mismo orden, una ficha no puede llegar a un extremo de `ω`. Los extremos solo sirven con puntos de `L` pesados, o cambiando el orden entre etapas. Las dos cosas usan pesos de `L`.

Alcance del resultado negativo.
- Solo descarta certificados válidos en una cámara entera y con cotas que no usan `L`.
- No descarta certificados W2 que usan puntos pesados de `L` como primera y última clase. El Teorema L4 de `H2R` usa justo eso.
- Lo hizo un solo programa. Nadie lo repitió.

---

## 5. Lectura para el Teorema L5

Para `N = L ∪ R` con `R` en posición general quedan estos regímenes.

| Régimen | Certificado | Estado |
|---|---|---|
| Pesos de `R` con solución de `(F)` | Pila `(P1)` de fichas. Vale para todo `L` | Teoremas T, G1, G2, D y tablas de `H4R` |
| `L` separado y `(F)` sin solución | No hay pila `(P1)` (Lema N). Sirve RP si los no libres son pesados | Lema N y Teorema RP |
| Puntos de `L` de peso 1, salvo a lo sumo dos | Pila `(P1)` con cualquier orden en el medio | Teorema H2 (§6.2) |
| Puntos de `L` de peso 1 o `≥ ρ − 1`, salvo a lo sumo dos | Pila H2 por un eje y cadenas de pelado W1 por los otros dos | Teoremas HX (§6.7) y HX′ (§6.8). Stanley en 3 ejes |
| Caso general con `R` en posición general | Certificado CW o pila `(P1)` | Conjetura GP (§6.9). Evidencia en `gp5` 4 |
| Todos los puntos de `L` del mismo peso | Pila `(P1)` de ladrillos y arena | Teorema LU (§6.3) |
| Puntos de `L` livianos, de pesos distintos | Pilas `(P1)` que cambian el orden de `L` entre etapas | Teorema RS (§6.4) si los pesos de `R` están separados. Conjetura RL en general. Lema Q-R de `H2R`; Lema QF y Teorema G de `insercion/gp5_4_INFORME.md`, sin revisar |
| Pesos intermedios | Pelado en 3 ejes con puntos pesados de `L` en los extremos | Hecho a mano solo para `|R| = 4` (Teorema L4) |

Hechos que acotan el trabajo que falta.
- Los puntos libres de `L` no molestan a las pilas `(P1)`: se agregan al final de cada etapa (Teorema E2 de `H2R`).
- Entonces cada clase se reduce a `N_0 = R` más las posiciones: a lo sumo 12 puntos con `|R| = 5`.
- En esas 12 dimensiones el certificado depende de los pesos de `L`. Este texto muestra que no hay atajo: ni `(P1)` sola (Lema N), ni fichas con W2 sin pesos de `L` (§4).
- Camino que veo: un cubrimiento por árboles de cortes, como el de `PG(2,3)`, con tres familias: `(P1)`, RP y W2 con extremos pesados. No lo empecé.

---

## 6. Recta liviana: qué puntos de `L` cuentan

Esta sección usa el Lema de cobertura de `H4R` §1. Dice: el Lema 4 entre dos etapas equivale a que cada clase `X` de la primera con `a(X) > δ` tenga una **receptora** `X'` en la segunda, con `izq(X') ≤ izq(X)` y `der(X') ≤ der(X)`.
Acá `δ = a(r_{s+1})` es la ventana, `izq` es la masa anterior a la clase y `der` la posterior. Los pesos son enteros.

### 6.1 Lema de densidad

**Lema LD.** Sean `π` y `π'` dos composiciones de masas `M` y `M' = M − δ`, con pesos enteros. Toda clase `X` de `π` con `a(X) = δ + 1` tiene receptora en `π'`, para cualquier `π'`.
En particular, si toda clase de `π` pesa a lo sumo `δ + 1`, vale el Lema 4 entre `π` y `π'`.

*Prueba.* Sea `X` una clase de `π` con `a(X) = δ + 1`. Entonces `izq(X) + 1 ≤ M − δ = M'`.
Los cortes de `π'` son enteros. Hay una clase `X'` de `π'` con `izq(X') ≤ izq(X)` e `izq(X') + a(X') ≥ izq(X) + 1`.
Entonces `der(X') = M' − izq(X') − a(X') ≤ M − δ − izq(X) − 1 = der(X)`. Para la segunda frase, aplicá el Lema de cobertura. ∎

Lectura: una clase que excede la ventana en 1 no pide nada. Los puntos de peso 1 son arena.

### 6.2 Teorema H2: a lo sumo dos puntos de `L` con peso distinto de 1

**Teorema H2.** Sea `N = L ∪ R` con `R` en posición general. Suponé `a(u) = 1` para todo `u ∈ L`, salvo a lo sumo dos puntos `h_1, h_2` de peso cualquiera.
Tomá cualquier `r_1 ∈ R` y ordená el resto con `a(r_2) ≥ … ≥ a(r_k)`.
En cada etapa poné primero la clase de `h_1`, última la clase de `h_2`, y las demás clases en **cualquier** orden.
Entonces eso es una pila anidada en 1 eje con `(P1)`. Vale para todo peso de `R`, todo peso de `h_1` y de `h_2`, todo `|L|`, todo `|R|` y todo patrón de fusiones.

*Prueba.* Fijá `s < k` y `δ = a(r_{s+1})`. Una clase de la etapa `s` es una recta por `r_s`, sin `r_s` y sin los borrados.
Tiene a lo sumo un punto de `L`, porque si no sería `L`. Tiene a lo sumo un punto de `R`, por posición general. Ese punto es una ficha `r_t` con `t ≥ s + 1`, y `a(r_t) ≤ a(r_{s+1})`.
- Una clase sin `h_1` ni `h_2` pesa a lo sumo `a(r_{s+1}) + 1`. Si excede la ventana, pesa justo `δ + 1` y tiene receptora por el Lema LD, que vale clase por clase.
- La clase `X` de `h_1` es la primera. Su receptora es la clase `X'` de `h_1` en la etapa `s + 1`. Vale `izq = 0` en las dos.
  `der(X') ≤ der(X)` equivale a `a(X) − a(X') ≤ δ`. La diferencia es el peso de la ficha de `h_1` en la etapa `s` menos el de la etapa `s + 1`. Es a lo sumo `a(r_{s+1})`.
- La clase de `h_2` es la última. El caso es simétrico, con `der = 0`.
El Lema de cobertura da el Lema 4 en cada transición. La pila borra solo `R` y deja `L`. ∎

Casos particulares: todo `L` de peso 1 (cualquier orden en todas las etapas) y un solo punto pesado en `L`.

**El número dos es justo.** Con tres puntos de `L` de peso distinto de 1 puede no haber pila `(P1)`.
Ejemplo de `insercion/gp5_4_INFORME.md` (C1): cuadrángulo tipo Fano con `a(r) = (6, 3, 2, 1)` y puntos de fusión de pesos `5, 19, 12`.

**Control.** `dos_pesados_en_L.py 1 1500`: geometría de `gp5` 4 con puntos de `L` presentes al azar y de 0 a 3 puntos libres. Órdenes del medio al azar.
`1.500` pilas pasan el Lema 4. `1.496` chequeos completos de `Γ`, `0` fallas. Control negativo, con un tercer punto pesado en el medio: fallan `1.395` de `1.497`.

### 6.3 Teorema LU: todos los puntos de `L` del mismo peso

**Teorema LU.** Sea `N = L ∪ R` con `R` en posición general. Suponé (N1): toda recta de `R` tiene su punto en `L`. Suponé que todos los puntos de `L` pesan lo mismo, `g ≥ 1`.
Sea `σ` **cualquier** orden de `R`. En la etapa `s` poné primero las clases con ficha, en el orden `r_k, r_{k−1}, …, r_{s+1}`, y después las clases sin ficha.
Entonces eso es una pila anidada en 1 eje con `(P1)`.

*Prueba.* Por (N1) y posición general, la clase de la ficha `r_t` pesa `a(r_t) + g` en toda etapa. Las clases sin ficha pesan `g`.
Sea `l'` un corte de la etapa `s + 1`.
- Si `l'` termina en la clase número `j` con ficha: vale `l' = Σ_{i<j} (a(r_{k−i}) + g)`. El corte número `j` de la etapa `s` vale lo mismo. Diferencia `0`.
- Si `l'` termina después de todas las fichas y de `i ≥ 1` clases sin ficha: en la etapa `s` tomá el corte después de todas las fichas y de `i − 1` clases sin ficha.
  Tiene una ficha más, `r_{s+1}`, y una clase de peso `g` menos. Diferencia `a(r_{s+1})`.
  Es un corte propio: la etapa `s` tiene una clase sin ficha menos que la etapa `s + 1`, e `i` es menor que la cantidad de la etapa `s + 1`. ∎

No pide nada sobre los pesos de `R`, ni sobre `g`, ni sobre el orden `σ`. Vale con cualquier patrón de fusiones.
Contraste con el Lema N: con pesos de `L` separados hace falta `(F)`. Con pesos de `L` iguales no hace falta nada.

**Control.** `recta_liviana.py lu 1 800`: `800` pilas con `σ` al azar, pesos de `R` y `g` entre 1 y 6. `0` fallas. `632` chequeos completos de `Γ`. Control negativo, con un punto de `L` de otro peso: fallan `751` de `800`.

### 6.4 Teorema RS: `L` liviano y `R` separado

**Teorema RS.** Sea `N = L ∪ R` con `R` en posición general y `g = máx_{u ∈ L} a(u)`. Suponé `a(r_2) ≥ … ≥ a(r_k) ≥ g` y `a(r_t) − a(r_{t+1}) ≥ g` para `2 ≤ t ≤ k − 1`.
En la etapa `s < k` poné última la clase de la ficha que muere, `r_{s+1}`. En la etapa `k` poné último el punto de `L` de la recta `r_{k−1} r_k`, si existe. El resto, en cualquier orden.
Entonces eso es una pila anidada en 1 eje con `(P1)`.

*Prueba.* Fijá `s < k` y `δ = a(r_{s+1})`.
Una clase sin ficha pesa a lo sumo `g ≤ δ`. La clase de una ficha `r_t` con `t > s + 1` pesa a lo sumo `a(r_t) + g ≤ a(r_{s+1})`. Ninguna excede la ventana.
La clase `X` de `r_{s+1}` pesa `δ + u`, con `u` el peso de su punto de `L`, o `0`. Es la última: `der(X) = 0`.
Si `u = 0`, la clase pesa `δ` y no necesita receptora.
Si `u > 0`, su receptora es la última clase `X'` de la etapa `s + 1`. Hace falta `a(X') ≥ u`.
Si `s + 1 < k`, `X'` contiene a la ficha `r_{s+2}` y pesa al menos `a(r_k) ≥ g ≥ u`. Si `s + 1 = k`, `X'` es ese mismo punto de `L` y pesa `u`. ∎

### 6.5 Lema de lados

Los tres teoremas salen de un mismo criterio. Solo mira los puntos pesados de `L`.

**Lema de lados.** Sea `N = L ∪ R` con `σ` un orden de `R`. Sea `H = \{h_1, …, h_m\} ⊆ L`, en ese orden.
Suponé que, para cada `s < k`, toda clase de la etapa `s` sin punto de `H` pesa a lo sumo `a(r_{s+1}) + 1`.
En cada etapa repartí las clases sin punto de `H` en los huecos `0, 1, …, m`: el hueco `j` va entre la clase de `h_j` y la de `h_{j+1}`. Dentro de un hueco, cualquier orden.
Si para todo `s < k` y todo `j` vale
$$izq_{s+1}(h_j) \le izq_s(h_j) \qquad\text{y}\qquad der_{s+1}(h_j) \le der_s(h_j),$$
entonces es una pila anidada en 1 eje con `(P1)`. Acá `izq_s(h)` y `der_s(h)` son las masas antes y después de la clase de `h` en la etapa `s`.

*Prueba.* Una clase sin punto de `H` que excede la ventana tiene receptora por el Lema LD. La clase de `h_j` tiene por receptora a la clase de `h_j` de la etapa siguiente. ∎

Lecturas.
- `m = 0`: es el Lema LD. `m ≤ 2` con todo en el hueco del medio: es el Teorema H2.
- Las fichas que no están sobre un punto de `H` son libres: pueden cambiar de hueco entre etapas. Una fusión en un punto liviano de `L` no ata nada.
- Si `H = L` y toda recta de `R` tiene su punto en `L` (N1), las dos desigualdades para todo `j` equivalen a `(F)` con `ω = (h_1, …, h_m)`.
  Razón: `izq_s(h_j) − izq_{s+1}(h_j) = D_s(P)` con `P` el segmento anterior a `h_j`. `der` da la cota superior en el segmento que termina en `h_j`.
- Entonces el Lema de lados interpola entre el Lema de fichas (todo pesado) y el Lema LD (nada pesado). El Lema N dice que, con (N1) y pesos separados, las condiciones son necesarias.

Qué falta. El lema pide que las clases sin punto de `H` pesen a lo sumo la ventana más 1. Con pesos de `R` decrecientes, eso vale si los puntos fuera de `H` pesan 1. Con puntos livianos de peso mayor que 1 las clases pueden exceder la ventana en más de 1, y hace falta ubicar sus receptoras. El Teorema RS es un caso. La Conjetura RL es el enunciado general.

### 6.6 Conjetura RL y evidencia

**Conjetura RL.** Sea `N = L ∪ R` con `R` en posición general. Si todo punto de `L` pesa menos que todo punto de `R`, hay pila `(P1)` en 1 eje.

Evidencia. `recta_liviana.py sondeo 7 400 G`, con `G = 1, 2, 3, 5, 8`: pesos de `L` entre 1 y `G`, pesos de `R` entre `G + 1` y `G + 7`, geometría de `gp5` 4 con puntos presentes al azar.
`2.000` instancias. El buscador exhaustivo de otra IA halló pila `(P1)` en las `2.000`.
No tengo prueba. Los empates o casi empates entre pesos de `R` son el caso difícil: ahí varias clases exceden la ventana y hay que acomodar arena.

### 6.6 bis. Regla general para la hipótesis de H2

La prueba de H2 solo usa esto: toda clase sin `h_1` ni `h_2` pesa a lo sumo `a(r_{s+1}) + 1` en la etapa `s`.
Con `σ` decreciente desde `r_2`, eso equivale a tres condiciones sobre cada `u ∈ L` distinto de `h_1` y `h_2`:
- `a(u) ≤ a(r_k) + 1`;
- si `u` está en la recta de dos puntos seguidos `r_s, r_{s+1}`, entonces `a(u) ≤ 1`;
- si `u` está en la recta de `r_s` y `r_t` con `t ≥ s + 2`, entonces `a(u) ≤ a(r_{s+1}) − a(r_t) + 1`.
El Teorema H2 vale con esa hipótesis más débil, para `k ≥ 2`. El revisor comprobó la equivalencia en `5.000` casos.

### 6.7 Teorema HX: dos puntos de peso intermedio

**Teorema HX.** Sea `N = L ∪ R` con `R` en posición general. Suponé que todo punto de `L` pesa `1` o pesa al menos `a(R)`, salvo a lo sumo dos puntos de peso cualquiera.
Entonces `h(N(a)^*)` es una O-sucesión pura. Vale para todo peso de `R`, todo `|L|`, todo `|R|` y todo patrón de fusiones.
El certificado usa 3 ejes cuando hay más de dos puntos de `L` con peso distinto de 1. No da la Conjetura A literal.

Notación. `V` es el conjunto de los puntos de `L` con peso `≥ máx(2, a(R))`. `P` es el de los demás puntos de peso distinto de 1; `|P| ≤ 2`.
Uso el Teorema W1 de `R8` §1: si `Γ'` es un ideal de orden puro con la función de Hilbert de `N ∖ p`, y su pared en un eje está contenida en la escalera `E_p` de `N / p`, entonces `p` se agrega por ese eje con **cualquier** peso.

*Prueba.*
**Caso 0: `|V| + |P| ≤ 2`.** Es el Teorema H2.

**Elección.** Si no, elegí dos extremos `h_1, h_2` y dos listas de puntos a pelar, `Z` (eje `z`) y `X` (eje `x`).
- Si `|V| = 1`: entonces `|P| = 2`. Tomá `h_1` el punto de `V`, `h_2` un punto de `P`, `X = (p_2)` con el otro punto de `P`, y `Z` vacía.
- Si `|V| ≥ 2`: tomá `h_1, h_2 ∈ V`. `Z` empieza con un punto de `P`, si hay, y sigue con los demás puntos de `V`. `X = (p_2)` si queda otro punto de `P`.
En los dos casos `a(h_1) ≥ a(R)`. Si `Z` no es vacía, también `a(h_2) ≥ a(R)`. Todo punto de `Z` salvo el primero pesa `≥ a(R)`.

**Base.** `N'' = N` sin los puntos de `Z` y de `X`. Sus únicos puntos de `L` con peso distinto de 1 son `h_1` y `h_2`.
Sea `Γ''` el ideal de la pila del Teorema H2 de `N''`, apilada por el eje `y`, con escaleras en `(z, x)`. Sea `m'' = a(N'')` y `C_s = a(r_1) + … + a(r_s)`.
La etapa `s` ocupa `C_{s−1} ≤ y < C_s`. Su primera clase es la de `h_1` y pesa `f_s ≥ a(h_1)`. Su última clase es la de `h_2` y pesa `u_s ≥ a(h_2)`.
- Pared `x = 0` de `Γ''`: en la franja de la etapa `s`, `z < m'' − C_s − f_s`.
- Pared `z = 0` de `Γ''`: en la franja de la etapa `s`, `x < m'' − C_s − u_s`.

**Paso X** (si `X = (p_2)`). Las clases de `(N'' ∪ p_2) / p_2` son los rayos de `p_2` en `R`, en cualquier orden, y al final la clase de los puntos de `L` que quedan.
El último corte es `a(R)`. Su rectángulo en `E_{p_2}` es `y < a(R)`, `z < m'' − a(R)`.
La pared `x = 0` de `Γ''` cabe ahí: `C_s ≤ a(R)`, y `m'' − C_s − f_s ≤ m'' − a(R)` porque `f_s ≥ a(h_1) ≥ a(R)`.
W1 da `Γ' = ([0, a(p_2)) × E_{p_2}) ∪ (Γ'' + a(p_2) e_x)`, para todo peso de `p_2`.
Su pared `z = 0` tiene dos partes: el rectángulo `x < a(p_2)`, `y < a(R)`; y la pared `z = 0` de `Γ''` corrida en `a(p_2)`.

**Paso Z.** Sea `Z = (z_1, …, z_j)`, de afuera hacia adentro. Agregá primero `z_j`, después `z_{j−1}`, y así hasta `z_1`.
Las clases de `z_i` son sus rayos en `R`, en cualquier orden, y al final la clase `Λ_i` de los puntos de `L` presentes. El último rectángulo de `E_{z_i}` es `x < a(Λ_i)`, `y < a(R)`.
- `z_j`, el de más adentro. La pared `z = 0` de `Γ'` tiene `y < a(R)`. Su primera parte tiene `x < a(p_2) ≤ a(Λ_j)`.
  Su segunda parte tiene `x < a(p_2) + m'' − C_s − u_s`. Como `m'' = a(R) + a(L'')` y `a(Λ_j) = a(p_2) + a(L'')`, alcanza `u_s ≥ a(R) − C_s`. Vale porque `u_s ≥ a(h_2) ≥ a(R)`.
  Si `X` es vacía, la cuenta es la misma con `a(p_2) = 0`.
- `z_i` con `i < j`. La pared `z = 0` del ideal anterior es la escalera `E_{z_{i+1}}`. Sus puntos tienen `y < a(R)` y `x < a(R) + a(Λ_{i+1})`.
  Vale `a(Λ_i) = a(Λ_{i+1}) + a(z_{i+1}) ≥ a(Λ_{i+1}) + a(R)`, porque `z_{i+1}` pesa `≥ a(R)`. Entonces la pared cabe en el último rectángulo de `E_{z_i}`.
Cada paso es el Teorema W1. El peso de `z_1` no se usa nunca. El de `p_2` tampoco. ∎

**Control.** `tres_ejes_hx.py`, semillas 1 y 2: `1.200` certificados, repartidos en los 12 casos (`|V|` de 0 a 3, `|P|` de 0 a 2). Órdenes de rayos y del medio al azar.
Cada uno arma `Γ` con la construcción del Teorema 1′ (programa de otra IA) y controla ideal de orden, pureza y conteo por grado. `0` fallas.
Control negativo (`tres_ejes_hx.py 3 600 negativo`): un punto tratado como pesado sin serlo. Fallan `47` de `600`, todas con tres o más puntos de peso distinto de 1.
Límites: geometría de `gp5` 4 y sus subcasos, pesos de `R` entre 1 y 3, masa total `≤ 62`. La prueba depende del Teorema W1, que es de otra IA.

**Qué deja afuera.** Tres o más puntos de `L` con peso entre `2` y `a(R) − 1`. El umbral `a(R)` no es justo: las cuentas piden `a(h_1) ≥ a(R) − C_s`.

### 6.8 Familia CW: cadenas de pelado sobre una pila H2

Generaliza el Teorema HX. Las condiciones son cuentas con sumas prefijas. No hay búsqueda de pilas.

**Datos.** `N = L ∪ R`, `R` en posición general. Para `u ∈ L`, sus **rayos** son las rectas por `u` cortadas con `R`: pares o puntos sueltos.
Un **orden de rayos** de `u` da sus sumas prefijas `PS(u)`. La última es `a(R)`. En la escalera de un punto pelado, la clase de los puntos de `L` que quedan va siempre última.
Un certificado CW consta de:
- dos extremos `h_1, h_2 ∈ L`;
- una cadena `Z = (z_1, …, z_i)` y una cadena `X = (x_1, …, x_j)` de puntos de `L`, de afuera hacia adentro, con un orden de rayos para cada uno;
- `h_1`, `h_2` y los puntos de `Z` y de `X` son distintos entre sí;
- todo punto de `L` fuera de `h_1, h_2, Z, X` pesa 1;
- un orden `σ = (r_1; resto decreciente)` de `R`.
Sea `C_s = a(r_1) + … + a(r_s)`. Sean `f_s` y `u_s` los pesos de las clases de `h_1` y de `h_2` en la etapa `s` de la pila H2 de `N'' = N ∖ (Z ∪ X)`.

**Condiciones.**
- (C1) Para dos puntos seguidos de una cadena, `u` afuera y `v` adentro: cada `l' ∈ PS(v)` tiene un `l ∈ PS(u)` con `l' ≤ l ≤ l' + a(v)`.
- (C2) Para `x_j`, el de más adentro de `X`: para cada etapa `s` hay `M ∈ PS(x_j)` con `C_s ≤ M ≤ C_s + f_s`.
- (C3) Para `z_i`, el de más adentro de `Z`: para cada etapa `s` hay `M ∈ PS(z_i)` con `C_s ≤ M ≤ C_s + u_s`.

**Teorema CW.** Si valen (C1), (C2) y (C3), `h(N(a)^*)` es una O-sucesión pura. Los pesos de `z_1` y de `x_1` no aparecen en ninguna condición.

*Prueba.* Es la del Teorema HX con rectángulos generales en lugar del último.
`Γ''` es el ideal de la pila H2 de `N''` por el eje `y`. Su pared `x = 0` en la franja de la etapa `s` es `z < m'' − C_s − f_s`. Su pared `z = 0` es `x < m'' − C_s − u_s`.
- Cadena `X`, de adentro hacia afuera. Para `x_j`: el rectángulo de la etapa `s` cabe en el rectángulo `y < M`, `z < m'' − M` de `E_{x_j}` si `C_s ≤ M ≤ C_s + f_s`. Es (C2).
  Para `x_t` con `t < j`: la pared `x = 0` del ideal anterior es la escalera `E_{x_{t+1}}`. Su masa es la de `E_{x_t}` menos `a(x_{t+1})`.
  Una escalera está contenida en la otra si y solo si vale el Lema 4 entre las dos composiciones, con ventana `a(x_{t+1})`. Es (C1).
- Cadena `Z`, de adentro hacia afuera. La pared `z = 0` del ideal con toda la cadena `X` tiene dos partes.
  La primera es `x < a(X)`, `y < a(R)`. Cabe en el último rectángulo de `E_{z_i}`, que es `x < a(Λ)`, `y < a(R)`, porque los puntos de `X` están en `Λ`.
  La segunda es la pared de `Γ''` corrida en `a(X)`. Cabe en el rectángulo del corte `M` si `C_s ≤ M ≤ C_s + u_s`. Es (C3).
  Para `z_t` con `t < i`: como en la cadena `X`. Es (C1).
Cada paso es el Teorema W1 de `R8` §1. ∎

**Lema de saltos.** Sea `ρ(u)` el mayor peso de un rayo de `u`. Dos sumas prefijas seguidas de `u` difieren en a lo sumo `ρ(u)`, y la primera es a lo sumo `ρ(u)`.
Entonces, para todo entero `l'` con `1 ≤ l' ≤ a(R)`, la menor suma prefija `l ≥ l'` cumple `l − l' ≤ ρ(u) − 1`.
Consecuencias: (C1) vale si `a(v) ≥ ρ(u) − 1`. (C2) vale si `a(h_1) ≥ ρ(x_j) − 1`. (C3) vale si `a(h_2) ≥ ρ(z_i) − 1`.

**Teorema HX′.** Sea `ρ` el máximo entre el mayor peso de un punto de `R` y el mayor `a(r) + a(r')` sobre los pares de `R` cuya recta tiene punto en `L`. Vale `ρ ≥ ρ(u)` para todo `u ∈ L`.
**Corrección del 4 de diciembre.** La primera versión definía `ρ` solo con los pares. Era un error: un punto de `R` puede ser un rayo suelto de `u` y pesar más que todos los pares. El revisor dio un ejemplo donde el paso de la prueba fallaba (§9). Con esta definición la prueba vale.
Si todo punto de `L` pesa `1` o pesa al menos `ρ − 1`, salvo a lo sumo dos puntos de peso cualquiera, vale la conjetura de Stanley para `(N, a)`.

*Prueba.* Sea `V` el conjunto de puntos de `L` con peso `≥ máx(2, ρ − 1)` y `P` el de los otros puntos de peso distinto de 1, con `|P| ≤ 2`.
Si `|V| + |P| ≤ 2`, es H2. Si `|V| = 1`: extremos el punto de `V` y un punto de `P`; `X` el otro punto de `P`. Si `|V| ≥ 2`: extremos en `V`; `Z` empieza con un punto de `P` y sigue con el resto de `V`; `X` es el otro punto de `P`.
Las tres condiciones salen del Lema de saltos. ∎

**Corolario (`R` unitario).** Si todos los puntos de `R` pesan 1 y `R` está en posición general, vale la conjetura de Stanley para **todo** peso en `L`. Ahí `ρ ≤ 2`.

**Control.** `cadenas_w.py`: busca un certificado CW para pesos dados y, con masa total `≤ 60`, arma `Γ` con el programa de otra IA y controla ideal, pureza y conteo.
- Certificados armados como ideales completos: `300` (`R` en `1..4`, pesados en `2..6`), `294`, `4` y `19` en otras corridas; `400`, `387`, `360` y `29` en `tres_intermedios.py`; `1.200` en `tres_ejes_hx.py`. `0` fallas.
- El cuadrángulo tipo Fano duro de §6.2 (`a(r) = (6, 3, 2, 1)`; `5, 19, 12`) tiene certificado CW. Su `Γ` pasa el chequeo completo.
- Las tres instancias sin pila `(P1)` de §2.3 tienen certificado CW: extremos `A` y `B`, y `C, h_1, …, h_4` pelados por el eje `x`.

### 6.9 Conjetura GP y sondeos

**Conjetura GP.** Para todo `N = L ∪ R` con `R` en posición general y todo vector de pesos, `h(N(a)^*)` es una O-sucesión pura.

Sondeo con `cadenas_w.py` en la geometría de `gp5` 4, con las siete posiciones presentes. De 3 a 7 puntos de `L` con peso distinto de 1, al azar.
Para cada instancia: primero CW; si no hay, Teorema RP; si no, búsqueda exhaustiva de pila `(P1)` con tope de tiempo.

| Pesos de `R` | Pesos de los puntos pesados de `L` | CW | `(P1)` | Sin decidir (tope) | Sin certificado |
|---|---|---|---|---|---|
| `1..4` | `2..6` | 300 | 0 | 0 | 0 |
| `1..9` | `2..9` | 400 | 0 | 0 | 0 |
| `1..9` | `2..40` | 400 | 0 | 0 | 0 |
| `1..30` | `2..30` | 399 | 1 | 0 | 0 |
| `1..30` | `2..4` | 157 | 236 | 7 | 0 |
| `1..6` | `2..200` | 400 | 0 | 0 | 0 |

Con exactamente tres puntos de peso distinto de 1 (`tres_intermedios.py`, cinco regímenes, `2.000` instancias): siempre hubo certificado "un pelado sobre H2" o pila `(P1)`.

**Sondeo en configuraciones generales.** `sondeo_general.py`, registro `sondeo_general.log`. `R` con `k` puntos en posición general; fusiones al azar de 2 o 3 rectas; posiciones ausentes; de 0 a 2 puntos libres; de 3 a 7 puntos de `L` con peso distinto de 1.

| `k` | Pesos de `R` | Pesos de los puntos pesados de `L` | Instancias | CW | `(P1)` | Sin certificado |
|---|---|---|---|---|---|---|
| 4, 5, 6 | `1..5` | `2..6` | 900 | 900 | 0 | 0 |
| 7 | `1..4` | `2..5` | 300 | 300 | 0 | 0 |
| 5 | `1..9` | `2..9` | 500 | 500 | 0 | 0 |
| 6 | `1..9` | `2..30` | 500 | 500 | 0 | 0 |
| 4 | `1..20` | `2..4` | 300 | 275 | 25 | 0 |
| 5 | `1..20` | `2..4` | 300 | 231 | 69 | 0 |
| 5 | `1..20` | `2..20` | 300 | 300 | 0 | 0 |

Total: `3.100` instancias, ninguna sin certificado y ninguna cortada por tope. De los certificados CW, `1.709` se armaron como ideales completos: `0` fallas.

Lectura.
- CW falla cuando los puntos de `L` son livianos pero no unitarios y los pesos de `R` son grandes. Ahí siempre apareció una pila `(P1)`.
- Los dos mecanismos se complementan en todos los casos probados. No hay prueba de que cubran todo.
- Para probar la Conjetura GP faltaría: (a) la Conjetura RL, o una base más general que H2 con puntos livianos de peso mayor que 1 en el medio; (b) una regla para elegir los extremos y las cadenas cuando hay tres o más puntos de peso entre `2` y `ρ − 2`; (c) cadenas que admitan puntos pesados de `R`, como en §6.10.
- Los sondeos cubren `|R|` de 4 a 7 y pesos chicos. No son una prueba.

### 6.10 Esquema de dos escalas: puntos pesados de `R` en las cadenas

Otra IA investigó el hueco de CW. Informe: [`gp_ag_INFORME.md`](gp_ag_INFORME.md). Sus Teoremas RS1 y CW′ fueron revisados por una tercera IA: correctos, con dos correcciones (§9).
- **RS1**: pila `(P1)` con un punto pesado `h` primero y la clase de la ficha que muere al final.
- **CW′**: el Teorema CW vale con cualquier pila `(P1)` de `N''` como base. Su prueba solo usa la primera y la última clase.
- En `1.600` instancias del régimen donde CW fallaba, CW, RS1 o CW′ dieron certificado en `1.599`, sin buscador exhaustivo.

Quedó una instancia sin CW, sin CW′ hallado y con el buscador de pilas `(P1)` cortado a los 600 s.
`R` con pesos `29, 1, 1, 12, 23`; cinco puntos de `L` de peso entre 2 y 4, uno de ellos libre; el resto de peso 1.

**Esa instancia tiene certificado.** Programa `dos_escalas_instancia.py`. Lo armé a mano con esta receta:
1. Eje `z`, primero: los tres puntos pesados de `R`, en orden `29, 23, 12`, como una pila de 1 eje. En cada etapa la clase de la ficha que muere va última.
2. Eje `z`, después: tres puntos de `L` de peso mayor que 1, pelados como en CW.
3. Eje `y`: la pila H2 de lo que queda. Ahí `R` tiene solo los dos puntos de peso 1.
El ideal `Γ` completo, de masa total 85, pasa el control: ideal de orden, pureza y conteo contra `h`.

Por qué funciona.
- Para los puntos pesados de `R`, los puntos de `L` son livianos: solo la clase que muere excede la ventana. Es el caso del Teorema RS.
- Para los puntos livianos de `R`, los puntos de `L` son pesados: `ρ ≤ 2` y vale CW.
- La unión entre el último punto pesado de `R` y el primer punto pelado de `L` es un Lema 4 con ventana chica. Vale porque la etapa de ese punto de `R` empieza con clases de peso 1.

Esto no es un teorema. Es un certificado verificado y una receta. Muestra que la familia correcta admite puntos de `R` en las cadenas, ordenados por escala de peso.

**Familia CWR: la receta programada.** `cadenas_wr.py` busca certificados con `p` puntos pesados de `R` al principio del eje `z` y CW para el resto. Con `p = 0` es CW. Son cuentas; no usa el buscador exhaustivo.
Condiciones que controla: en las etapas pesadas, toda clase salvo la que muere pesa a lo sumo la ventana más 1; la clase que muere tiene receptora en la última clase de la etapa siguiente; la unión con el primer punto pelado de `L`, o con la base, es un Lema 4 contra los cortes de la última etapa pesada.
Sondeo en el régimen donde CW fallaba (`R` en `1..20`, puntos pesados de `L` en `2..4`, configuraciones generales):

| `k` | Instancias | CW | CWR con `p ≥ 1` | Solo pila `(P1)` por búsqueda | Sin certificado |
|---|---|---|---|---|---|
| 4 | 300 | 275 | 23 | 2 | 0 |
| 5 | 300 | 231 | 66 | 3 | 0 |

Antes, 94 de esas 600 instancias dependían del buscador exhaustivo. Con CWR quedan 5.

Segunda medición, más amplia (`pendientes_cwr.py`, registro `pendientes_cwr.log`):

| `k` | Pesos de `R` | Pesados de `L` | Instancias | CW | CWR con `p ≥ 1` | Solo pila `(P1)` por búsqueda | Sin certificado |
|---|---|---|---|---|---|---|---|
| 5 | `1..30` | `2..4` | 400 | 203 | 184 | 13 | 0 |
| 5 | `1..12` | `2..3` | 400 | 363 | 35 | 2 | 0 |
| 6 | `1..20` | `2..4` | 300 | 213 | 81 | 6 | 0 |
| 5 | `1..9` | `2..9` | 400 | 400 | 0 | 0 | 0 |
| 6 | `1..9` | `2..30` | 300 | 300 | 0 | 0 | 0 |

Total: `1.800` instancias; `1.779` con CW o CWR; `21` solo con pila `(P1)` hallada por búsqueda; `0` sin certificado.
Las 21 están guardadas en `pendientes_cwr.jsonl`, con su configuración, sus pesos y el orden de borrado de la pila hallada. Son el material para el paso siguiente: más de dos escalas, o puntos pesados de `R` también en el eje `x`.
`307` certificados de esta corrida se armaron como ideales completos, hasta masa 90: `0` fallas.
El enunciado general de CWR no está escrito como teorema ni revisado. Cada certificado hallado sí está verificado por su ideal.
Enunciado que habría que probar: partir `R` en pesados y livianos de modo que `L` sea liviano para los primeros y pesado para los segundos, y repetir si hay más escalas.

**Cierre de la instancia.** `decidir_instancia.py` terminó: el buscador exhaustivo halló pila `(P1)` en `1.520` s (registro `decidir_instancia.log`). La familia de §6.12 la halla en menos de un centésimo de segundo.

### 6.11 Lema de núcleos: el Lema 4 como zonas prohibidas

Secciones 6.11 a 6.16: escritas el 5 de diciembre de 2026. Otra IA revisó 6.11, 6.12, 6.12 bis, 6.13 y 6.15 (§9). No revisó 6.14 ni 6.16.

Sean `π` y `π'` dos composiciones de masas `M` y `M' = M − δ`, con pesos enteros.
Para una clase `X` de `π` con `a(X) ≥ δ + 2`, su **núcleo** es el intervalo de enteros `K(X) = [izq(X) + 1, izq(X) + a(X) − δ − 1]`.
Una clase con `a(X) ≤ δ + 1` no tiene núcleo.

**Lema de núcleos.** Vale el Lema 4 entre `π` y `π'` si y solo si ningún corte propio de `π'` cae en un núcleo de `π`.

*Prueba.* Sean `0 = l_0 < l_1 < … < l_c = M` los cortes de `π`, con los dos extremos. Sea `l'` un corte propio de `π'`. Vale `1 ≤ l' ≤ M − δ − 1`.
Sea `i` con `l_i < l' ≤ l_{i+1}`. El menor corte de `π` que es `≥ l'` es `l_{i+1}`.
El Lema 4 pide un corte propio `l` con `l' ≤ l ≤ l' + δ`. Falla en `l'` si y solo si `l_{i+1} > l' + δ` o `l_{i+1} = M`.
En el segundo caso, `l' ≤ M − δ − 1` da también `l_{i+1} > l' + δ`.
Entonces falla si y solo si `l_i + 1 ≤ l' ≤ l_{i+1} − δ − 1`. Ese intervalo es el núcleo de la clase entre `l_i` y `l_{i+1}`. ∎

Lecturas.
- Es el Lema de cobertura dicho con posiciones: una receptora de `X` es una clase de `π'` sin cortes dentro del núcleo de `X`.
- El núcleo tiene `a(X) − δ − 1` enteros. Con exceso 1 es vacío: es el Lema LD.
- Medido desde la derecha, el núcleo empieza en `der(X) + 1`. El lema es simétrico.

### 6.12 Pilas de recta fija

**Definición.** Sea `N = L ∪ R` con `R` en posición general. Un **lugar** es un punto de `L`, o un lugar virtual de peso 0 por cada recta de `R` sin punto en `L`.
Sea `ω` un orden total de los lugares y `σ = (r_1, …, r_k)` un orden de `R`.
En la etapa `s`, la ficha `r_t` con `t > s` está en el lugar `pos(s, t)`, el de la recta `r_s r_t`. Por posición general, dos fichas de una etapa no comparten lugar.
La **pila de recta fija** de `(σ, ω)` ordena las clases de cada etapa por el orden `ω` de sus lugares. Un punto de `L` sin ficha es una clase suelta. Un lugar virtual sin ficha no es clase.
Los puntos de `L` guardan el mismo orden en todas las etapas. Las fichas saltan de un lugar a otro. Es una pila `(P1)`: borra solo `R`.

Notación. Un **borde** es una posición entre dos lugares seguidos de `ω`, o uno de los dos extremos: antes del primer lugar y después del último. Para un borde `q`: `λ(q)` es el peso de los puntos de `L` a su izquierda y `B_s(q)` es el peso de las fichas de la etapa `s` a su izquierda.
La masa de la etapa `s` a la izquierda de `q` es `f_s(q) = λ(q) + B_s(q)`. Los cortes propios de la etapa `s` son los valores `f_s(q)` distintos de `0` y de la masa total. Varios bordes pueden dar el mismo valor.

**Criterio exacto.** La pila de recta fija de `(σ, ω)` es anidada si y solo si, para todo `s < k`, ningún corte propio `f_{s+1}(q')` cae en el núcleo de una clase de la etapa `s`.
Es el Lema de núcleos. El núcleo de la clase de la ficha `r_t` en el lugar `u` es el intervalo abierto de `f_s(q_u)` a `f_s(q_u) + a(r_t) + a(u) − a(r_{s+1})`, con `q_u` el borde izquierdo de `u`.

Relación con `(F)`. `(F)` pide `0 ≤ B_s(q) − B_{s+1}(q) ≤ a(r_{s+1})` en todo borde `q`. Entonces el corte `f_s(q)` sirve para `f_{s+1}(q)`: se compara cada borde consigo mismo.
`(F)` es suficiente y no es necesaria: el corte que sirve puede estar en otro borde. Con `L` pesado y separado no hay otro borde útil, y `(F)` es necesaria (Lema N). Con `L` liviano hay muchos.
Entonces las pilas de recta fija son el modelo de fichas con el Lema 4 exacto en lugar de `(F)`.

Programa: `recta_fija.py`. Toma `σ = (r_1; resto decreciente)` y busca `ω` por búsqueda local: mueve un lugar por vez y cuenta cortes sin pareja. Cada pila hallada pasa el verificador de otra IA.

### 6.12 bis. Lema NI: `(F)` solo hace falta junto a las clases con exceso

Sea `B^R_s(q)` el peso de las fichas de la etapa `s` a la derecha del borde `q`. Sea `Tot_s` el peso de todas las fichas de la etapa `s`. Vale `Tot_{s+1} = Tot_s − a(r_{s+1})`.

**Lema NI.** Sea una pila de recta fija `(σ, ω)`, con pesos cualesquiera. Suponé que, para cada `s < k` y cada clase `X` de la etapa `s` con `a(X) ≥ a(r_{s+1}) + 2`, en el lugar `u`, vale
$$B_{s+1}(q_u) \le B_s(q_u) \qquad\text{y}\qquad B^R_{s+1}(q_u^+) \le B^R_s(q_u^+).$$
Entonces la pila es anidada. En palabras: el peso de las fichas a la izquierda de `u` no crece, y el de las fichas a la derecha de `u` tampoco.

*Prueba.* Sea `δ = a(r_{s+1})`. Suponé que un corte `f_{s+1}(q')` cae en el núcleo de `X`: `f_s(q_u) < f_{s+1}(q') < f_s(q_u) + a(X) − δ`.
- Si `q'` está a la izquierda de `u`: `λ` y `B_{s+1}` crecen con el borde. Entonces `f_{s+1}(q') ≤ λ(q_u) + B_{s+1}(q_u) ≤ λ(q_u) + B_s(q_u) = f_s(q_u)`. Contradice la primera desigualdad.
- Si `q'` está a la derecha de `u`: `f_{s+1}(q') = λ(q') + Tot_s − δ − B^R_{s+1}(q')`. Como `λ(q') ≥ λ(q_u^+)` y `B^R_{s+1}(q') ≤ B^R_{s+1}(q_u^+) ≤ B^R_s(q_u^+)`:
  `f_{s+1}(q') ≥ λ(q_u^+) + Tot_s − B^R_s(q_u^+) − δ = f_s(q_u^+) − δ = f_s(q_u) + a(X) − δ`. Contradice la segunda.
Por el criterio exacto, la pila es anidada. ∎

Lecturas.
- `(F)` en todos los bordes implica (NI). (NI) pide las mismas desigualdades solo en los dos bordes de cada clase con exceso `≥ 2`.
- Una clase suelta `\{u\}` con `a(u) ≥ δ + 2` también cuenta. Con `L` pesado todas las clases tienen exceso y (NI) es casi `(F)`. Con `L` liviano hay pocas.
- (NI) no es necesaria. Con fichas empatadas falla y la pila igual vale (Teorema γ).

**Control.** `lema_ni.py`: `15.000` pares (instancia, `ω` al azar), con `k = 4, 5, 6` y cuatro regímenes de pesos. (NI) nunca valió sin el Lema 4, y `(F)` nunca valió sin (NI).
Frecuencias con `ω` al azar: el Lema 4 exacto valió en `5.155`; (NI) en `1.934`; `(F)` en `219`.

### 6.13 Teorema γ: pesos de `R` sin diferencias chicas

Sea `γ(R)` la menor diferencia positiva entre los pesos de dos subconjuntos de `R`: `γ(R) = mín \{ a(A) − a(B) : A, B ⊆ R, a(A) > a(B) \}`.

**Teorema γ.** Sea `N = L ∪ R` con `R` en posición general y `γ(R) ≥ a(L)`. Tomá cualquier `r_1` y ordená el resto con `a(r_2) ≥ … ≥ a(r_k)`.
Entonces la pila de recta fija de `(σ, ω)` es una pila `(P1)` anidada en 1 eje, para **todo** orden `ω`.
Vale con cualquier patrón de fusiones, con posiciones ausentes y con cualquier reparto del peso dentro de `L`.

Casos: todos los puntos de `R` con el mismo peso `w ≥ a(L)`; pesos de `R` múltiplos de un `m ≥ a(L)`; pesos como `m · 2^i` con `m ≥ a(L)`.
No alcanza con que las sumas no coincidan: dos sumas distintas tienen que diferir en al menos `a(L)`. Con pesos `100` y `101` vale `γ = 1`.
La hipótesis es justa. El revisor dio un ejemplo con `a(L) = γ(R) + 1` donde un orden `ω` falla: cuatro puntos de `R` de peso 4 y `L` con pesos `1, 2, 2` (§9).

*Prueba.* Con `A = \{r\}` y `B = ∅` sale `a(r) ≥ a(L)` para todo `r ∈ R`. Fijá `s < k` y `δ = a(r_{s+1})`. Toda ficha viva pesa a lo sumo `δ`.
Una clase suelta pesa a lo sumo `a(L) ≤ δ`: no tiene núcleo. Una ficha en un lugar virtual pesa a lo sumo `δ`: tampoco.
Sea `X` la clase de la ficha `r_t` en el punto `u`, con `α = a(u)`. Sean `q_u` y `q_u^+` los bordes izquierdo y derecho de `u`.
Suponé que `f_{s+1}(q')` cae en el núcleo de `X`: `f_s(q_u) < f_{s+1}(q') < f_s(q_u) + a(r_t) + α − δ`.
Sean `T` las fichas de la etapa `s` a la izquierda de `q_u` y `T'` las de la etapa `s + 1` a la izquierda de `q'`. Restando `λ(q')` y `a(T)`:
$$λ(q_u) − λ(q') \;<\; a(T') − a(T) \;<\; λ(q_u) − λ(q') + a(r_t) + α − δ.$$
- Si `q'` está a la izquierda de `u`: vale `λ(q') ≤ λ(q_u)` y `λ(q_u) + α ≤ a(L)`. Como `a(r_t) ≤ δ`, queda `0 < a(T') − a(T) < a(L)`. Contradice `γ(R) ≥ a(L)`.
- Si `q'` está a la derecha de `u`: vale `λ(q') ≥ λ(q_u) + α`. Sumá `δ − a(r_t)` a los tres términos. Como `r_{s+1} ∉ T'` y `r_t ∉ T`, el término del medio es `a(T' ∪ \{r_{s+1}\}) − a(T ∪ \{r_t\})`.
  El extremo de arriba es `λ(q_u) + α − λ(q') ≤ 0`. El de abajo es `λ(q_u) − λ(q') + δ − a(r_t) ≥ −a(L)`.
  Entonces `0 < a(T ∪ \{r_t\}) − a(T' ∪ \{r_{s+1}\}) < a(L)`. Contradice la hipótesis.
No hay más casos: un borde no cae dentro de un lugar. Por el criterio exacto, la pila es anidada. ∎

**Control.** `teorema_gamma.py`: `3.800` instancias con `k = 5, 6, 7`, fusiones al azar, `ω` al azar y `r_1` al azar. El Lema 4 vale en las `3.800`. `420` ideales completos, `0` fallas.
Control negativo, con `m < a(L)`: el orden al azar falla en `21` de `1.000`. Es un control débil: fuera de la hipótesis, un orden al azar igual sirve casi siempre.

Alcance. La hipótesis pide que cada punto de `R` pese al menos tanto como toda la recta `L`. Es un régimen chico.
Lo que aporta: es el primer resultado con pesos de `R` **empatados** y patrón de fusiones cualquiera. Y dice dónde está la dificultad: en diferencias entre sumas de pesos de `R` menores que `a(L)`.

### 6.14 Recta fija: sondeos y censo de familias

Todas las corridas usan `recta_fija.py`. El verificador es el de otra IA: Lema 4 en cada transición y, con masa chica, el ideal `Γ` completo.

- **Las 21 instancias de `pendientes_cwr.jsonl`**: las 21 tienen pila de recta fija. Tiempo total: 1 segundo.
- **Las 11 instancias que `caza_gp.log` cortó por tope**, con las 5 que quedaron sin decidir: las 11 tienen pila de recta fija. La búsqueda de contraejemplos de otra IA queda así: `4.500` instancias, `4.500` con certificado.
- **La instancia de §6.10**: pila de recta fija con `σ = (29, 23, 12, 1, 1)`.
- **Régimen `L` liviano** (pesos de `L` en `1..G`, pesos de `R` en `G..`; `recta_fija.py azar`): `2.000` instancias con `k = 5, 6, 7, 8`. Las `2.000` tienen pila de recta fija.

Cuántos órdenes sirven. Con `σ` decreciente y `ω` al azar, la fracción de órdenes que da pila fue `0,74` (`k = 5`), `0,55` (`k = 6`) y `0,25` (`k = 7`, pesos de `R` en `10..14`).
Reglas simples para `ω`. Probé diez. La mejor: ordenar los lugares por la **última etapa en que llevan ficha**, con `r_1` libre. Sirve en `97` a `100` de cada 100 con `L` liviano, y falla más con `k = 8`. Ninguna regla simple sirvió siempre.
La búsqueda local sí halló `ω` siempre que `L` es liviano. No tengo regla ni prueba.

**Conjetura RLω.** Sea `N = L ∪ R` con `R` en posición general. Si todo punto de `L` pesa a lo sumo lo que pesa cada punto de `R`, hay una pila de recta fija. Implica la Conjetura RL.

**Censo de familias.** `censo_familias.py`, registro `censo_familias.log`. Para cada instancia prueba la recta fija (OM), CW y CWR. Solo si las tres fallan llama al buscador exhaustivo.

| `k` | Pesos de `R` | Pesos de `L` | Instancias | Con recta fija | Con CW o CWR | Solo recta fija | Solo CW o CWR | Sin ninguna |
|---|---|---|---|---|---|---|---|---|
| 5 | `1..20` | `2..4`, unitario con prob. 0,40 | 300 | 300 | 292 | 8 | 0 | 0 |
| 5 | `1..30` | `2..4`, unitario con prob. 0,40 | 300 | 300 | 287 | 13 | 0 | 0 |
| 5 | `1..9` | `2..9`, unitario con prob. 0,40 | 300 | 300 | 300 | 0 | 0 | 0 |
| 5 | `1..20` | `2..20`, unitario con prob. 0,30 | 300 | 298 | 300 | 0 | 2 | 0 |
| 5 | `5..9` | `1..9` | 300 | 300 | 299 | 1 | 0 | 0 |
| 6 | `1..20` | `2..4`, unitario con prob. 0,40 | 300 | 300 | 229 | 71 | 0 | 0 |
| 6 | `1..9` | `2..9`, unitario con prob. 0,40 | 300 | 300 | 299 | 1 | 0 | 0 |
| 6 | `5..9` | `1..9` | 300 | 300 | 287 | 13 | 0 | 0 |
| 6 | `1..20` | `2..20`, unitario con prob. 0,30 | 300 | 299 | 295 | 5 | 1 | 0 |
| 7 | `1..12` | `2..6`, unitario con prob. 0,40 | 200 | 200 | 138 | 62 | 0 | 0 |
| 7 | `4..9` | `1..9`, unitario con prob. 0,20 | 200 | 200 | 176 | 24 | 0 | 0 |
| 4 | `1..20` | `1..20`, unitario con prob. 0,20 | 300 | 297 | 300 | 0 | 3 | 0 |

Total: `3.400` instancias. `3.394` tienen pila de recta fija. Las otras `6` tienen certificado CW. **Ninguna** necesitó el buscador exhaustivo.
La columna "Con CW o CWR" tiene un tope de 4 segundos por instancia: cortó `187` búsquedas, casi todas con `k = 6` y `k = 7`. Ahí el número real puede ser mayor.
`1.051` certificados en 3 ejes se armaron como ideales completos: `0` fallas. Las pilas de recta fija pasan todas el Lema 4 del verificador de otra IA.
Lectura: la recta fija sirve mucho más allá de `L` liviano. Falla solo con puntos de `L` pesados y separados, que es justo donde sirve CW.

**Con ternas colineales en `R`.** `recta_fija_pg23.py`: subconfiguraciones al azar de `PG(2,3)`, con `L` de 2 a 4 puntos y `R` de 4 a 9 puntos. Los lugares son los 4 puntos de la recta; una clase puede llevar varias fichas.
En `1.350` instancias con `σ = (r_1; resto decreciente)`: `1.349` tienen pila `(P1)` con órdenes de clases libres, por búsqueda completa de órdenes. `1.094` tienen además pila de recta fija.
Con `|R| ≤ 5` la recta fija alcanzó en `360` de `361`. Con `|R| = 9` alcanzó en `180` de `355`: cuatro lugares son pocos.
Con `|R| = 9`, que son los 9 puntos de `PG(2,3)` fuera de la recta, `354` de `355` tienen pila `(P1)`. La que falta se probó solo con `σ` decreciente.
Es evidencia para la Conjetura A literal con ternas colineales. No es prueba, y los pesos son chicos (de 1 a 9).

### 6.15 Teorema SEP: pesos separados, para todo matroide de rango 3

Este teorema no usa la recta `L` ni la posición general.

**Teorema SEP.** Sea `N` un matroide simple de rango 3 con pesos `a`. Sea `p_1, …, p_n` un orden de sus puntos, `N_s = \{p_s, …, p_n\}` y `m` el primer índice con `N_m ∖ p_m` colineal.
Suponé, para cada `s < m` y cada recta `ℓ` por `p_s` que no pasa por `p_{s+1}`:
$$a(ℓ ∩ N_{s+2}) \;\le\; a(p_{s+1}) + 1. \qquad \text{(SEP)}$$
Entonces `(N, a)` tiene una pila anidada en 1 eje que borra `p_1, …, p_m` en ese orden. Vale la Conjetura A literal para `(N, a)`.

Construcción. En la etapa `s < m`, la **clase que muere** es `D_s`, la de `p_{s+1}`. Su **resto** es `Y_s = D_s ∖ p_{s+1}`. Si no es vacío, `Y_s` es una clase de la etapa `s + 1`.
Regla: en la etapa `s < m` va última `D_s`. Excepción: si `Y_{s−1}` es una clase de la etapa `s` distinta de `D_s` y más pesada que `D_s`, va última `Y_{s−1}`.
En la etapa `m` va última `Y_{m−1}`, si no es vacío. El resto de las clases, en cualquier orden.

*Prueba.* Fijá `s < m` y `δ = a(p_{s+1})`. Por (SEP), toda clase de la etapa `s` distinta de `D_s` pesa a lo sumo `δ + 1`: no tiene núcleo.
- Si la última clase de la etapa `s` es `Y_{s−1} ≠ D_s`: entonces `a(D_s) < a(Y_{s−1}) ≤ δ + 1`. Como `a(D_s) ≥ δ`, vale `a(D_s) = δ`. Ninguna clase tiene núcleo y la transición vale.
- Si la última es `D_s` e `Y_s` es vacío: `a(D_s) = δ` y tampoco hay núcleos.
- Si la última es `D_s` e `Y_s` no es vacío: `der(D_s) = 0` y el núcleo de `D_s` son los enteros mayores que `izq(D_s)`.
  Alcanza con que la última clase `X'` de la etapa `s + 1` pese al menos `a(Y_s)`. Entonces todo corte propio de la etapa `s + 1` es `≤ M_{s+1} − a(X') ≤ M_s − δ − a(Y_s) = izq(D_s)`.
  Si `s + 1 = m`: la regla pone última a `Y_{m−1}`. Es una clase de la etapa `m`, porque sus puntos están en una recta por `p_m`.
  Si `s + 1 < m` y `p_{s+2} ∈ Y_s`: entonces `D_{s+1} = Y_s`, va última y pesa `a(Y_s)`.
  Si `s + 1 < m` y `p_{s+2} ∉ Y_s`: `Y_s` es una clase de la etapa `s + 1` distinta de `D_{s+1}`. La regla pone última a la más pesada de las dos. Pesa al menos `a(Y_s)`.
El Lema de núcleos da el Lema 4 en cada transición. ∎

Notas.
- El orden natural es por peso decreciente desde `p_2`. El peso de `p_1` no aparece. La prueba no usa que el orden sea decreciente: solo usa (SEP).
- Caso superincreciente: si `a(p_{s+1}) ≥ a(N_{s+2}) − 1` para todo `s`, vale (SEP). Vale para todo matroide simple de rango 3, también para `PG(2,3)`.
- Caso unitario: con todos los pesos 1 y todas las rectas de a lo sumo 3 puntos, (SEP) vale con cualquier orden.
- **Qué no es nuevo.** Ya había dos teoremas de pesos separados. No los tuve en cuenta al escribir la primera versión de esta sección.
  El Teorema 3 de `RESULTADO.md` (raíz del repositorio) pide `a(p_i) ≥ a(p_{i+2}) + … + a(p_m)` y vale para toda matroide. En el caso superincreciente es más fuerte que SEP: mira dos lugares atrás.
  El Corolario B2 del 28 de noviembre (`avances-2026-11-28/rectas-de-tres/RESULTADO.md`) pide `b(i+2) + b(i+3) ≤ b(i) + 1` con rectas de a lo sumo 3 puntos. Ahí también es más fuerte que SEP.
  Lo que agrega SEP: la hipótesis es por recta, no por suma total, y admite rectas de 4 o más puntos. Ni el Teorema 3 ni SEP contiene al otro.
- Con `N = L ∪ R`, `R` en posición general y el orden "primero `R`, decreciente": (SEP) es la hipótesis (H) del Teorema RS1 de otra IA, sin su condición (C). RS1 admite además un punto pesado de `L` al principio; SEP no. Ninguno contiene al otro. SEP sí contiene al Teorema RS.
- La excepción de la regla hace falta. Sin ella, el revisor halló `559` fallas en `2.997` instancias.
- La pila borra puntos en el orden dado. Si borra puntos de `L`, no es `(P1)`.

**Control.** `pesos_separados.py`: subconjuntos al azar de `PG(2,3)` con 5 a 9 puntos; tienen rectas de 3 y de 4 puntos. Pesos generados para cumplir (SEP) con holgura 0, 1 o 2.
`3.000` instancias: el Lema 4 vale en las `3.000`. `2.881` ideales completos, `0` fallas. Control negativo: con (SEP) violada, la misma regla falla en `139` de `295`.

### 6.16 Lectura del 5 de diciembre

- Hay tres familias baratas de certificados: recta fija (1 eje), CW y CWR (3 ejes). Ninguna usa el buscador exhaustivo.
- La recta fija reemplaza al buscador exhaustivo de pilas `(P1)` en todos los casos probados. Tarda milésimas de segundo.
- Para probar la Conjetura GP faltan dos existencias: un orden `ω` cuando `L` es liviano (Conjetura RLω), y cadenas CW o CWR cuando `L` es pesado. Y falta unir los dos regímenes.
- El criterio exacto y el Teorema γ dicen cuál es el único obstáculo para la recta fija: diferencias entre sumas de pesos de fichas más chicas que `a(L)`.
- El Teorema SEP vale para todo matroide de rango 3 y cubre un régimen de pesos separados. Es una variante de dos resultados previos, el Teorema 3 y el Corolario B2; ver las notas de §6.15.

---

## 7. Ideas sin verificar

Nada de esta sección está probado ni controlado. Sirve como punto de partida.

**Lema de mezcla (conjetura de trabajo).** Sean dos filas de fichas con el mismo primer punto `o`: `(σ_A, ω_A)` sobre `\{o\} ∪ A` y `(σ_B, ω_B)` sobre `\{o\} ∪ B`.
Las rectas entre `A` y `B` son privadas. `σ^*` mezcla los dos órdenes por peso.
Orden mezclado `ω^*`: primero `ω_B`, después `ω_A`. Cada posición cruzada `pos(x, y)` con `x` más pesado va pegada al ancla de la ficha `y` en su propia fila:
- si `y ∈ B`, justo **después** del ancla, y las etapas posteriores más a la derecha;
- si `y ∈ A`, justo **antes** del ancla, y las etapas posteriores más a la izquierda.
Cuenta hecha a mano, una vez: `(ω^*, σ^*)` cumple `(F)` si las dos filas cumplen `(F)`, la fila `A` cumple `(NA)` en los huecos partidos por puntos de `B`, y la fila `B` cumple una condición dual:
`(ND)`: `D_s(S ∪ \{u\}) ≥ a(r_t)`, con `u` el ancla de la ficha `t` en el hueco `s` y `S` las posiciones anteriores.
`(NA)` y `(ND)` solo son condiciones reales en una fusión donde una ficha sale del punto en la misma transición en que otra llega.
Si vale, unifica el Lema de absorción, el Lema INS y el Teorema NUC. No recupera todo el Teorema D.

**Ideas del 5 de diciembre sobre la recta fija.** Ninguna está probada ni controlada por separado.
- *Evento malo con flujos.* Para la clase de la ficha `r_t` en el lugar `u`, con exceso `e`, un borde `q'` a un lado de `u` es malo si y solo si esta resta cae en el intervalo abierto `(μ, μ + e)`:
  peso de las fichas de la etapa `s + 1` más allá de `q'`, menos peso de las fichas de la etapa `s` más allá de `u`. "Más allá" es del lado opuesto a `u`. `μ` es el peso de `L` estrictamente entre `q'` y `u`. Sale de la cuenta del Teorema γ.
- *Casi empates.* Lo que rompe una pila es un intercambio de dos fichas de peso distinto a través de una clase con exceso, cuando la diferencia es positiva y menor que el exceso. El signo depende del lado. Un intercambio de fichas iguales no rompe nada.
- *Cebolla.* Agregar arena en un extremo de `ω` no rompe ninguna transición ya válida: los bordes nuevos no tienen fichas del lado de afuera. Entonces `ω` se puede armar de atrás hacia adelante. Los lugares cuyo último uso es la etapa `s` van afuera de los de uso posterior, a la izquierda o a la derecha. No sé elegir el lado ni el orden interno en general.
- *Mismo orden con arena móvil.* Fichas en orden de borrado, la que muere primero, y arena repartida entre las fichas (no es recta fija). La masa de `L` hasta cada ficha no debe decrecer. El mínimo sale de una recursión max-plus: `E_s(i) = máx(E_{s−1}(i), E_s(i−1) + a(pos(s, i)))`.
  Es factible si toda escalera de lugares `pos(s_j, j)`, con `s_j` no decreciente en `j`, pesa a lo sumo `a(L)`. Vale si ningún punto de `L` se repite en una escalera. Eso pasa cuando las dos rectas de cada fusión están anidadas respecto de `σ`.
- *Familia CWω.* El Teorema CW′ de otra IA admite cualquier pila `(P1)` como base. Entonces se puede pelar los puntos pesados de `L` y usar una pila de recta fija para el resto. Contiene a CW y a la recta fija. No programé la familia unida.
- *Dicotomía que faltaría probar.* Si ningún `ω` sirve, hay certificado CW. El Lema N da un extremo: con `L` separado por más de `a(R)`, recta fija equivale a `(F)`.

**Puntos libres en 3 ejes.** Un punto libre de `L` tiene rayos sueltos. Su orden puede refinar el de cualquier otro punto de `L`.
Entonces se podría pelar siempre primero, por el eje `z` o por el eje `x`, con cualquier peso. No lo escribí.

**Arreglos tropicales numéricos.** El Teorema A de `avances-2026-11-29/arreglos` da un ideal puro para todo arreglo.
Para certificar `(N, a)` alcanza con que coincidan los numeradores, no los soportes. Se podrían usar `n = a(N)` rectas de peso 1, con las copias de un punto en ápices distintos.
Es la "Ruta 3" de `TRASPASO.md` §3. No la probé.

---

## 8. Cómo correr

```
python3 w2fichas.py gp5_4 0          # sin pelar: reproduce la tabla de H4R
python3 w2fichas.py gp5_4,gp5_5 2    # hasta dos pelados; unos minutos por clase
python3 recta_pesada.py 1 600        # control del Teorema RP
python3 dos_finales.py gp5_4,gp5_5   # variante dos finales; segundos
python3 dos_pesados_en_L.py 1 1500   # control del Teorema H2
python3 recta_liviana.py lu 1 800     # control del Teorema LU
python3 tres_ejes_hx.py 1 600         # control del Teorema HX (3 ejes); agregar 'negativo' para el control negativo
python3 tres_intermedios.py 5 400 30 4 10   # tres puntos pesados: un pelado sobre H2, RP o pila (P1)
python3 cadenas_w.py 2 400 9 9 3      # familia CW con 3 a 7 puntos pesados en L
python3 sondeo_general.py 1 300 6 5 6 4   # Conjetura GP en configuraciones generales con k = 6
python3 dos_escalas_instancia.py      # certificado de dos escalas para la instancia de 6.10; arma un ideal de masa 85
python3 decidir_instancia.py 14400    # corrida larga: ¿esa instancia tiene pila (P1)? Usar la cola
python3 cadenas_wr.py 6 300 5 20 4 6  # familia CWR (dos escalas) en el régimen difícil
python3 pendientes_cwr.py 11 400 5 30 4 8   # agrega a pendientes_cwr.jsonl las instancias sin CW ni CWR
python3 recta_liviana.py sondeo 7 400 3   # sondeo de la Conjetura RL
python3 prueba_necesidad.py 1 25 9   # 55 minutos; usa la cola de la Mac
python3 recta_fija.py pendientes      # pilas de recta fija para las 21 instancias de pendientes_cwr.jsonl; 1 segundo
python3 recta_fija.py caza            # idem para las instancias que caza_gp.log corto por tope
python3 recta_fija.py azar 12 300 6 20 4   # regimen "L liviano" con k = 6
python3 teorema_gamma.py 1 1500 5     # control del Teorema gamma; agregar 'negativo' para el control negativo
python3 lema_ni.py 1 4000 5 9 9       # control del Lema NI
python3 pesos_separados.py 1 1500     # control del Teorema SEP en subconjuntos de PG(2,3); agregar 'negativo'
python3 recta_fija_pg23.py 1 400 1 3 1 3   # recta fija y pilas (P1) con ternas colineales en R
sh correr_censo.sh > censo_familias.log    # censo de las tres familias; 25 minutos; usar la cola
```

## 9. Revisión y control independiente

**Revisión adversarial (4 de diciembre).** Informe: [`revision_N_RP_G2.md`](revision_N_RP_G2.md), de otra IA (Claude Opus 5.5). Ningún humano la revisó.
- Lema N: correcto. Dos huecos de redacción en el Paso 1 y una frase de alcance exagerado. Corregidos en esta versión.
- Teorema RP: correcto en todas las transiciones. Sin contraejemplo. Tres imprecisiones, corregidas. "El más liviano primero" sobraba.
- Controles propios del revisor, con código escrito desde el texto:
  - Lema N: `2.484` pares (instancia, `σ`) con pesos separados, por fuerza bruta. `(P1)` y `(F)` coinciden en todos. Sin (N2), `173` de `1.098` no coinciden.
  - Teorema RP: `7.000` pilas con `3 ≤ k ≤ 7`, fusiones de 2 o más rectas y fantasmas. `0` fallas. Control negativo: `678` de `2.000` fallan.
- El revisor no miró §2.3, §2.4, §4, §5 ni las ideas de §7. Tampoco los programas del autor. La sección 6 es posterior a esa revisión.
- Dato del revisor: con `a(u_i) = a(R) − a(j_1) − 1` tampoco halló fallas. La hipótesis de RP no es justa.

**Segunda revisión (4 de diciembre, tarde): sección 6.** Mismo revisor, mismo archivo, sección final.
- Lema LD, Teorema H2, Teorema LU, Teorema RS y Lema de lados: correctos. Sin errores matemáticos ni contraejemplos.
- Hueco hallado: el Lema LD estaba enunciado para todas las clases y se usaba clase por clase. Ya está enunciado por clase.
- Cuatro imprecisiones, corregidas: el caso `u = 0` de RS, la lectura "equivale a `(F)`" (pide `H = L` y (N1)), y dos frases sobre qué pide el Lema de lados.
- Controles del revisor, con código propio: H2 `3.000` pilas, LU `2.000`, RS `2.000` en el borde. `0` fallas. Sus controles negativos fallan: `1.310` de `1.500`, `911` de `1.000` y `216` de `2.000`.
- "El número dos es justo": confirmado por fuerza bruta en las 6 asignaciones de pesos `5, 19, 12` a los tres puntos de fusión.
- No revisó §6.6, §6.6 bis ni §6.7 (Teorema HX), que son posteriores.

**Tercera revisión (4 de diciembre, noche): §6.6 bis, §6.7 y §6.8.** Mismo revisor, mismo archivo, sección final.
- Teorema HX y Teorema CW: correctos. Ejes, paredes de `Γ''`, masas y orientación de las escaleras cierran. Valen las hipótesis de W1 en toda la cadena.
- Lema de saltos: correcto, también en los bordes. §6.6 bis: equivalente a la hipótesis de H2 con `k ≥ 2`.
- **Error hallado en el Teorema HX′.** `ρ` estaba definido solo con los pares de `R` cuya recta corta a `L`. Un punto de `R` es un rayo suelto de `u` si su recta con `u` no tiene otro punto de `R`, y puede pesar más.
  Ejemplo del revisor: `a(r) = (1, 1, 8)`, solo la recta `r_0 r_1` corta a `L`, y cuatro puntos de `L` de peso 2. La definición vieja daba `ρ = 2`, pero `ρ(u) = 8`. Con órdenes de rayos permitidos fallaba (C1) y el `Γ` armado no era ideal de orden.
  El enunciado no quedó refutado: en 400 instancias así la búsqueda siempre halló algún certificado. Pero la prueba no valía. Corregido: `ρ` incluye el mayor peso de un punto de `R`.
- Cinco imprecisiones, corregidas: la clase de `L` va última; el umbral de `V` es `máx(2, a(R))`; `k ≥ 2` en §6.6 bis; extremos y cadenas disjuntos; "si" en lugar de "si y solo si" en (C2) y (C3).
- Controles del revisor, con código propio: CW `1.000` certificados; HX′ en el borde con `ρ` corregido `800`; `R` unitario `800`. `0` fallas. Control negativo: `132` de `132` fallan con una sola condición falsa.
- No revisó §6.9, ni la prueba del Teorema W1, ni el Teorema 1′.

**Cuarta revisión (4 de diciembre, noche): `gp_ag_INFORME.md`, Teoremas RS1 y CW′.** Mismo revisor, mismo archivo, sección final.
- RS1 y CW′: correctos. Sin contraejemplos. El Hecho P vale con fusiones de 3 rectas. Los casos A y B son compatibles entre etapas.
- **Error en una lectura de RS1, no en el teorema.** La hipótesis (C) es casi redundante: por (H), ya vale `a(u_s) ≤ a(r_{s+2}) + 1`. (C) solo agrega algo si la recta `r_{s+1} r_{s+2}` es fantasma. Es falso que `u_s` pueda pesar hasta `a(D_{s+1})`.
- Hueco en CW′: hay que pedir que queden al menos dos puntos de `L` en `N''`. Si no, `a(R)` deja de ser corte.
- Controles del revisor: RS1 `1.500` pilas en el borde, `896` con `Γ` completo, `0` fallas. CW′ con base RS1: `400` ideales en 3 ejes, `0` fallas. Controles negativos: `500` de `500` y `319` de `500`.
- El informe del otro agente queda con una nota al principio que lista estas correcciones. No lo reescribí.

**Quinta revisión (5 de diciembre): §6.11, §6.12, §6.12 bis, §6.13 y §6.15.** Informe: [`revision_s6b_INFORME.md`](revision_s6b_INFORME.md), de otra IA (Claude Opus 5.5), en una sesión nueva. Ningún humano la revisó.
- Lema de núcleos: correcto. Control exhaustivo hasta masa 11 y todo `δ`: `2.794.155` pares de composiciones, `0` desacuerdos.
- Criterio exacto de la recta fija: correcto. Dos imprecisiones de notación, corregidas: faltaban los bordes de los extremos, y "los cortes son los valores `f_s(q)`" incluía `0`, la masa total y valores repetidos.
- Lema NI: correcto. `20.000` pares: (NI) nunca sin el Lema 4, `(F)` nunca sin (NI). Confirmó que (NI) no es necesaria: falla en `206` de `452` pares bajo la hipótesis de γ, con la pila válida.
- Teorema γ: correcto. Alcanza con `γ(R) ≥ a(L)`. `2.000` instancias, `1.470` de ellas en el borde `γ = a(L)`: `324.953` pilas y `1.619` ideales completos, `0` fallas.
  **La hipótesis es justa**: con `a(L) = γ + 1` halló `324` pilas que fallan, en `27` de `666` instancias. Una frase de "Casos" era imprecisa; corregida.
- Teorema SEP: correcto. La prueba no usa orden decreciente ni el tamaño de las rectas. `4.997` instancias en subconjuntos de `PG(2,2)`, `PG(2,3)` y `PG(2,5)` y en configuraciones `L ∪ R`, con órdenes al azar; (SEP) en igualdad en `4.791`. `0` fallas; `2.230` ideales completos.
  Control negativo con (SEP) violada por 1: `648` fallas en `4.701`. Sin la excepción de la regla: `559` fallas en `2.997`.
- Notas de §6.15: correctas. Caso superincreciente: `1.665` instancias. Caso unitario con rectas de a lo sumo 3 puntos: los `64.200` órdenes de 34 geometrías. La relación con RS1 estaba dicha de menos; corregida.
- El revisor escribió sus programas desde el texto, sin leer los del autor. Están en esta carpeta con el prefijo `revision_s6b_`.
- No revisó §6.14, §6.16, el paso de pila a Conjetura A, el Lema de cobertura ni el código del verificador de otra IA, que usó como verificador final.

**Control independiente por cómputo (4 de diciembre).** Programa `control_N_RP.py` y registro `control_N_RP.log`, de otra IA (Claude Sonnet), escritos desde las definiciones sin leer los programas del autor.
- §2.3: las tres instancias listadas no tienen pila `(P1)`, por búsqueda exhaustiva propia. La instancia de §2.4 sí tiene.
- Control de ese buscador: 30 instancias con pesos chicos, 30 con pila, 30 ideales `Γ` completos correctos.
- Teorema RP: `1.800` pilas con `k = 4, 5, 6` y fusiones al azar. `0` fallas del Lema 4. `1.197` ideales completos correctos. Control negativo: fallan `394` de `500`.
- La sesión de esa IA se cortó por un error de red después de terminar la corrida. El registro está completo; no dejó informe escrito.
