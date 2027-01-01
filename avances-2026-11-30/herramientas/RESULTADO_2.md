# Caso ponderado general sin computadora: extensiones libres, dos rectas y `|N ∖ L| ≤ 4`

Fecha: 2 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/herramientas/`. Continúa `RESULTADO.md` (`H1`..`H5`).
Referencias: `RESULTADO.md` (raíz, Lema 4 y Teorema 1′), `teorema-h-recta-maxima/RESULTADO_8.md` (`R8`, Teoremas `W1` y `W2`), `diez-clases/RESULTADO.md` (`Teorema D`), `pg23/ec/RESULTADO.md` (`Teorema P12`).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| E1 | **Teorema E1** (extensión libre en posición general): agregar cualquier punto en posición general con peso arbitrario `a(v) ≥ 1` preserva las pilas anidadas en 1 eje (Conjetura A y Stanley) | **Probado sin computadora** |
| E1c | **Corolario E1**: Conjetura A y Stanley para toda matroide uniforme `U_{3,m}` con pesos arbitrarios `a ∈ Z_{≥1}^m`, y para toda extensión por `t ≥ 0` puntos en posición general (pesos arbitrarios) de toda geometría de `≤ 10` puntos (`Teorema D`) y de `P12` (`Teorema P12`) | **Probado** (`U_{3,m}` sin computadora; las extensiones heredan el cómputo base) |
| E2 | **Teorema E2** (punto libre sobre una recta `L`): agregar un punto libre `v ∈ L` con peso arbitrario `a(v) ≥ 1` preserva las pilas en 1 eje con propiedad `(P1)` (`L'` intacta) o `(P2)` (`j_1 ∈ L'`) | **Probado sin computadora** |
| E3 | **Teorema E3** (`|N ∖ L| ≤ 3`): toda matroide simple de rango 3 con una recta `L` de tamaño `≥ m − 3` y todo peso `a ∈ Z_{≥1}^m` admite una pila anidada en 1 eje (Conjetura A literal, propiedad `(P1)`) | **Probado sin computadora** |
| E4 | **Teorema E4** (dos rectas `N = L_1 ∪ L_2` y extensión `L_1 ∪ L_2 ∪ {z}`): Conjetura A literal para toda unión de dos rectas `L_1 ∪ L_2` (disjuntas o incidentes) con pesos arbitrarios `a ∈ Z_{≥1}^m`; y para `L_1 ∪ L_2 ∪ {z}` si `a(z) ≤ mín_{y ∈ L_2 ∖ L_1} a(y)` | **Probado sin computadora** |
| L4 | **Teorema L4** (`|N ∖ L| ≤ 4`, pesos arbitrarios): **toda** matroide simple de rango 3 de tamaño arbitrario `m` con una recta `L` tal que `|N ∖ L| ≤ 4`, y **todo** vector de pesos `a ∈ Z_{≥1}^m`, satisface la Conjetura de Stanley (`h(N(a)^*)` es una O-sucesión pura) | **Probado sin computadora** (pilas en 1 eje + `Teorema W2` en 3 ejes) |
| L4c | **Corolario L4**: cierra sin computadora, para todo peso `a ∈ Z_{≥1}^m`, toda geometría de 11 puntos con recta `≥ 7`, toda extensión de Fano o no-Fano por puntos libres sobre una recta `L`, y toda geometría de `≤ 10` puntos con recta `≥ m − 4` | **Probado sin computadora** |

Lectura corta.
- El caso ponderado general estaba abierto desde `m = 11` clases paralelas (salvo `P12` y las restricciones de `PG(2,3)`).
- Aquí cerramos familias infinitas de matroides ponderadas de rango 3, de cualquier tamaño `m` y con pesos completamente arbitrarios `a ∈ Z_{≥1}^m`, sin computadora.
- Los Teoremas `E1` a `E4` producen pilas anidadas en 1 eje (Conjetura A literal).
- El Teorema `L4` combina pilas en 1 eje (cuando a lo sumo un punto de `L`, o dos en aristas opuestas del cuadrángulo `R = N ∖ L`, pesa `≥ mín(R)`) con el pelado en 3 ejes del `Teorema W2` (`R8` §4, cuando `L` tiene `≥ 2` puntos pesados). Esa combinación cierra el 100 % de las geometrías con `|N ∖ L| ≤ 4` y todos los pesos.

---

## 1. Convenciones y lema auxiliar de anidamiento

Sea `N` una matroide simple de rango 3 sobre `m` puntos con vector de pesos `a ∈ Z_{≥1}^m`.
Una **pila anidada en 1 eje** de `(N, a)` es una sucesión `(j_1, π_1), …, (j_k, π_k)` tal que:
- al borrar sucesivamente `j_1, …, j_k` de `N`, el resto `N_{k+1} = N ∖ {j_1, …, j_k}` es colineal (rango `≤ 2`);
- en cada etapa `s ∈ {1, …, k}`, `π_s` es un orden de las clases paralelas de `N_s / j_s`, donde `N_s = N ∖ {j_1, …, j_{s-1}}`;
- los cortes de la etapa `s` son las sumas prefijas propias de los pesos de las clases de `π_s`;
- para cada `s ∈ {1, …, k − 1}` y cada corte `l'` de `π_{s+1}`, existe un corte `l` de `π_s` tal que
  $$l' \le l \le l' + a(j_{s+1}). \tag{Lema 4}$$

Por la raíz (`RESULTADO.md` §3–§4, Lema 4 y Teorema 1′), toda pila anidada en 1 eje realiza `h(N(a)^*)` como función de Hilbert de un ideal de orden puro en `N^3` de grado `a(N) − 3` (prueba Conjetura A y la Conjetura de Stanley).

