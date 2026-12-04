# Modelo de fichas: Conjetura A literal para `N = L ∪ R` con `R` en posición general y pocas fusiones

Fecha: 2 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/herramientas/`. Continúa `RESULTADO_3.md` (`H3R`).
Referencias: `RESULTADO.md` de la raíz (Lema 4 y Teorema 1′), `RESULTADO_2.md` (`H2R`, Teoremas E1 a E4 y L4).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| COB | **Lema de cobertura**: forma equivalente del Lema 4 con masas a izquierda y a derecha | **Probado sin computadora** |
| FIC | **Lema de fichas**: criterio `(F)` para pilas `(P1)` de mismo orden. No depende de los pesos de `L` | **Probado sin computadora** |
| CAM | **Lema de cámara**: una fila vale en toda su cámara si y solo si pasan las sumas prefijas | **Probado sin computadora** |
| T | **Teorema T**: `R` en posición general y sin fusiones. Vale para todo `|R|`, todo `|L|` y todo peso | **Probado sin computadora** |
| ABS | **Lema de absorción**: agregar un punto liviano de `R` con rectas privadas conserva `(F)` | **Probado sin computadora** |
| G4 | **Teorema G4**: `|R| = 4` en posición general con a lo sumo 2 fusiones | **Probado sin computadora** (3 filas, verificadas a mano en §5) |
| G5 | **Teorema G5**: `|R| = 5` en posición general con a lo sumo 2 fusiones | **Probado** (tabla finita de 25 filas; cada fila se verifica a mano con CAM; las reglas de cobertura se prueban en §6) |
| G6 | **Teorema G6**: `|R| = 6` en posición general con a lo sumo 2 fusiones (de 2 o 3 rectas cada una) | **Probado por cómputo simbólico exacto** (certificado `tabla_gp6.json`, 1.336 filas; §6 bis) |
| G7 | **Teorema G7**: `|R| = 7` en posición general con a lo sumo 2 fusiones (de 2 o 3 rectas cada una) | **Probado por cómputo simbólico exacto y z3** (`tabla_gp7.json.gz`, 16.482 filas, más `g7_sub.json` para 4 cámaras; §6 ter) |
| L5 | Resto de `|N ∖ L| = 5`: posición general con 3 a 5 fusiones, `C3a` y `C3b` | **Abierto**. El modelo de fichas cubre solo una parte (§7) |

Lectura corta.
- `H2R` y `H3R` cierran `|N ∖ L| ≤ 4` y el caso `C4` con análisis de casos sobre los pesos de `L`.
- Acá cambia el punto de vista. Cada punto de `R` que sigue vivo es una **ficha** apoyada en un punto de `L`.
- En cada etapa las fichas se mueven hacia el lugar de la ficha que muere.
- El criterio `(F)` solo usa los pesos de `R`. Una solución vale para todo peso de `L` y todo tamaño de `L`.
- El único obstáculo es la **fusión**: un punto de `L` sobre dos rectas de `R`.
- Sin fusiones, el Teorema T da una pila explícita para todo `|R|`.
- Con a lo sumo 2 fusiones y `|R| ≤ 5`, las tablas de §5 y §6 dan una pila para todo peso.
- Todas las pilas de este texto son pilas en 1 eje con propiedad `(P1)`. Prueban la Conjetura A literal.
- El Teorema L5 completo sigue abierto. La sección 7 dice exactamente qué falta.

---

## 1. Convenciones y Lema de cobertura

Usá las convenciones de `H2R` §1.
Una **composición** es una lista ordenada de clases con pesos positivos.
Para una clase `X` de una composición `π`, `izq(X)` es la masa anterior a `X` y `der(X)` es la masa posterior.
Los cortes de `π` son las sumas prefijas propias.

**Lema de cobertura.** Sean `π` y `π'` dos composiciones de masas `M` y `M' = M − δ`, con `δ ≥ 0`. Son equivalentes:
1. Para todo corte `l'` de `π'` existe un corte `l` de `π` con `l' ≤ l ≤ l' + δ` (Lema 4).
2. Para toda clase `X` de `π` con `a(X) > δ` existe una clase `X'` de `π'` con `izq(X') ≤ izq(X)` y `der(X') ≤ der(X)`.

*Prueba.* Sean `0 = l_0 < l_1 < … < l_d = M` las sumas prefijas de `π`.
La clase `X_r` ocupa `(l_{r−1}, l_r]`.
Llamá **cubierto** a todo real `t` que está en algún `[l_r − δ, l_r]` con `1 ≤ r ≤ d − 1`.

*Paso 1.* Un real `t ∈ (0, M')` no está cubierto si y solo si `t ∈ Z_r := (l_{r−1}, l_r − δ)` para algún `r` con `a(X_r) > δ`.
Tomá `r` mínimo con `l_r ≥ t`. Existe porque `l_d = M > t`.
Por minimalidad, `t > l_{r−1}`.
Si `r ≤ d − 1` y `t` no está cubierto, entonces `t < l_r − δ`.
Si `r = d`, entonces `t < M' = l_d − δ`.
En los dos casos `t ∈ Z_r`, y `Z_r` no vacío da `a(X_r) > δ`.
Recíprocamente, sea `t ∈ Z_r`. Todo corte `l_q` con `q ≥ r` cumple `l_q − δ > t`. Todo corte `l_q` con `q < r` cumple `l_q < t`. Luego `t` no está cubierto.

*Paso 2.* Notá que `Z_r = (izq(X_r), M' − der(X_r))`.
La condición 1 dice que ningún corte de `π'` cae en ningún `Z_r`.
Sean `0 = l'_0 < … < l'_{d'} = M'` las sumas prefijas de `π'`.
Un intervalo abierto `(α, β) ⊆ (0, M')` no contiene cortes de `π'` si y solo si existe `q` con `l'_{q−1} ≤ α` y `l'_q ≥ β`.
Para verlo, tomá `q` mínimo con `l'_q ≥ β`.
Esa `q` da la clase `X'_q` con `izq(X'_q) = l'_{q−1} ≤ izq(X_r)` y `M' − der(X'_q) = l'_q ≥ M' − der(X_r)`. ∎

Lectura: cada clase grande de la etapa `s` necesita una clase de la etapa `s + 1` que la tape por los dos lados.

---

## 2. Lema de fichas

Sea `N` una matroide simple de rango 3 con pesos `a`. Sea `L` una recta de `N` y `R = N ∖ L`.
Fijá un orden `σ = (r_1, …, r_k)` de `R`.
Para `s < t`, `λ_{st}` es la recta de `N` por `r_s` y `r_t`.

**Posiciones.** Una **recta de `R`** es una recta de `N`, distinta de `L`, con al menos dos puntos de `R`.
La posición de una recta de `R` es su punto de `L`, si lo tiene. Si no lo tiene, la posición es la recta misma (**fantasma**).
El conjunto de posiciones es `𝒫 = L ∪ {fantasmas}`.
Un punto de `L` que está sobre dos o más rectas de `R` es una **fusión**.
Un punto de `L` que no está sobre ninguna recta de `R` es **libre**.

**Fichas.** En la etapa `s` se borra `r_s` de `N_s = N ∖ {r_1, …, r_{s−1}}`.
Cada punto vivo `r_t` (`t > s`) es una ficha. Su posición es `pos_s(t) := pos(λ_{st})`.
Las clases de `N_s / r_s` son las rectas por `r_s`, sin `r_s`. Dos clases distintas tienen posiciones distintas.

**Pila de mismo orden.** Fijá un orden total `ω` de `𝒫`. En cada etapa, `π_s` lista las clases según `ω`.
La pila borra todo `R` y deja `L` intacta. Es una pila `(P1)`.

Para un segmento inicial `P` de `(𝒫, ω)` y `1 ≤ s ≤ k − 1`, definí
$$D_s(P) = \sum_{t > s,\ pos_s(t) \in P} a(r_t) \;-\; \sum_{t > s+1,\ pos_{s+1}(t) \in P} a(r_t).$$

**Lema de fichas.** Si para todo `s ∈ {1, …, k − 1}` y todo segmento inicial `P` vale
$$0 \le D_s(P) \le a(r_{s+1}), \tag{F}$$
entonces `(σ, ω)` es una pila anidada en 1 eje de `(N, a)` con propiedad `(P1)`.
La condición `(F)` no contiene pesos de `L`. Tampoco contiene `a(r_1)`.

*Prueba.* Sea `l'` un corte de `π_{s+1}`. Es la masa de las clases de `π_{s+1}` con posición en un segmento inicial `P`.
Vale `l' = a(L ∩ P) + Σ_{t > s+1, pos_{s+1}(t) ∈ P} a(r_t)`.
Sea `l = a(L ∩ P) + Σ_{t > s, pos_s(t) ∈ P} a(r_t)`. Es la masa de las clases de `π_s` con posición en `P`.
Vale `l − l' = D_s(P) ∈ [0, a(r_{s+1})]`.
Falta ver que `l` es un corte de `π_s`.
Vale `l ≥ l' > 0`. Vale `l ≤ l' + a(r_{s+1}) < M_{s+1} + a(r_{s+1}) = M_s`.
Luego `l` es una suma prefija propia de `π_s`. El Lema 4 concluye. ∎

Consecuencias inmediatas.
- Una solución de `(F)` vale para todo peso de `L`.
- Un punto libre de `L` puede ir en cualquier lugar de `ω`. No aparece en `D_s`.
- Una intersección ausente se trata igual que una presente. El fantasma ocupa la misma posición.
- Observación sin prueba formal: si todos los puntos de `L` son muy pesados y genéricos, toda pila `(P1)` es de mismo orden y `(F)` es necesaria. No se usa.

**Lectura con fichas.** Entre las etapas `s` y `s + 1` muere la ficha `r_{s+1}`, en la posición `d_s = pos_s(s + 1)`.
Cada ficha viva salta de `pos_s(t)` a `pos_{s+1}(t)`.
`(F)` dice: por cada corte de `ω`, el flujo neto de fichas va hacia el lado de `d_s` y no supera `a(r_{s+1})`.

---

## 3. Lema de cámara, Teorema T y Lema de absorción

**Lema de cámara.** Sea `c_2 x_2 + … + c_k x_k` una forma lineal. Es `≥ 0` para todo `x_2 ≥ x_3 ≥ … ≥ x_k ≥ 0` si y solo si `c_2 + … + c_j ≥ 0` para todo `j ∈ {2, …, k}`.

*Prueba.* Escribí `x_t = v_t + v_{t+1} + … + v_k` con `v_j ≥ 0`. La forma vale `Σ_j v_j (c_2 + … + c_j)`. ∎

Uso: `D_s(P)` y `a(r_{s+1}) − D_s(P)` son formas con coeficientes en `{−1, 0, 1}` sobre `a(r_2), …, a(r_k)`.
Una pareja `(σ, ω)` cumple `(F)` en toda la cámara `a(r_2) ≥ … ≥ a(r_k)` si y solo si todas esas formas pasan las sumas prefijas.
El peso `a(r_1)` queda libre.

**Posición general.** `R` está en posición general si ninguna terna de `R` es colineal.
Entonces las rectas de `R` son los pares `{r_s, r_t}`. Escribimos `u_{st}` por la posición de `λ_{st}`.
Una fusión es una posición común a dos pares disjuntos: `u_{ij} = u_{kl}`.

**Teorema T (posición general sin fusiones).** Sea `N = L ∪ R` con `R` en posición general y sin fusiones. Vale para todo `|R| = k ≥ 1` y todo `|L| ≥ 2`.
Tomá cualquier `r_1 ∈ R` y ordená el resto con `a(r_2) ≥ a(r_3) ≥ … ≥ a(r_k)`.
Definí el bloque `B_t = (u_{1t}, u_{2t}, …, u_{t−1,t})` y el orden `ω = (B_k, B_{k−1}, …, B_2)`. Los puntos libres van en cualquier lugar.
Entonces `(σ, ω)` cumple `(F)`. Luego `(N, a)` admite una pila anidada en 1 eje con `(P1)` para **todo** vector de pesos.

*Prueba.* Fijá `s` y un segmento inicial `P`.
La ficha `t ≥ s + 2` salta de `u_{st}` a `u_{s+1,t}`. Los dos puntos son vecinos dentro de `B_t`, y `u_{st}` va primero.
La ficha `s + 1` está en `u_{s,s+1}`, el último punto de `B_{s+1}`.
Vale `D_s(P) = a(r_{s+1})[u_{s,s+1} ∈ P] + Σ_{t ≥ s+2} a(r_t)([u_{st} ∈ P] − [u_{s+1,t} ∈ P])`.
Cada término de la suma vale `0` o `a(r_t)`. Luego `D_s(P) ≥ 0`.
El término de `t` vale `a(r_t)` solo si `P` corta entre `u_{st}` y `u_{s+1,t}`, dentro de `B_t`.
Los bloques `B_t` con `t ≥ s + 2` son disjuntos y están antes de `B_{s+1}`.
Luego a lo sumo un término es positivo. Si `u_{s,s+1} ∈ P`, entonces `P` contiene todos esos bloques y ningún término es positivo.
En todos los casos `D_s(P) ≤ máx(a(r_{s+1}), a(r_t)) = a(r_{s+1})`. ∎

**Corolario T.** Sea `N` una matroide simple de rango 3 con una recta `L` tal que:
- toda recta distinta de `L` tiene a lo sumo dos puntos fuera de `L`;
- cada punto de `L` está en a lo sumo una recta de 3 puntos distinta de `L`.

Entonces vale la Conjetura A literal y la conjetura de Stanley para `(N, a)`, con todo peso `a ∈ Z_{≥1}^m`.
No hay cota sobre `|N ∖ L|` ni sobre `|L|`.

**Lema de absorción.** Sea `e ∈ R` tal que ninguna posición de una recta por `e` es una fusión.
Sea `(σ', ω')` una solución de `(F)` para `N ∖ e`, con `σ' = (r_1, …, r_{k−1})` y `a(e) ≤ a(r_s)` para todo `s ≥ 2`.
Quitá de `ω'` las posiciones `b_s := pos(λ_{r_s e})`. Son libres en `N ∖ e`.
Entonces `σ = (r_1, …, r_{k−1}, e)` y `ω = (b_1, b_2, …, b_{k−1}, ω')` cumplen `(F)` para `N`.

*Prueba.* La ficha `e` está en `b_s` durante la etapa `s`.
Sea `s ≤ k − 2`. Si `P` está dentro del bloque inicial, `D_s(P) = a(e)([b_s ∈ P] − [b_{s+1} ∈ P]) ∈ {0, a(e)}`, y `a(e) ≤ a(r_{s+1})`.
Si `P` contiene el bloque inicial, la ficha `e` cuenta en las dos etapas y `D_s(P)` es el valor de `(σ', ω')`.
En la última transición solo queda la ficha `e`, y `D(P) = a(e)[b_{k−1} ∈ P] ∈ [0, a(e)]`. ∎

---

## 4. Cómo leer las tablas

Las tablas usan **índices de `σ`**: el punto `r_i` se escribe `i`. La posición `u_{ij}` se escribe `ij`.
Una fusión se escribe `ij=kl`.
Cada fila da un patrón de fusiones en índices y un orden `ω` de las posiciones.
Cada fila vale en la cámara `a(r_2) ≥ a(r_3) ≥ … ≥ a(r_k)`, con `a(r_1)` libre.

Para verificar una fila a mano:
1. Para cada `s`, anotá `d_s = u_{s,s+1}` y el salto `u_{st} → u_{s+1,t}` de cada ficha `t ≥ s + 2`.
2. Para cada corte de `ω`, sumá las fichas que lo cruzan hacia el lado de `d_s` y restá las que lo cruzan al revés.
3. Comprobá con el Lema de cámara que el resultado está en `[0, a(r_{s+1})]` si `d_s` queda del lado de llegada. Si `d_s` queda del lado de salida, sumale `a(r_{s+1})` antes de comprobar.

El programa `control_resultado4.py` repite esa verificación para todas las filas, de forma simbólica.
El archivo `tablas_fichas.json` contiene las mismas filas en formato de datos.

**Reglas de desempate.** Si hay pesos iguales, fijá primero un orden estricto de `R` que refine los pesos.
Usá ese mismo orden en todas las reglas: "el más pesado", el puesto `ρ` y el orden de `σ`.
Las cámaras son cerradas, así que toda elección de ese orden sirve.

---

## 5. Teorema G4: `|R| = 4` en posición general con a lo sumo 2 fusiones

Sea `R` un cuadrángulo. Tiene tres emparejamientos perfectos. Cada fusión usa las dos aristas de un emparejamiento.

**Teorema G4.** Sea `N = L ∪ R` con `|R| = 4` en posición general y a lo sumo 2 fusiones. Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)` para todo peso `a`.

| Caso | Elección de `r_1` | Patrón en índices | `ω` |
|---|---|---|---|
| 0 fusiones | cualquiera | — | `14 < 24 < 34 < 13 < 23 < 12` |
| 1 fusión, emparejamiento `M` | el compañero en `M` del punto más pesado | `12=34` | `14 < 24 < 12=34 < 23 < 13` |
| 2 fusiones, emparejamiento libre `M_0` | el compañero en `M_0` del punto más pesado | `13=24 ; 14=23` | `12 < 14=23 < 34 < 13=24` |

En los tres casos `σ = (r_1; r_2, r_3, r_4)` con `a(r_2) ≥ a(r_3) ≥ a(r_4)`.

*Prueba.* La fila 1 es el Teorema T.

*Cobertura.* Con 1 fusión, `r_2` es el punto más pesado y `r_1` es su compañero en `M`. Luego `M = {12 | 34}`.
Con 2 fusiones, `M_0 = {12 | 34}` por la misma razón. Los emparejamientos fusionados son `{13 | 24}` y `{14 | 23}`.

*Fila 2.* Sea `p = u_{12} = u_{34}`. El orden es `u_{14} < u_{24} < p < u_{23} < u_{13}`.
- Etapa 1: ficha 2 en `p`, ficha 3 en `u_{13}`, ficha 4 en `u_{14}`. Etapa 2: ficha 3 en `u_{23}`, ficha 4 en `u_{24}`. Etapa 3: ficha 4 en `p`.
- Transición `1 → 2`, muere 2 en `p`. La ficha 4 salta `u_{14} → u_{24}`, a la izquierda de `p`. La ficha 3 salta `u_{13} → u_{23}`, a la derecha de `p`.
  Cada corte lo cruza a lo sumo una ficha, hacia `p`, con masa `≤ a(r_2)`.
- Transición `2 → 3`, muere 3 en `u_{23}`. La ficha 4 salta `u_{24} → p`, hacia `u_{23}`. Su masa es `a(r_4) ≤ a(r_3)`.
- Transición `3 → 4`, muere 4. No hay saltos.

*Fila 3.* Sean `q = u_{14} = u_{23}` y `p = u_{13} = u_{24}`. El orden es `u_{12} < q < u_{34} < p`.
- Etapa 1: ficha 2 en `u_{12}`, ficha 3 en `p`, ficha 4 en `q`. Etapa 2: ficha 3 en `q`, ficha 4 en `p`. Etapa 3: ficha 4 en `u_{34}`.
- Transición `1 → 2`, muere 2 en `u_{12}`. Las fichas 3 y 4 intercambian lugares.
  `P = {u_{12}}`: `D = a(r_2)`.
  `P = {u_{12}, q}` y `P = {u_{12}, q, u_{34}}`: `D = a(r_2) + a(r_4) − a(r_3) ∈ [0, a(r_2)]`, porque `a(r_4) ≤ a(r_3) ≤ a(r_2)`.
- Transición `2 → 3`, muere 3 en `q`. La ficha 4 salta `p → u_{34}`.
  `P = {u_{12}}`: `D = 0`. `P = {u_{12}, q}`: `D = a(r_3)`. `P = {u_{12}, q, u_{34}}`: `D = a(r_3) − a(r_4) ∈ [0, a(r_3)]`.
- Transición `3 → 4`: sin saltos. ∎

**Observación (tipo Fano).** Con 3 fusiones, los tres puntos diagonales del cuadrángulo están en `L`.
Una búsqueda exhaustiva en la grilla de pesos `1..8` da: `(F)` tiene solución si y solo si dos pesos de `R` coinciden.
Con cuatro pesos distintos no hay pila `(P1)` de mismo orden. Ese caso queda cubierto por el Teorema L4 de `H2R` (pelado en 3 ejes).
Es coherente con el hecho (F1) del traspaso: Fano no tiene un certificado válido para todos los pesos.

**Corolario G4.** El Teorema G4 mejora el Teorema L4 en el caso del cuadrángulo con a lo sumo 2 fusiones.
Allí da la Conjetura A literal (1 eje) para todo peso, sin separar puntos pesados y livianos de `L`.

---

## 6. Teorema G5: `|R| = 5` en posición general con a lo sumo 2 fusiones

Con `|R| = 5`, cada fusión usa dos aristas disjuntas de `K_5`. Dos fusiones no comparten aristas.

**Estructura de dos fusiones.** Las 4 aristas forman un grafo donde cada vértice tiene grado `≤ 2` y las aristas alternan de fusión.
- **Clase A**: un 4-ciclo sobre un cuadrángulo `Q`. El quinto punto `e` no está en ninguna recta fusionada. `M_0` es el emparejamiento de `Q` que queda libre (las diagonales del ciclo).
- **Clase B**: un camino `E_1 – n_1 – c – n_2 – E_2`. Las fusiones son `{E_1 n_1 | c n_2}` y `{n_1 c | n_2 E_2}`. El **centro** `c` es el vértice del medio.

No hay otra posibilidad: 4 aristas, grados `≤ 2`, y un ciclo alternado tiene largo par.

**Teorema G5.** Sea `N = L ∪ R` con `|R| = 5` en posición general y a lo sumo 2 fusiones. Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)` para todo peso `a`.