En las pruebas del `Teorema L4` usaremos también el **Teorema W2** (`R8` §4): dados dos puntos distintos `p_1, p_2 ∈ N` sobre la recta `L_{12}`, con `K_0 = L_{12} ∖ {p_1, p_2}` y `N'' = N ∖ {p_1, p_2}`, si `Γ''` es una pila anidada en 1 eje de `(N'', a|_{N''})` de etapas `(j_1, π_1), …, (j_k, π_k)` (con masas acumuladas `C_s = Σ_{t=1}^s a(j_t)`, primera clase `f_s = a(π_{s,1})` y última clase `u_s = a(π_{s, \text{últ}})`), y si existen:
- un orden de los rayos de `p_2` en `N''` con `K_0` último (si `K_0 ≠ ∅`), cuyas sumas prefijas propias `M_t` satisfacen
  $$\forall s \in \{1, \dots, k\},\ \exists\, t:\quad C_s \le M_t \le C_s + f_s, \tag{W2-x}$$
- un orden de los rayos de `p_1` en `N'' ∖ K_0` (omitiendo el rayo `{p_2} ∪ K_0`, que va último), cuyas sumas prefijas `L_r` (incluida la suma total de `N'' ∖ K_0`) satisfacen
  $$\forall s \in \{1, \dots, k\},\ \exists\, r:\quad C_s \le L_r \le C_s + u_s, \tag{W2-z}$$
entonces `(N, a)` admite un ideal de orden puro en `N^3` con función de Hilbert `H_N`, para **todos** `a(p_1), a(p_2) ≥ 1`.

*Verificación de `(W2-x)` y `(W2-z)`.* Al apilar `Γ''` sobre el eje `y` con escaleras `E_s'' = ⋃ [0, m'' − C_s − l) × [0, l)` en `(z, x)` para `y ∈ [C_{s-1}, C_s)`:
- en `x = 0`, el rectángulo `[C_{s-1}, C_s) × [0, m'' − C_s − f_s)` en `(y, z)` cabe en `[0, M_t) × [0, m'' − M_t) ⊆ E_{p_2}` exactamente cuando `C_s ≤ M_t` y `m'' − C_s − f_s ≤ m'' − M_t`, es decir `C_s ≤ M_t ≤ C_s + f_s`;
- en `z = 0`, el rectángulo `[0, m'' − C_s − u_s) × [C_{s-1}, C_s)` en `(x, y)` cumple condición (2) del `Teorema W2` (`R8` §4) exactamente cuando existe `r` con `C_s ≤ L_r` y `m'' − C_s − u_s ≤ m'' − L_r`, es decir `C_s ≤ L_r ≤ C_s + u_s`. ∎

---

## 2. Teoremas E1 y E2: extensiones libres

**Teorema E1 (extensión libre en posición general).** Sea `N = N' ∪ {v}` una matroide simple de rango 3 donde `v` está en posición general (toda recta por `v` tiene tamaño 2). Si `(N', a|_{N'})` admite una pila anidada en 1 eje, entonces `(N, a)` admite una pila anidada en 1 eje para todo peso `a(v) ≥ 1`.

*Prueba.* Sea `(j_1, π_1), …, (j_k, π_k)` una pila anidada de `(N', a|_{N'})`. Anteponemos una etapa 0 borrando `j_0 = v`. Como `v` está en posición general, todas las clases de `N / v` son los puntos individuales de `N'`. Construimos `π_0` poniendo primero a `{j_1}` y después los elementos de `N' ∖ {j_1}` agrupados según los bloques de `π_1`, en el mismo orden que `π_1` (en cualquier orden dentro de cada bloque). Para cada corte `l'` de `π_1`, la suma prefija de `π_0` que termina al final del bloque correspondiente vale `l = a(j_1) + l'`. Se cumple `l' ≤ l ≤ l' + a(j_1)`. Las transiciones posteriores no cambian. ∎

**Corolario E1.**
1. Toda matroide uniforme `U_{3,m}` (`m ≥ 3`) con pesos arbitrarios `a ∈ Z_{≥1}^m` admite una pila anidada en 1 eje, sin computadora.
2. Si `N_0` es cualquier geometría de a lo sumo 10 puntos (`Teorema D`) o `P12` (`Teorema P12`), y `N` se obtiene agregando a `N_0` cualquier cantidad `t ≥ 0` de puntos en posición general con pesos arbitrarios `a ∈ Z_{≥1}^{|N|}`, entonces `(N, a)` admite una pila anidada en 1 eje.

*Prueba.* (1) Inducción en `m` desde `U_{3,3}` (que tiene una sola etapa trivial). (2) Inducción en `t` aplicando el `Teorema E1` a los certificados de 1 eje de `Teorema D` y `Teorema P12`. ∎

**Teorema E2 (punto libre sobre una recta `L`).** Sea `N` una matroide simple de rango 3, sea `L` una recta de `N` con `|L| ≥ 3`, y sea `v ∈ L` un punto **libre sobre `L`** (`v` no pertenece a ninguna otra recta de tamaño `≥ 3`). Pongamos `N' = N ∖ {v}` y `L' = L ∖ {v}` (`|L'| ≥ 2`). Supongamos que `(N', a|_{N'})` admite una pila anidada en 1 eje `(j_1, π_1), …, (j_k, π_k)` que cumple alguna de las dos propiedades:
- **(P1)** ningún borrado pertenece a `L'` (`{j_1, …, j_k} ∩ L' = ∅`, de modo que `N_{k+1} = L'`);
- **(P2)** el primer borrado pertenece a `L'` (`j_1 ∈ L'`).

Entonces `(N, a)` admite una pila anidada en 1 eje que preserva **(P1)** o **(P2)**, respectivamente, para todo peso `a(v) ≥ 1`.