Elección de `r_1`. El resto va en orden `a(r_2) ≥ a(r_3) ≥ a(r_4) ≥ a(r_5)`.
- **0 fusiones**: cualquiera (Teorema T).
- **1 fusión**: `r_1 = e`, el punto que no está en las rectas fusionadas.
- **Clase A**: sea `ρ` el puesto de `e` por peso entre los 5 puntos (`1` es el más pesado).
  - `ρ ≤ 3`: `r_1` es el punto más pesado de `Q`. La prueba separa `ρ ≤ 2` y `ρ = 3`.
  - `ρ = 4`: sea `q_mín` el punto más liviano de `Q`. `r_1` es el más pesado de `Q` que no es compañero de `q_mín` en `M_0`.
  - `ρ = 5`: `r_1` es el compañero en `M_0` del punto más pesado de `Q`.
- **Clase B**: `r_1 = c`, el centro.

**Tabla G5** (25 filas; mismas filas en `tablas_fichas.json`).

| # | Caso | Patrón en índices | `ω` |
|---|---|---|---|
| 1 | 0 fusiones | — | `15 < 25 < 35 < 45 < 14 < 24 < 34 < 13 < 23 < 12` |
| 2 | 1 fusión | `23=45` | `15 < 25 < 35 < 13 < 23=45 < 34 < 14 < 24 < 12` |
| 3 | 1 fusión | `24=35` | `13 < 23 < 34 < 45 < 15 < 25 < 14 < 24=35 < 12` |
| 4 | 1 fusión | `25=34` | `14 < 24 < 35 < 45 < 15 < 25=34 < 13 < 23 < 12` |
| 5 | A, `e = 2` | `13=45 ; 14=35` | `15 < 25 < 14=35 < 24 < 13=45 < 34 < 23 < 12` |
| 6 | A, `e = 2` | `13=45 ; 15=34` | `14 < 24 < 35 < 13=45 < 25 < 15=34 < 23 < 12` |
| 7 | A, `e = 2` | `14=35 ; 15=34` | `13 < 24 < 15=34 < 45 < 25 < 14=35 < 23 < 12` |
| 8 | A, `e = 3` | `12=45 ; 14=25` | `13 < 23 < 34 < 12=45 < 24 < 35 < 15 < 14=25` |
| 9 | A, `e = 3` | `12=45 ; 15=24` | `14 < 25 < 35 < 15=24 < 12=45 < 34 < 23 < 13` |
| 10 | A, `e = 3` | `14=25 ; 15=24` | `13 < 23 < 34 < 45 < 12 < 15=24 < 35 < 14=25` |
| 11 | A, `e = 4` | `12=35 ; 15=23` | `14 < 24 < 12=35 < 45 < 25 < 34 < 15=23 < 13` |
| 12 | A, `e = 4` | `13=25 ; 15=23` | `14 < 24 < 34 < 45 < 12 < 15=23 < 35 < 13=25` |
| 13 | A, `e = 5` | `13=24 ; 14=23` | `12 < 25 < 35 < 45 < 14=23 < 34 < 15 < 13=24` |
| 14 | B | `13=45 ; 14=23` | `15 < 25 < 35 < 13=45 < 24 < 34 < 14=23 < 12` |
| 15 | B | `13=45 ; 15=23` | `14 < 24 < 35 < 13=45 < 25 < 34 < 15=23 < 12` |
| 16 | B | `13=24 ; 14=35` | `12 < 23 < 34 < 45 < 15 < 25 < 14=35 < 13=24` |
| 17 | B | `14=35 ; 15=24` | `13 < 23 < 14=35 < 45 < 25 < 34 < 15=24 < 12` |
| 18 | B | `13=25 ; 15=34` | `14 < 24 < 35 < 45 < 13=25 < 15=34 < 23 < 12` |
| 19 | B | `14=25 ; 15=34` | `13 < 24 < 35 < 45 < 14=25 < 15=34 < 23 < 12` |
| 20 | B | `12=45 ; 14=23` | `15 < 25 < 35 < 12=45 < 24 < 34 < 14=23 < 13` |
| 21 | B | `12=45 ; 15=23` | `14 < 24 < 35 < 12=45 < 25 < 34 < 15=23 < 13` |
| 22 | B | `12=34 ; 14=25` | `13 < 23 < 12=34 < 45 < 24 < 35 < 15 < 14=25` |
| 23 | B | `12=35 ; 15=24` | `14 < 15=24 < 34 < 45 < 25 < 12=35 < 23 < 13` |
| 24 | B | `12=35 ; 13=24` | `15 < 25 < 12=35 < 45 < 23 < 34 < 14 < 13=24` |
| 25 | B | `12=34 ; 13=25` | `14 < 24 < 12=34 < 45 < 23 < 35 < 15 < 13=25` |