*Prueba.*
- *Bajo (P1).* En cada etapa `s ∈ {1, …, k}`, como `j_s ∉ L'` y `v` es libre sobre `L`, la clase de `v` en `N_s / j_s` es el conjunto unitario `{v}`. Definimos `π_s^+` agregando `{v}` al final de `π_s`. Los cortes anteriores no cambian y se agrega un solo corte nuevo al final: `l_{s,\text{nuevo}} = a(N'_s ∖ {j_s})`. Para `1 ≤ s ≤ k − 1`, vale `l_{s,\text{nuevo}} = l_{s+1,\text{nuevo}} + a(j_{s+1})`, que satisface el Lema 4 con igualdad. El resto final es `L' ∪ {v} = L`, colineal. Ningún borrado toca `L`, luego vale `(P1)`.
- *Bajo (P2).* Anteponemos la etapa 0 borrando `j_0 = v ∈ L`. Como `v` es libre sobre `L`, las clases de `N / v` son la clase recta `L'` (de peso `a(L' ∖ {j_1}) + a(j_1)`) y los puntos individuales `{r}` para `r ∈ N' ∖ L'`. En la etapa 1 (`j_1 ∈ L'`), las clases de `N' / j_1` son `L' ∖ {j_1}` (no vacía pues `|L'| ≥ 2`) y una partición en rayos `B_1, …, B_q` de `N' ∖ L'`. Definimos `π_0` siguiendo el orden exacto de `π_1`, reemplazando `L' ∖ {j_1}` por `L'` y cada bloque `B_i` por los puntos individuales de `B_i` en cualquier orden. Todo corte `l'` de `π_1` anterior a `L' ∖ {j_1}` aparece igual (`l = l'`) en `π_0`; todo corte `l'` posterior aparece desplazado (`l = l' + a(j_1)`). Ambos cumplen `l' ≤ l ≤ l' + a(j_1)`. El primer borrado es `v ∈ L`, luego vale `(P2)`. ∎

---

## 3. Teoremas E3 y E4: `|N ∖ L| ≤ 3` y dos rectas `L_1 ∪ L_2`

**Teorema E3 (`|N ∖ L| ≤ 3`, Conjetura A literal).** Sea `N` una matroide simple de rango 3 con una recta `L` tal que `|N ∖ L| ≤ 3`. Entonces, para todo vector de pesos `a ∈ Z_{≥1}^m`, `(N, a)` admite una pila anidada en 1 eje que no borra ningún punto de `L` (propiedad `(P1)`).

*Prueba.* Sea `R = N ∖ L`. Si `|R| = 1` (`R = {x}`), la única etapa `(x, π_1)` con cualquier orden `π_1` de `L` concluye. Si `|R| = 2` (`R = {x, y}`), sea `u_{xy} = \overline{xy} ∩ L` (puede no existir); ordenamos `L` de forma arbitraria en la etapa 2 (`j_2 = y`), y en la etapa 1 (`j_1 = x`) usamos el mismo orden reemplazando `u_{xy}` por `{y, u_{xy}}` (o insertando `{y}` en cualquier lugar si `u_{xy}` no existe). Cada corte de la etapa 2 difiere en `0` o `a(y)` de un corte de la etapa 1.

Supongamos `|R| = 3`, `R = {x, y, z}`.
- *Si `x, y, z` son colineales.* Pongamos `u_0 = \overline{xy} ∩ L` (si existe) y `F = L ∖ {u_0}`. Borramos `x, y, z` en cualquier orden con `π_1 = [{y, z, u_0}, F]`, `π_2 = [{z, u_0}, F]` y `π_3 = [u_0, F]` (omitiendo `u_0` si no existe). En `1 → 2` todo corte baja exactamente en `a(y)`; en `2 → 3` todo corte baja en `a(z)` (y si `u_0` no existe, el primer corte de `π_2` desaparece y el resto baja en `a(z)`).
- *Si `x, y, z` forman un triángulo.* Etiquetamos de modo que `a(y) ≥ a(z)` (sin condición sobre `a(x)`). Sean `u_{xy}, u_{xz}, u_{yz}` las intersecciones de las tres rectas del triángulo con `L` (las que existan; son distintas entre sí por no ser `x, y, z` colineales), y sea `F = L ∖ {u_{xy}, u_{xz}, u_{yz}}` en cualquier orden fijo. Definimos las tres etapas borrando `x, y, z`:
  - Etapa 1 (`x`): `π_1 = [{y, u_{xy}},\, F,\, u_{yz},\, {z, u_{xz}}]` (si alguna intersección no existe, se omite del bloque o de la lista).
  - Etapa 2 (`y`, ventana `a(y)`): `π_2 = [u_{xy},\, F,\, {z, u_{yz}},\, u_{xz}]`.
  - Etapa 3 (`z`, ventana `a(z)`): `π_3 = [u_{xy},\, F,\, u_{yz},\, u_{xz}]`.

  Verificación del Lema 4 (escribiendo `a(∅) = 0` para intersecciones ausentes):
  - *`1 → 2` (ventana `a(y)`).* Todo corte de `π_2` hasta el final de `F` es `l'`, y el corte correspondiente de `π_1` es `l = l' + a(y) ∈ [l', l' + a(y)]`. El único corte restante de `π_2` (cuando `u_{xz}` existe) es `l' = a(u_{xy}) + a(F) + a(u_{yz}) + a(z)`; el corte de `π_1` tras `u_{yz}` (o tras `F` si `u_{yz}` falta) vale `l = a(y) + a(u_{xy}) + a(F) + a(u_{yz})`, con `l − l' = a(y) − a(z) ∈ [0, a(y)]` por ser `a(y) ≥ a(z)`.
  - *`2 → 3` (ventana `a(z)`).* Todo corte de `π_3` anterior a `u_{yz}` aparece idéntico en `π_2` (`l = l'`). El corte posterior a `u_{yz}` (si `u_{xz}` existe) difiere en `a(z)` del corte posterior a `{z, u_{yz}}` en `π_2` (`l = l' + a(z)`). ∎