*Prueba.* Cada fila cumple `(F)` en su cámara. La verificación es la de §4: 4 transiciones, a lo sumo 3 fichas que saltan y a lo sumo 9 cortes.
Falta ver que la elección de `r_1` lleva siempre a una fila.

*1 fusión.* Con `r_1 = e`, la fusión es un emparejamiento perfecto de `{2, 3, 4, 5}`. Hay tres: filas 2, 3 y 4.

*Clase A.* Si `ρ ≤ 2`, `r_1` es el más pesado de `Q` y `e` es el más pesado del resto: `e = 2` y `Q = {1, 3, 4, 5}`.
`M_0` es uno de `{15 | 34}`, `{14 | 35}`, `{13 | 45}`. Los patrones fusionados son las filas 5, 6 y 7.
Si `ρ = 3`, hay dos puntos de `Q` más pesados que `e`. `r_1` es el mayor: `e = 3` y `Q = {1, 2, 4, 5}`.
`M_0` es uno de `{15 | 24}`, `{14 | 25}`, `{12 | 45}`. Son las filas 8, 9 y 10.
Si `ρ = 4`, `e = 4`, `Q = {1, 2, 3, 5}` y `q_mín = 5`. La regla evita `M_0 = {15 | 23}`.
Quedan `M_0 = {13 | 25}` (fila 11) y `M_0 = {12 | 35}` (fila 12). La regla siempre puede elegir: hay tres candidatos y uno solo está prohibido.
Si `ρ = 5`, `e = 5`, `Q = {1, 2, 3, 4}` y `M_0 = {12 | 34}`. Es la fila 13.

*Clase B.* Con `c = 1`, las fusiones son `{E_1 n_1 | 1 n_2}` y `{n_1 1 | n_2 E_2}`, con `(E_1, n_1, n_2, E_2)` una permutación de `(2, 3, 4, 5)`.
La simetría del camino identifica las 24 permutaciones de a pares. Quedan 12 patrones: filas 14 a 25. ∎

**Corolario G5.** Sea `N` una matroide simple de rango 3 con una recta `L` tal que `R = N ∖ L` tiene a lo sumo 5 puntos, ninguna terna de `R` es colineal y a lo sumo dos puntos de `L` están sobre dos rectas de `R`.
Entonces vale la Conjetura A literal para todo peso. No hay cota sobre `|L|`.

---

## 6 bis. Teorema G6: `|R| = 6` en posición general con a lo sumo 2 fusiones

Con `|R| = 6`, un punto de `L` puede estar sobre dos o sobre tres rectas de `R`. Las rectas de una fusión son disjuntas dos a dos.
Los patrones con a lo sumo 2 fusiones son `1.336` etiquetados y forman `10` clases bajo las permutaciones de `R`.

**Teorema G6.** Sea `N = L ∪ R` con `|R| = 6` en posición general y a lo sumo 2 fusiones. Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)` para todo peso `a`.

*Prueba (por cómputo simbólico exacto).* El archivo `tabla_gp6.json` da, para cada clase, un patrón representante con sus anfitriones numerados.
Para cada orden estricto de pesos, módulo el estabilizador del patrón, da una fila `(σ, ω)`.
Cada fila cumple `(F)` en toda su cámara `a(r_2) ≥ … ≥ a(r_6)`, por el Lema de cámara. Son `1.336` filas en total.
Una fila con primer punto `r_1` cubre los 6 órdenes de pesos que difieren solo en el puesto de `r_1`.
Las filas y sus imágenes por el estabilizador cubren los `720` órdenes de cada clase. ∎

Clases y cantidad de filas (puntos `0..5`; una fusión se escribe como lista de rectas):

| Clase | Fusiones | Filas |
|---|---|---|
| sin fusiones | 0 | 1 |
| `{01, 23}` | 1 | 45 |
| `{01, 23, 45}` | 1 | 15 |
| `{01, 23}, {02, 13}` | 2 | 45 |
| `{01, 23}, {02, 13, 45}` | 2 | 90 |
| `{01, 23}, {02, 14}` | 2 | 360 |
| `{01, 23}, {02, 14, 35}` | 2 | 360 |
| `{01, 23}, {02, 45}` | 2 | 180 |
| `{01, 23}, {04, 25}` | 2 | 180 |
| `{01, 23, 45}, {02, 14, 35}` | 2 | 60 |

La búsqueda (`avances-2026-12-02/cubrimiento-z3/g6.py`) tardó 7 segundos. No hay reglas compactas como en G4 y G5: el certificado es la lista de filas.
Cada fila se puede verificar a mano, pero no lo hice. El control independiente está en §8.

---

## 6 ter. Teorema G7: `|R| = 7` en posición general con a lo sumo 2 fusiones

Con `|R| = 7` hay `16.486` patrones etiquetados con a lo sumo 2 fusiones (de 2 o 3 rectas). Forman `15` clases.

**Teorema G7.** Sea `N = L ∪ R` con `|R| = 7` en posición general y a lo sumo 2 fusiones. Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)` para todo peso `a`.