**Teorema E4 (dos rectas `N = L_1 ∪ L_2` y extensión `L_1 ∪ L_2 ∪ {z}`).**
1. Sea `N = L_1 ∪ L_2` la unión de dos rectas de tamaños arbitrarios (con intersección `u_0 = L_1 ∩ L_2` o disjuntas). Para todo vector de pesos `a ∈ Z_{≥1}^m`, todo orden `j_1, …, j_k` de `L_2 ∖ L_1`, y toda partición ordenada `L_1 ∖ L_2 = (Y_L, Y_R)`, la sucesión con
   $$\pi_s = [Y_L,\, L_2^{(s)},\, Y_R] \qquad (L_2^{(s)} = \{j_{s+1}, \dots, j_k\} \cup (L_1 \cap L_2))$$
   es una pila anidada en 1 eje de `(N, a)` (y cumple `(P1)` respecto de `L_1`).
2. Sea `N = L_1 ∪ L_2 ∪ {z}` con `z ∉ L_1 ∪ L_2`. Si `a(z) ≤ mín_{y ∈ L_2 ∖ L_1} a(y)` (basta que `a(z)` sea menor o igual que todos los pesos de `L_2 ∖ L_1` salvo a lo sumo uno), entonces `(N, a)` admite una pila anidada en 1 eje con propiedad `(P1)` respecto de `L_1`.

*Prueba.*
1. Al pasar de `s` a `s + 1` (ventana `a(j_{s+1})`), todo corte en `Y_L` es idéntico (`l = l'`), y todo corte desde `L_2^{(s+1)}` en adelante baja exactamente en `a(j_{s+1})` (`l = l' + a(j_{s+1})`). Si `L_1 ∩ L_2 = ∅`, en la última etapa `s = k` la clase `L_2^{(k)}` es vacía, de modo que su corte desaparece y todos los demás cumplen igualmente `l − l' ∈ {0, a(j_k)}`.
2. Ordenamos `L_2 ∖ L_1 = {y_1, …, y_k}` con `a(y_2), …, a(y_k) ≥ a(z)`. Para cada `s`, sea `x_s = \overline{z y_s} ∩ (L_1 ∖ L_2)` (si existe; son distintos entre sí pues los rayos desde `z` se cortan solo en `z`). Sea `F = (L_1 ∖ L_2) ∖ {x_1, …, x_k}` y `u_0 = L_1 ∩ L_2` (si existe). Borramos `y_1, …, y_k, z` en ese orden, poniendo en cada etapa `s ∈ {1, …, k}`:
   $$\pi_s = [L_2^{(s)},\, x_k,\, \dots,\, x_{s+1},\, \{z, x_s\},\, x_{s-1},\, \dots,\, x_1,\, F]$$
   (omitiendo `x_j` ausentes), y en la etapa `k + 1` (borrado de `z`): `π_{k+1} = [u_0, x_k, …, x_1, F]`.
   En `s → s + 1` (`1 ≤ s ≤ k − 1`, ventana `a(y_{s+1}) ≥ a(z)`): el corte tras `L_2^{(s+1)}` y los cortes hasta `x_{s+2}` bajan en `a(y_{s+1})`; el corte tras `{z, x_{s+1}}` en `π_{s+1}` frente al corte tras `x_{s+1}` en `π_s` cumple `l − l' = a(y_{s+1}) − a(z) ∈ [0, a(y_{s+1})]`; los cortes desde `x_s` en adelante bajan en `a(y_{s+1})`. En `k → k + 1` (ventana `a(z)`): el corte tras `u_0` (si existe) no cambia (`0`), y los cortes desde `x_k` en adelante bajan exactamente en `a(z)`. ∎

---

## 4. Teorema L4: cierre sin computadora de `|N ∖ L| ≤ 4` para todo peso `a ∈ Z_{≥1}^m`

**Teorema L4.** Sea `N` una matroide simple de rango 3 de tamaño arbitrario `m` que posee una recta `L` con `|N ∖ L| ≤ 4`. Entonces, para **todo** vector de pesos `a ∈ Z_{≥1}^m`, el vector `h(N(a)^*)` es una O-sucesión pura (la Conjetura de Stanley vale para `(N, a)`), **sin computadora**.

*Prueba.* Si `|N ∖ L| ≤ 3`, concluye el `Teorema E3`. Supongamos `|R| = 4`, donde `R = N ∖ L`, y `|L| ≥ 2` (si `|L| ≤ 1`, `|N| ≤ 5` y alguna recta de `R` da `|N ∖ L'| ≤ 3`). Para cualesquiera `p, q ∈ R` distintos, escribimos `u_{pq} = \overline{pq} ∩ L` si la recta `\overline{pq}` corta `L` en un punto de `N`, y `u_{pq} = ∅` (con peso `a(∅) = 0`) en caso contrario.

Distinguimos los dos casos geométricos de `R` (`R` contiene 3 puntos colineales, o `R` es un cuadrángulo en posición general).

### Caso 1: `R` tiene 3 puntos colineales (`K1`)

Sean `x_1, x_2, x_3 ∈ R` colineales, ordenados con `a(x_1) ≥ a(x_2) ≥ a(x_3)`, y sea `w` el cuarto punto de `R` (`w` fuera de `L_2 = \overline{x_1 x_2}`). Pongamos `u_0 = L_2 ∩ L` (puede ser `∅`), `y_i = \overline{w x_i} ∩ L` (`i = 1, 2, 3`, los que existan son distintos entre sí y distintos de `u_0`) y `F = L ∖ {u_0, y_1, y_2, y_3}`.

- **Subcaso 1a: `y_2 = ∅` o `a(y_2) < a(x_3)`.** Construimos una pila anidada en 1 eje borrando `w, x_1, x_2, x_3` (propiedad `(P1)`):
  - Etapa 1 (`w`): `π_1 = [{x_1, y_1},\, u_0,\, {x_2, y_2},\, {x_3, y_3},\, F]`.
  - Etapa 2 (`x_1`, ventana `a(x_1)`): `π_2 = [y_1,\, {x_2, x_3, u_0},\, y_2,\, y_3,\, F]`.
  - Etapa 3 (`x_2`, ventana `a(x_2)`): `π_3 = [y_1,\, {x_3, u_0},\, y_2,\, y_3,\, F]`.
  - Etapa 4 (`x_3`, ventana `a(x_3)`): `π_4 = [y_1,\, u_0,\, y_2,\, y_3,\, F]`.

  *Verificación.* Las transiciones `2 → 3 → 4` están anidadas por el `Teorema E4(1)` sobre `N ∖ {w} = L ∪ L_2` con `Y_L = (y_1)` y `Y_R = (y_2, y_3, F)`. En `1 → 2` (ventana `a(x_1)`):
  - el corte tras `y_1` (si existe) difiere en `a(x_1)` del corte tras `{x_1, y_1}`;
  - el corte tras `{x_2, x_3, u_0}` vale `a(y_1) + a(x_2) + a(x_3) + a(u_0)` y frente al corte `a(x_1) + a(y_1) + a(u_0) + a(x_2) + a(y_2)` de `π_1` da diferencia `a(x_1) − a(x_3) + a(y_2) ∈ (0, a(x_1))` porque `0 ≤ a(y_2) < a(x_3) ≤ a(x_1)`;
  - el corte tras `y_2` (si existe) frente al mismo corte de `π_1` da diferencia `a(x_1) − a(x_3) ∈ [0, a(x_1)]`;
  - el corte tras `y_3` y todos los de `F` difieren exactamente en `a(x_1)` de los cortes correspondientes de `π_1`.

- **Subcaso 1b: `y_2 ≠ ∅` y `a(y_2) ≥ a(x_3)`.** Aplicamos el `Teorema W2` (`R8` §4) pelando `p_1 = w` y `p_2 = x_1`. Aquí `K_0 = {y_1}` (o `∅`), `N'' = L ∪ {x_2, x_3}`, y `y_2 ∉ {u_0, y_1}`. Sea `M = L ∖ {u_0, y_2}` (en cualquier orden). Tomamos como `Γ''` la pila de 2 etapas borrando `x_2` y `x_3`:
  - Etapa 1 (`x_2`): `π_1 = [{x_3, u_0},\, M,\, y_2]`, con `C_1 = a(x_2)`, `f_1 = a(x_3) + a(u_0)` y `u_1 = a(y_2)`.
  - Etapa 2 (`x_3`): `π_2 = [u_0,\, M,\, y_2]` (si `u_0 = ∅`, el primer elemento de `π_2` es algún punto de `M`, no vacío pues `|L| ≥ 2`), con `C_2 = a(x_2) + a(x_3)`, `f_2 = a(u_0)` (o `a(M_1) > 0` si `u_0 = ∅`) y `u_2 = a(y_2)`.

  `Γ''` está anidada por el `Teorema E4(1)` (con `Y_L = ∅`).
  - *Pared `(W2-x)` (`E_{p_2}`, `p_2 = x_1`).* Los rayos de `x_1` en `N''` son `A_1 = {x_2, x_3, u_0}` y los puntos individuales `{u}` para `u ∈ L ∖ {u_0}`. Como `y_2 ∈ L ∖ {u_0}`, `A_1` es un prefijo propio (y ponemos `K_0 = {y_1}` último si `y_1 ≠ ∅`), dando `M_1 = a(x_2) + a(x_3) + a(u_0)`. Vale `M_1 = C_1 + f_1` y, para la etapa 2, `M_1 = C_2 + a(u_0) ∈ [C_2, C_2 + f_2]` (tanto si `u_0 ≠ ∅` como si `u_0 = ∅`).
  - *Pared `(W2-z)` (`E_{p_1}`, `p_1 = w`).* Entre los rayos de `w` en `N'' ∖ K_0` figura `B_1 = {x_2, y_2}` (pues `x_2 ≠ x_1` y `y_2 ≠ y_1`). Poniendo `B_1` primero resulta `L_1 = a(x_2) + a(y_2)`. Vale `L_1 = C_1 + u_1` y, como `a(y_2) ≥ a(x_3)`, resulta `C_2 = a(x_2) + a(x_3) ≤ L_1 ≤ a(x_2) + a(x_3) + a(y_2) = C_2 + u_2`.

  El `Teorema W2` cierra el Caso 1.

---

### Caso 2: `R` es un cuadrángulo (ninguna terna de `R` es colineal)

Ordenamos `R = {r_1, r_2, r_3, r_4}` con `a(r_1) ≥ a(r_2) ≥ a(r_3) ≥ a(r_4) =: μ`.
Sea `H = {u ∈ L : a(u) ≥ μ}` el conjunto de puntos pesados de `L`.

#### Lema auxiliar Q-R (pila de 4 etapas en 1 eje con pesos libres en dos aristas opuestas)

*Sean `e_1 = {a, b}` y `e_2 = {c, d}` dos aristas opuestas del cuadrángulo `R` (con `a(c) ≥ a(d)`), y sea `E ⊆ L` un conjunto de puntos libres de `L` (que no pertenecen a ninguna de las 6 rectas de `R`). Si todo punto `u ∈ S' := L ∖ ({u_{ab}, u_{cd}} ∪ E)` cumple `a(u) < μ`, entonces `(N, a)` admite una pila anidada en 1 eje borrando los cuatro puntos de `R` (propiedad `(P1)`), sin ninguna restricción sobre los pesos de `u_{ab}`, `u_{cd}` ni de `E`.*