*Prueba (por cómputo).* Acá una **cámara** es un orden de pesos de `R` módulo el estabilizador del patrón representante. Hay `16.486` en total.
El archivo `tabla_gp7.json.gz` da una fila `(σ, ω)` válida en toda su cámara para `16.482` de ellas.
Las 4 cámaras restantes son de la clase `{01, 23, 45}, {02, 13, 46}`, con estabilizador de orden 8. Suman 32 órdenes de pesos. Sus órdenes de pesos, de mayor a menor, son `5 6 0 1 2 3 4`, `5 6 0 1 3 2 4`, `5 6 0 2 1 3 4` y `5 6 0 2 3 1 4`.
En ellas ninguna pareja `(σ, ω)` con el resto en orden decreciente vale en toda la cámara.
El archivo `g7_sub.json` da `18`, `12`, `11` y `7` parejas `(σ, ω)` para esas cámaras. Cada pareja vale en un cono definido por sus desigualdades `(F)`.
z3 responde `unsat` a la pregunta: existe un peso positivo de la cámara fuera de todos esos conos. Luego los conos cubren la cámara. ∎

Consecuencia: la solución de `(F)` puede depender de comparaciones entre sumas de pesos de `R`, no solo del orden de los pesos.
Los programas son `g7.py` (búsqueda por niveles) y `g7_sub.py` (cámaras excepcionales), en `avances-2026-12-02/cubrimiento-z3/`.