*Prueba del Lema Q-R.* Por el `Teorema E2 (P1)`, basta probarlo para `E = ∅` (los puntos de `E` se agregan al final de las cuatro etapas). Elegimos el orden `(p_a, p_b)` de `{a, b}` de modo que `a(u_{p_a d}) ≤ a(u_{p_b d})`. Observemos que las cuatro intersecciones `u_{p_a d}, u_{p_a c}, u_{p_b d}, u_{p_b c}` (las que existan) son distintas de `u_{ab}` y de `u_{cd}` (dos rectas adyacentes del cuadrángulo se cortan en un vértice de `R ∉ L`), luego pertenecen a `S'` y tienen peso `< μ ≤ mín(a(p_b), a(c), a(d))`.

Pongamos `A = a(u_{ab})` y `B = a(u_{cd})` (si `u_{ab} = u_{cd}`, redefinimos `B = 0` y omitimos la segunda aparición de `u_{cd}`). Fijamos un orden de `S'_1 = S' ∖ {u_{p_a d}, u_{p_a c}}` y un orden de `S'_2 = S' ∖ {u_{p_b d}, u_{p_b c}}`. Definimos la pila borrando `p_a, p_b, c, d`:
- Etapa 1 (`p_a`): `π_1 = [{p_b, u_{ab}},\, {d, u_{p_a d}},\, u_{cd},\, S'_1,\, {c, u_{p_a c}}]`.
- Etapa 2 (`p_b`, ventana `a(p_b)`): `π_2 = [u_{ab},\, {d, u_{p_b d}},\, u_{cd},\, S'_2,\, {c, u_{p_b c}}]`.
- Etapa 3 (`c`, ventana `a(c)`):
  - si `u_{cd} ≠ u_{ab}`: `π_3 = [u_{ab},\, u_{p_b d},\, {d, u_{cd}},\, S'_2,\, u_{p_b c}]`;
  - si `u_{cd} = u_{ab} ≠ ∅`: `π_3 = [{d, u_{ab}},\, u_{p_b d},\, S'_2,\, u_{p_b c}]`.
- Etapa 4 (`d`, ventana `a(d)`):
  - si `u_{cd} ≠ u_{ab}`: `π_4 = [u_{ab},\, u_{p_b d},\, u_{cd},\, S'_2,\, u_{p_b c}]`;
  - si `u_{cd} = u_{ab} ≠ ∅`: `π_4 = [u_{ab},\, u_{p_b d},\, S'_2,\, u_{p_b c}]`.

(En todas las etapas se omiten los puntos ausentes `∅`, y si `u_{cd} = ∅` la clase `{d, u_{cd}}` es `{d}` en `π_3` y desaparece en `π_4`.)

Verificamos las tres transiciones del Lema 4:
1. *`1 → 2` (ventana `a(p_b) ≥ μ`).*
   - El corte `A` (si `u_{ab} ≠ ∅`) coincide con `A + a(p_b)` menos `a(p_b)`.
   - El corte `v_2 = A + a(d) + a(u_{p_b d})` frente a `l_{1,2} = A + a(p_b) + a(d) + a(u_{p_a d})` da diferencia `a(p_b) + a(u_{p_a d}) − a(u_{p_b d}) ∈ (0, a(p_b)]`, porque `0 ≤ a(u_{p_a d}) ≤ a(u_{p_b d}) < μ ≤ a(p_b)`.
   - El corte `v_3 = v_2 + B` (si `u_{cd} ≠ ∅, u_{ab}`) frente a `l_{1,3} = l_{1,2} + B` da exactamente la misma diferencia (`B` se cancela).
   - Después de `l_{1,3}` (o `l_{1,2}` si `B = 0`), cada paso de `π_1` hasta `{c, u_{p_a c}}` pertenece a `S'_1` y tiene peso `< μ ≤ a(p_b)`. Por tanto, la unión de los intervalos `[l_{1,r} − a(p_b),\, l_{1,r}]` cubre sin huecos todo el intervalo continuo
     $$I = \big[\, A + a(d) + a(u_{p_a d}) + B,\;\; A + a(p_b) + a(d) + B + a(S') - a(u_{p_a c}) \,\big].$$
     Todo corte `v` de `π_2` posterior a `v_2` satisface `v ≥ v_2 + B ≥ A + a(d) + a(u_{p_a d}) + B` y `v ≤ \text{máx}(π_2) = A + a(d) + B + a(S') − a(u_{p_b c}) < A + a(p_b) + a(d) + B + a(S') − a(u_{p_a c})` (porque `a(u_{p_a c}) < μ ≤ a(p_b)`). Luego `v ∈ I`.
2. *`2 → 3` (ventana `a(c) ≥ a(d) ≥ μ`).*
   - Si `u_{cd} ≠ u_{ab}`: el corte `A` (si `u_{ab} ≠ ∅`) es idéntico (`0`); el corte `A + a(u_{p_b d})` (si `u_{p_b d} ≠ ∅`) difiere en `a(d) ∈ [0, a(c)]` de `A + a(d) + a(u_{p_b d})`; el corte tras `{d, u_{cd}}` y todos los cortes en `S'_2` son **idénticos** a los de `π_2` (`0`, cancelando `B` y `S'_2` por completo).
   - Si `u_{cd} = u_{ab} ≠ ∅`: el corte `A + a(d)` difiere en `a(u_{p_b d}) < μ ≤ a(c)` de `A + a(d) + a(u_{p_b d})`, y desde `u_{p_b d}` en adelante todos los cortes son idénticos a los de `π_2` (`0`).
3. *`3 → 4` (ventana `a(d)`).* Todo corte de `π_4` anterior a `u_{cd}` (o a `{d}`) es idéntico en `π_3` (`0`), y todo corte desde `u_{cd}` en adelante difiere exactamente en `a(d)`. ∎

---

#### Conclusión del Caso 2 (cierre completo del cuadrángulo)

Con el Lema Q-R y el `Teorema W2`, dividimos según `H = {u ∈ L : a(u) ≥ μ}` (ordenado `a(u_1) ≥ a(u_2) ≥ … ≥ μ` si `|H| ≥ 2`):

- **Subcaso 2a: `|H| ≤ 1`.**
  - Si `H = ∅`, aplicamos el Lema Q-R con `e_1 = {r_1, r_2}`, `e_2 = {r_3, r_4}`, `E = ∅`.
  - Si `H = {u_1}` y `u_1` pertenece a alguna recta `e_1` de `R`, aplicamos el Lema Q-R con `e_1`, su arista opuesta `e_2 = R ∖ e_1`, y `E = ∅`.
  - Si `H = {u_1}` y `u_1` es libre (no está en ninguna recta de `R`), aplicamos el Lema Q-R con `e_1 = {r_1, r_2}`, `e_2 = {r_3, r_4}` y `E = {u_1}`.

- **Subcaso 2b: `|H| = 2` y `u_1, u_2` están en aristas opuestas `e_1, e_2` de `R`.**
  Todo punto de `L ∖ {u_1, u_2}` pesa `< μ`. El Lema Q-R aplicado a `(e_1, e_2)` con `E = ∅` cierra este caso en 1 eje.

- **Subcaso 2c: todo otro caso con `|H| ≥ 2` (pelado en 3 ejes vía `Teorema W2`).**
  Fijamos `z = r_4` (peso `μ`). Buscamos una partición `{p_1, p_2, y} = {r_1, r_2, r_3}` y dos puntos distintos `u_R, u_L ∈ H ∖ {u_{p_1 p_2}}` tales que:
  $$\begin{aligned}
  u_R &\ne u_{p_1 z}, \qquad &u_{p_1 y} = \emptyset \text{ o } u_{p_1 y} = u_R \text{ o } a(u_{p_1 y}) \le a(u_R),\\
  u_L &\ne u_{p_2 z}, \qquad &u_{p_2 y} = \emptyset \text{ o } u_{p_2 y} = u_L \text{ o } a(u_{p_2 y}) \le a(u_L).
  \end{aligned} \tag{★}$$

  *Existencia de `(p_1, p_2, y, u_R, u_L)` cumpliendo `(★)`.*
  Entre los tres pares `{p_1, p_2} ⊂ {r_1, r_2, r_3}`, como `u_1` y `u_2` pertenecen cada uno a a lo sumo una arista del triángulo `{r_1, r_2, r_3}`, existe al menos un par `{p_1, p_2}` con `u_{p_1 p_2} ∉ {u_1, u_2}`.
  - *Caso (i): `{u_1, u_2}` cumple `(★)` para ese par `{p_1, p_2}`.* Listo.
  - *Caso (ii): ni `(u_R, u_L) = (u_1, u_2)` ni `(u_2, u_1)` cumple `(★)` para `{p_1, p_2}`.*
    Como `u_1` es máximo en `L`, `a(u_{p_i y}) ≤ a(u_1)` vale siempre; y `a(u_{p_i y}) ≤ a(u_2)` solo puede fallar si `u_{p_i y} = u_1`. Además `u_{p_1 z} ≠ u_{p_2 z}` y `u_{p_1 y} ≠ u_{p_2 y}` (pares de rectas concurrentes en `z ∉ L` o en `y ∉ L`).
    - Si `u_1 = u_{p_1 z}`, entonces `u_1 ≠ u_{p_2 z}`, `u_1 ≠ u_{p_1 y}` (pues `y ≠ z`) y `u_2 ≠ u_{p_1 z}`, luego `(u_2, u_1)` cumple `(★)`. Simétricamente si `u_1 = u_{p_2 z}`, `(u_1, u_2)` cumple `(★)`.
    - Si `u_1 ∉ {u_{p_1 z}, u_{p_2 z}}` y `u_1 ∉ {u_{p_1 y}, u_{p_2 y}}`, como `u_2` no puede igualar a la vez a `u_{p_1 z}` y `u_{p_2 z}`, al menos uno de `(u_1, u_2)` o `(u_2, u_1)` cumple `(★)`.
    - Por tanto, ambos órdenes solo fallan si `u_1 = u_{p_1 y}` y `u_2 = u_{p_2 z}` (o simétricamente `u_1 = u_{p_2 y}` y `u_2 = u_{p_1 z}`). En particular `u_1` y `u_2` pertenecen a las aristas opuestas `{p_1, y}` y `{p_2, z}` de `R`.

    Como no estamos en el Subcaso 2b, debe ser `|H| ≥ 3`; sea `u_3 ∈ H ∖ {u_1, u_2}` el tercer punto más pesado de `L`. Sean `{r_a, r_b} = {p_1, y}` y `r_c = p_2`, de modo que `u_1 = u_{r_a r_b}` y `u_2 = u_{r_c z}`.
    - Probamos `(p'_1, p'_2, y') = (r_a, r_c, r_b)` con `(u_R, u_L) = (u_1, u_3)`. Vale `u_{r_a r_c} ∉ {u_1}` (pues `r_c ≠ r_b`), `u_1 = u_{p'_1 y'} ≠ u_{p'_1 z}`, y `u_3 ≠ u_2 = u_{p'_2 z}`. Además `u_{p'_2 y'} = u_{r_c r_b} ∉ {u_1, u_2}` (pues `r_c ≠ r_a` y `r_b ≠ z`), luego `a(u_{p'_2 y'}) ≤ a(u_3)`. Esto solo falla si `u_3 = u_{r_a r_c}`.
    - Si `u_3 = u_{r_a r_c}`, cambiamos al otro par `(p''_1, p''_2, y'') = (r_b, r_c, r_a)` con `(u_R, u_L) = (u_1, u_3)`. Ahora `u_{r_b r_c} ∉ {u_1, u_3}` (pues `r_c ≠ r_a` y `r_b ≠ r_a`), `u_1 = u_{p''_1 y''} ≠ u_{p''_1 z}`, y `u_3 = u_{p''_2 y''} ≠ u_2 = u_{p''_2 z}`. Se cumple `(★)` sin excepciones.

  *Construcción del `Teorema W2` a partir de `(★)`.*
  Pelamos `p_1` y `p_2` (`K_0 = {u_{p_1 p_2}}`, `N'' = L ∪ {y, z}`). Sea `M = L ∖ {u_L, u_R}` en cualquier orden. Tomamos como `Γ''` la pila de 2 etapas sobre `N''` del `Teorema E3` borrando `y` y luego `z`:
  - Etapa 2 (`z`): `π_2 = [u_L,\, M,\, u_R]`, con `C_2 = a(y) + a(z)`, `f_2 = a(u_L)` y `u_2 = a(u_R)`.
  - Etapa 1 (`y`): mismo orden de `π_2`, reemplazando `u_{yz}` por `{z, u_{yz}}` (o insertando `{z}` entre `M` y `u_R` si `u_{yz} = ∅`), con `C_1 = a(y)`, `f_1 ≥ a(u_L)` y `u_1 ≥ a(u_R)`.

  Por el `Teorema E3`, `Γ''` es una pila anidada en 1 eje de `N''`. Verificamos las dos paredes:
  - *Pared `(W2-x)` (`E_{p_2}`).* En `N''`, el rayo `A_y = {y, u_{p_2 y}}` (peso `a(y) + a(u_{p_2 y})`), el rayo `A_z = {z, u_{p_2 z}}` y `K_0 = {u_{p_1 p_2}}` son distintos (pues `u_L ∉ {u_{p_1 p_2}, u_{p_2 z}}`). Colocamos `A_y` primero, luego `{u_L}` (si `u_L ≠ u_{p_2 y}`), después los demás rayos con `A_z` después de `{u_L}`, y `K_0` al final.
    - `M_1 = a(y) + a(u_{p_2 y})` es prefijo propio (`A_z` viene después). Por `(★)`, `a(u_{p_2 y}) ≤ a(u_L) ≤ f_1`, luego `C_1 ≤ M_1 ≤ C_1 + f_1`.
    - Si `a(u_{p_2 y}) ≥ μ = a(z)`: también `C_2 = a(y) + a(z) ≤ M_1 ≤ a(y) + a(z) + a(u_L) = C_2 + f_2`.
    - Si `a(u_{p_2 y}) < μ`: entonces `u_L ≠ u_{p_2 y}` (pues `a(u_L) ≥ μ`), de modo que `{u_L}` es el segundo rayo y `M_2 = a(y) + a(u_{p_2 y}) + a(u_L)` sigue siendo prefijo propio (`A_z` viene después, pues `u_L ≠ u_{p_2 z}`). Como `a(u_{p_2 y}) < a(z) ≤ a(u_L)`, resulta
      $$C_2 = a(y) + a(z) \le a(y) + a(u_L) \le M_2 = a(y) + a(u_{p_2 y}) + a(u_L) < a(y) + a(z) + a(u_L) = C_2 + f_2.$$
  - *Pared `(W2-z)` (`E_{p_1}`).* Exactamente simétrica poniendo `B_y = {y, u_{p_1 y}}` primero y `{u_R}` segundo (si `u_R ≠ u_{p_1 y}`), ya que `u_R ∉ {u_{p_1 p_2}, u_{p_1 z}}` y `{p_2} ∪ K_0` va último.

  El `Teorema W2` cierra el Caso 2 y completa la demostración del `Teorema L4`. ∎

**Corolario L4.** La Conjetura de Stanley vale sin computadora, para todo vector de pesos `a ∈ Z_{≥1}^m`:
1. en toda geometría de 11 puntos (`m = 11`) que posea una recta de tamaño `≥ 7`;
2. en toda extensión del plano de Fano (`PG(2,2)`) o del plano no-Fano obtenida agregando cualquier cantidad de puntos libres sobre una recta `L`;
3. en toda geometría de `≤ 10` puntos con recta de tamaño `≥ m − 4` (reemplaza sin cómputo esas geometrías del `Teorema D`).

---

## 5. Control independiente (`control_resultado2.py`)

El programa independiente `control_resultado2.py` (registro `control_resultado2.log`) verifica:
1. **Teoremas E1 y E2**: extensiones por puntos en posición general y puntos libres sobre `L` (tanto `(P1)` como `(P2)`, incluyendo Fano), con verificación del Lema 4 y construcción explícita de ideales de orden 3D puros frente a `H_N(y)` calculado por `H1` (`herramientas/RESULTADO.md`).
2. **Teoremas E3 y E4**: `|N ∖ L| ≤ 3`, `L_1 ∪ L_2` y `L_1 ∪ L_2 ∪ {z}` (`a(z) ≤ mín`), verificando Lema 4 e ideales 3D puros explícitos.
3. **Teorema L4 (verificación combinatoria exhaustiva sobre los 56 tipos)**: los 16 tipos de `K1` (con/sin `u_0`, `0..3` intersecciones `y_i`, con/sin puntos libres `F`) y los 40 tipos de cuadrángulo `Q` (todas las configuraciones de los 3 pares de aristas opuestas, con/sin puntos libres `F`), probados en **56.000** instancias aleatorias y adversarias (`1.000` por tipo, forzando `|H| ∈ {0, 1, 2, 3}`, aristas opuestas con pesos `10^4`, puntos libres pesados, etc.): **0 fallas**.
4. **Ideales de orden 3D puros explícitos para las 7 ramas del Teorema L4** (`K1-R`, `K1-W2`, `Quad-R-H0`, `Quad-R-H1free`, `Quad-R-H1`, `Quad-R-H2opp`, `Quad-W2`): construye el conjunto finito `Γ ⊂ N^3` completo (hasta ~30.000 monomios por ejemplo), verifica cierre por decremento en `x, y, z`, pureza en grado `a(N) − 3` e igualdad exacta `H_Γ(y) = H_N(y)` calculada directamente sobre todas las ternas no colineales de `N` (`H1`).