**Conjetura G.** Para todo `k`, si `R` está en posición general y hay a lo sumo 2 fusiones, `(F)` tiene solución para todo peso.
Vale para `k ≤ 7` (Teoremas T, G4, G5, G6 y G7). No tengo una prueba general. Los intentos de un lema de inserción fallan cuando una ficha aterriza en un punto de fusión.

---

## 7. Qué falta para el Teorema L5

`|N ∖ L| = 5` tiene cinco tipos (`H3R` §3). `C5` y `C4` están cerrados (`H2R`, `H3R`).
Para los otros tres, el estado después de este texto es:

**Posición general (`GP5`).** Los patrones de fusión son los emparejamientos del grafo de Petersen: 332 etiquetados, 11 clases.
- 0, 1 y 2 fusiones (4 clases, 91 patrones etiquetados): **cerrado** por los Teoremas T y G5, en 1 eje.
- 3, 4 y 5 fusiones (7 clases): **abierto**. El modelo de fichas da solución en parte de las cámaras de pesos de `R`.

| Clase (un representante, puntos `0..4`) | Fusiones | Órdenes de pesos con solución en toda la cámara (de 120) |
|---|---|---|
| `01=23, 02=13, 03=12` (tipo Fano más un punto) | 3 | 48 |
| `01=23, 02=13, 03=14` | 3 | 108 |
| `01=23, 02=14, 03=24` | 3 | 106 |
| `01=23, 02=14, 13=24` | 3 | 102 |
| `01=23, 02=13, 03=14, 04=12` | 4 | 20 |
| `01=23, 02=14, 03=24, 04=13` | 4 | 20 |
| `01=23, 02=14, 03=24, 04=13, 12=34` | 5 | 0 |

Dentro de una cámara sin solución global puede haber solución para pesos particulares. La búsqueda numérica halló solución entre el 80 % y el 98 % de los pesos al azar con 3 fusiones (muestras de 60 pesos por clase).

**Tipos con ternas colineales (`C3a`, `C3b`).** El modelo de fichas falla en una parte de los pesos aun sin fusiones.
Ejemplo mínimo (`K1`, `|R| = 4`): tres puntos colineales `x_1, x_2, x_3` y un punto `w` más pesado que los tres, con `a(x_1) < a(x_2) + a(x_3)`.
Allí hace falta mirar los pesos de `L` (`H2R`, Caso 1 del Teorema L4).

**Límite del modelo en planos densos.** Tomá `PG(2,3)` con `L` la recta del infinito y peso 1 en los 9 puntos afines.
Una solución de `(F)` daría pesos arbitrarios en los 4 puntos de `L`.
Una búsqueda exhaustiva (`avances-2026-12-02/cubrimiento-z3/recta_pesada.py`) muestra que no existe ninguna pareja `(σ, ω)`.
En `PG(2,2)` sí existe. El modelo de fichas sirve cuando pocas rectas de `R` comparten puntos de `L`.

**Qué haría falta.** En los casos abiertos la solución depende de los pesos de `L`:
- si los puntos de fusión son livianos, sirven pilas en 1 eje que reordenan los puntos livianos (Lema Q-R de `H2R`);
- si son pesados, sirve el pelado en 3 ejes (`Teorema W2`), con dos puntos pesados en los extremos del orden.

La evidencia exploratoria de `H3R` §3 sigue en pie: `0` fallas en miles de pruebas con esa combinación.
No hay prueba cerrada. No declaro el Teorema L5.

**Más puntos.** Los casos `|R| = 6` y `|R| = 7` con a lo sumo 2 fusiones quedaron cerrados en §6 bis y §6 ter. La Conjetura G pide lo mismo para todo `|R|`.

**Actualización del 3 de diciembre de 2026.** Siete de las 20 clases abiertas quedaron cerradas con arreglos tropicales.
Ver [`../../avances-2026-12-02/tropical-lr/RESULTADO.md`](../../avances-2026-12-02/tropical-lr/RESULTADO.md) (Teorema HZ y Teorema L5T).
- Clases cerradas: en `GP5`, la clase `01=23, 02=14, 03=24`. En `C3a`, las clases sin fusiones, con una fusión y la clase `03=14, 04=23`. En `C3b`, las clases con 0 y 1 fusión.
- El resultado vale para todo peso, todo `|L|` y cualquier subconjunto de anfitriones. Es Stanley en 3 ejes. No da la Conjetura A literal.
- Siguen abiertas 13 clases: 6 de `GP5`, 6 de `C3a` y 1 de `C3b`. Ninguna admite un arreglo tropical con `R` en posición general.

**Conjetura G: resuelta para fusiones de dos rectas (3 de diciembre de 2026).** Ver [`../../avances-2026-12-02/insercion/RESULTADO.md`](../../avances-2026-12-02/insercion/RESULTADO.md).
- Teorema G2: `R` en posición general con a lo sumo 2 fusiones, cada una de dos rectas, admite solución de `(F)` para todo `|R|`. Es Conjetura A literal.
- Mecanismo: un Lema de inserción para los puntos sin fusiones, más tablas para 6 núcleos de a lo sumo 8 puntos.
- Respaldo: las pruebas de INS, G1 y NUC fueron revisadas por otras IA, sin errores. Las tablas las verificó un programa independiente. Ningún humano revisó nada.
- Sigue abierta la parte de la conjetura con fusiones de tres rectas.
- **Teorema D (4 de diciembre).** Cualquier cantidad de fusiones de dos rectas sobre cuádruplas de puntos disjuntas, todo `|R|`, todo peso `≥ 0`. Va más allá de la Conjetura G, que pide a lo sumo 2 fusiones. Prueba de otra IA, con revisión adversarial y control por cómputo de una tercera: sin errores.
- **Límite del método con fusiones de tres rectas.** Tres núcleos con dos fusiones triples solapadas tienen 9 cámaras de pesos sin fila insertable. Lo confirmó una búsqueda exhaustiva independiente. Ahí hace falta otra idea.

---

## 8. Controles

El programa `control_resultado4.py` (registro `control_resultado4.log`) verifica:
1. **Lema de cobertura**: equivalencia de las condiciones 1 y 2 en composiciones al azar.
2. **Lema de fichas**: `(F)` implica el Lema 4 en geometrías `L ∪ R` al azar, con ternas colineales, fusiones, fantasmas y puntos libres.
3. **Teorema T**: `3 ≤ |R| ≤ 7`, intersecciones ausentes, puntos libres en lugares al azar y pesos adversarios.
4. **Tablas G4 y G5**: verificación simbólica de cada fila (Lema de cámara) y cobertura exhaustiva de las reglas (`168` y `10.920` parejas patrón-orden), más `3.920` casos con empates.
   También cruza las 28 filas de este texto con `tablas_fichas.json`.
5. **Instancias e ideales 3D explícitos**: `3.000` instancias con pila real y Lema 4 directo. Para pesos chicos construye `Γ ⊂ N^3`, verifica ideal de orden, pureza de grado `a(N) − 3` y función de Hilbert contra `h(N(a)^*)` calculado de dos formas independientes.
6. **Teorema G6** (`tabla_gp6.json`): verificación simbólica de las `1.336` filas, enumeración propia de los `1.336` patrones y las `10` clases, estabilizadores, cobertura de los `720` órdenes por clase, `400` transportes de filas por el estabilizador, `1.200` instancias con Lema 4 directo y `24` ideales 3D explícitos.
7. **Teorema G7** (`tabla_gp7.json.gz` y `g7_sub.json`): verificación simbólica de las `16.482` filas, enumeración propia de los `16.486` patrones y las `15` clases, cobertura de los `5.040` órdenes por clase salvo los `32` de las 4 cámaras excepcionales, y cobertura de esas 4 cámaras por dos métodos independientes: z3 y un simplex exacto con fracciones. Además `900` instancias y `26` ideales 3D explícitos.

Resultado de la corrida del 2 de diciembre de 2026: `0` fallas en todos los bloques (`40.000` pares de composiciones, `1.889` casos con `(F)`, `1.500` casos del Teorema T, `28` filas, `160` ideales explícitos con al menos 4 por fila).
El programa fue escrito por un agente separado (Claude Sonnet), desde las definiciones de este texto y sin usar el código de la búsqueda.
Los bloques 6 y 7 (Teoremas G6 y G7) dieron también `0` fallas.
