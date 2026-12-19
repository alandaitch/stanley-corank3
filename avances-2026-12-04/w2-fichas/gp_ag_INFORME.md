# El hueco de CW: Teorema RS1, familia CW′ y dos ideas refutadas

Fecha: 4 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-04/w2-fichas/`. Archivos propios: prefijo `gp_ag_`.
Referencias: `RESULTADO.md` de esta carpeta (§6: Lema LD, Teorema H2, Teorema RS, Teorema CW). `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (Lema de cobertura). `R8` = `avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md` (Teorema W1).

**Nota del coordinador (4 de diciembre, después de la revisión de otra IA).** Informe de revisión: `revision_N_RP_G2.md`, sección "Cuarta revisión".
- Teoremas RS1 y CW′: el revisor los halló correctos. Controles propios: `1.500` pilas y `400` ideales en 3 ejes, `0` fallas.
- Corrección 1: la hipótesis (C) de RS1 es casi redundante. Con (H) equivale a pedir `a(u_s) ≤ a(r_{s+2})` solo cuando la recta `r_{s+1} r_{s+2}` es fantasma. La lectura de §2.3 que dice que `u_s` puede pesar hasta `a(D_{s+1})` es **falsa**.
- Corrección 2: CW′ necesita que queden al menos dos puntos de `L` en `N''`.
- Imprecisiones: citar el Lema LD por clase; aclarar si `h_1` y `h_2` siguen en CW′.
- El texto de abajo no fue modificado.

Lectura corta.
- **Probado:** Teorema RS1 (§2) y Teorema CW′ (§3).
- **Evidencia:** en el régimen donde CW fallaba, RS1 cubre casi todo sin buscar pilas (§4.2).
- **Refutado:** "RL vale para todo `σ`" y "toda etapa se puede cubrir hacia atrás" (§5).
- **Abierto:** RL y GP. El caso que resta tiene dos o más puntos de `R` más livianos que los puntos de `L` menos 1, o empates de `R` cargados (§6).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| RS1 | **Teorema RS1**: `σ = (r_1; resto decreciente)`, un punto `h ∈ L` de peso cualquiera, la clase de la ficha que muere al final. Hay pila `(P1)` si toda otra clase excede la ventana en a lo sumo 1 y vale una condición (C) | **Probado** (§2). Sin revisión de otra IA |
| CW′ | **Teorema CW′**: el Teorema CW vale con **cualquier** pila `(P1)` de `N''` como base, no solo con la pila H2 | **Probado** (§3): la prueba de CW solo usa las paredes de la base. Sin revisión de otra IA |
| HUECO | En el régimen donde CW falla, RS1 o CW′ con base RS1 dan certificado | **Evidencia** (§4.2): `1.600` instancias, `1.599` con CW, RS1 o CW′, `1` sin decidir por tope. Fuera de eso: una instancia con pila pero sin certificado explícito, y una sin decidir (§4.3) |
| RL∀ | "Con la hipótesis RL, todo orden `σ` tiene pila `(P1)`" | **Falso** (§5.1). Tres contraejemplos, confirmados por dos buscadores exhaustivos |
| PA | "Con la hipótesis RL, todo orden de la etapa `s + 1` tiene un orden de la etapa `s` que lo cubre" | **Falso** (§5.2). La búsqueda hacia atrás necesita elegir bien |
| RL | Conjetura RL | **Abierta**. RS1 la prueba si, con algún desempate, todo `u ∈ L` en una recta `r_s r_t` (`t ≥ s + 2`) cumple `a(u) ≤ a(r_{s+1}) − a(r_t) + 1`. Evidencia: `900` instancias, `897` con RS1 o CW′, `3` solo con pila hallada por búsqueda (§4.4) |
| GP | Conjetura GP | **Abierta**. Descripción del caso que resta en §6 |

## 1. Marco y notación

`N = L ∪ R`, rango 3, `L` una recta con al menos dos puntos, `R` sin ternas colineales. Pesos enteros positivos.
`σ = (r_1, …, r_k)` es un orden de `R`. La etapa `s` borra `r_s` de `N_s = N ∖ \{r_1, …, r_{s−1}\}`.
Las clases de la etapa `s` son las rectas por `r_s`, sin `r_s` y sin los puntos borrados. Cada clase tiene a lo sumo un punto de `L` y a lo sumo una ficha `r_t` con `t > s`.
`δ_s = a(r_{s+1})` es la ventana de la transición `s → s + 1`.
`D_s` es la clase de la etapa `s` que contiene a `r_{s+1}` (la ficha que muere). `u_s` es el punto de `L` de la recta `r_s r_{s+1}`, si existe. Entonces `D_s = \{r_{s+1}\} ∪ \{u_s\}`.
Para `h ∈ L`, `H_s` es la clase de `h` en la etapa `s`.

Herramientas.
- **Lema de cobertura** (`H4R` §1): el Lema 4 entre `π_s` y `π_{s+1}` equivale a: toda clase `X` de `π_s` con `a(X) > δ_s` tiene una **receptora** `X'` en `π_{s+1}` con `izq(X') ≤ izq(X)` y `der(X') ≤ der(X)`.
- **Lema LD** (`RESULTADO.md` §6.1): una clase con `a(X) = δ_s + 1` tiene receptora para cualquier `π_{s+1}`.

**Hecho P (punto puro).** Si existe `u_s`, en la etapa `s + 1` la clase de `u_s` es `\{u_s\}`.
*Prueba.* La recta `r_{s+1} u_s` es la recta `r_s r_{s+1}`. Sus puntos de `R` son `r_s` y `r_{s+1}`. En la etapa `s + 1` los dos ya no están. ∎

## 2. Teorema RS1

### 2.1 Enunciado

**Teorema RS1.** Sea `N = L ∪ R` como en §1. Sea `σ = (r_1, r_2, …, r_k)` con `r_1` cualquiera y `a(r_2) ≥ a(r_3) ≥ … ≥ a(r_k)`. Sea `h ∈ L`, o ningún punto.
Suponé, para cada `s ≤ k − 1`:
- **(H)** toda clase de la etapa `s` distinta de `H_s` y de `D_s` pesa a lo sumo `a(r_{s+1}) + 1`;
- **(C)** si `s + 1 < k`, `u_s` existe, `h ∉ D_s` y `h ∉ D_{s+1}`, entonces `a(u_s) ≤ a(D_{s+1})`.

Construcción de `π_s`:
- Caso A (`h ∉ D_s`, `s < k`): primero `H_s`, último `D_s`, el resto en cualquier orden.
- Caso B (`h ∈ D_s`, `s < k`, o bien `s = k`): primero `H_s`. Último `\{u_{s−1}\}`, si `s ≥ 2`, `u_{s−1}` existe y es distinto de `h`. El resto en cualquier orden.
Sin `h`, omití la regla "primero".
Entonces `(σ, π_1, …, π_k)` es una pila anidada en 1 eje con `(P1)`. Vale para todo `|L| ≥ 2`, todo `|R|`, todo patrón de fusiones y todo peso de `h` y de `r_1`.

### 2.2 Prueba

Fijá `s < k`, `δ = a(r_{s+1})`, `M = M_s` y `M' = M − δ`. Por el Lema de cobertura, basta dar una receptora a cada clase de `π_s` con peso mayor que `δ`.
Primero, dos hechos sobre `π_{s+1}`.
- (i) Su primera clase es `H_{s+1}`. En el caso A es la regla. En el caso B, `H_{s+1}` es `D_{s+1}` o la etapa `k`, y también va primera.
- (ii) Si `h ∉ D_s` y `u_s` existe, su última clase `Y` cumple `a(Y) ≥ a(u_s)`. Hay tres casos.
  - `s + 1 = k`: es el caso B en la etapa `k`. `Y = \{u_s\}`. Vale `u_s ≠ h` porque `h ∉ D_s`.
  - `s + 1 < k` y `h ∈ D_{s+1}`: caso B. `Y = \{u_s\}`, que es una clase por el Hecho P.
  - `s + 1 < k` y `h ∉ D_{s+1}`: caso A. `Y = D_{s+1}` y (C) da `a(Y) ≥ a(u_s)`.

Ahora las clases de `π_s`. Notá que `π_{s+1}` tiene al menos dos clases, porque `|L| ≥ 2`. Entonces su primera y su última clase son distintas.
1. **`H_s` con `h ∉ D_s`** (primera). Su ficha, si tiene, es `r_t` con `t ≥ s + 2`. Como `σ` decrece desde `r_2`, `a(r_t) ≤ a(r_{s+1}) = δ`. Entonces `a(H_s) − δ ≤ a(h)`.
   Receptora: `X' = H_{s+1}`, primera por (i). Vale `izq(X') = 0 = izq(H_s)`. `der(X') ≤ der(H_s)` equivale a `a(X') ≥ a(H_s) − δ`. Vale porque `a(X') ≥ a(h)`.
2. **`D_s` con `h ∈ D_s`** (primera). `a(D_s) − δ = a(h)`. Receptora: `H_{s+1}`, primera, de peso `≥ a(h)`. Igual que en 1.
3. **`D_s` con `h ∉ D_s`** (última). Si `u_s` no existe, `a(D_s) = δ` y no pide nada. Si existe, `a(D_s) − δ = a(u_s)`.
   Receptora: la última clase `Y` de `π_{s+1}`. Vale `der(Y) = 0 = der(D_s)`. `izq(Y) = M' − a(Y) ≤ M − a(D_s) = izq(D_s)` equivale a `a(Y) ≥ a(u_s)`. Es (ii).
4. **Cualquier otra clase**, incluida la última del caso B. Por (H) pesa a lo sumo `δ + 1`. Si pesa `δ + 1`, tiene receptora por el Lema LD.
El Lema de cobertura da el Lema 4 en cada transición. La pila borra solo `R`. Cada `N_s` tiene rango 3 porque contiene a `L` y a `r_s`. Lo que queda es `L`, de rango 2. ∎

### 2.3 Lecturas y corolarios

- **Contiene al Teorema RS.** Con `g = máx a(L) ≤ a(r_k)` y `a(r_t) − a(r_{t+1}) ≥ g`: una clase con ficha `r_t`, `t ≥ s + 2`, pesa `≤ a(r_{s+2}) + g ≤ δ`; una clase pura pesa `≤ g ≤ δ`; y `a(u_s) ≤ g ≤ a(r_{s+2}) ≤ a(D_{s+1})`. RS1 pide menos: la brecha basta que sea `a(u) − 1`, y solo para el punto `u` que está en esa recta. Además admite un punto `h` de peso cualquiera.
- **Contiene al caso de H2 con un solo punto pesado**, y lo amplía: el punto de `L` de cada recta `r_s r_{s+1}` puede pesar hasta `a(D_{s+1})`.
- **Forma explícita de (H).** Para `u ∈ L ∖ \{h\}`:
  - si `u` es puro en la etapa `s`: `a(u) ≤ a(r_{s+1}) + 1`;
  - si `u` está en la recta `r_s r_t` con `t ≥ s + 2`: `a(u) ≤ a(r_{s+1}) − a(r_t) + 1`.
  La recta `r_s r_{s+1}` no pide nada en (H). Eso es lo que agrega la regla "`D_s` al final".
- **El primer punto `r_1` no es nunca una ventana.** Conviene elegir `r_1` como el punto más liviano de `R`. Así un punto de `R` de peso chico no obliga a nada. Esto explica por qué RS1 cubre instancias con pesos de `R` desde 1 (§4).
- **Qué no cubre.** Empates o casi empates en `R` que cargan un punto de `L` pesado: si `u ∈ r_s r_t`, `t ≥ s + 2`, y `a(r_{s+1}) − a(r_t) ≤ a(u) − 2`, la clase de `u` excede la ventana en 2 o más. Ahí RS1 no dice nada. El orden de los empates es libre, y cambia qué recta es `r_s r_{s+1}`.

## 3. Teorema CW′: cualquier base `(P1)`

**Teorema CW′.** Tomá los datos del certificado CW de `RESULTADO.md` §6.8, con un cambio: en lugar de "todo punto de `L` fuera de `h_1, h_2, Z, X` pesa 1" y la pila H2, pedí que `N'' = N ∖ (Z ∪ X)` tenga **alguna** pila `(P1)` en 1 eje con orden `σ`. Sean `f_s` y `u_s` los pesos de la primera y de la última clase de su etapa `s`, y `C_s = a(r_1) + … + a(r_s)`.
Si valen (C1), (C2) y (C3) con esos `f_s` y `u_s`, entonces `h(N(a)^*)` es una O-sucesión pura.

*Prueba.* Es la prueba del Teorema CW palabra por palabra. Esa prueba usa de la base solo tres cosas:
- `Γ''` es un ideal de orden puro con la función de Hilbert de `N''`. Lo da el Teorema 1′ para toda pila anidada en 1 eje.
- La pila borra exactamente `R`. Entonces la etapa `s` ocupa la franja `C_{s−1} ≤ y < C_s` y `C_k = a(R)`.
- Las paredes. La escalera de la etapa `s` es la unión de los rectángulos `[0, l) × [0, m_s − l)` sobre los cortes `l`, con `m_s = m'' − C_s`. La pared `x = 0` es el rectángulo del menor corte: `z < m_s − f_s`. La pared `z = 0` es el del mayor corte: `x < m_s − u_s`. Esto vale para cualquier composición, no solo para la de H2.
Los pasos de las cadenas `X` y `Z` son el Teorema W1 de `R8` con esas paredes. ∎

Lectura. CW′ separa los dos mecanismos. Las cadenas de pelado quitan los puntos que molestan a la base. La base puede ser H2, RS1, LU, RS o una pila hallada por búsqueda. Con base RS1, los puntos de `L` con peso entre 2 y `ρ − 2` pueden quedarse en la base, si cumplen (H). Responde la meta (M3).

## 4. Controles

Todas las geometrías son las de `sondeo_general.py` (`GeoGen`, `config_al_azar`): `R` con `k` puntos en posición general, fusiones al azar de 2 o 3 rectas, posiciones ausentes y de 0 a 2 puntos libres. Toda pila se controla con `check_1axis` (Lema 4 y clases); con masa chica, además con `full_check_1axis` o `full_check_3axis` (ideal de orden, pureza y conteo contra `h`). Los dos verificadores son de otra IA.

### 4.1 Teorema RS1 (`gp_ag_rs1.py`)

- `python3 gp_ag_rs1.py control 1 1200` y `control 3 1000`: `k` de 3 a 7, pesos de `R` con muchos empates (`μ` de 2 a 12, rango `0, 2, 6` o `20`), `h` al azar o ninguno, órdenes del medio al azar.
  Cada instancia se lleva **al borde**: se sube el peso de cada punto de `L ∖ \{h\}` hasta que (H) o (C) dejaría de valer.
  `2.200` pilas, `0` fallas del Lema 4. `737` ideales `Γ` completos, `0` malos.
- Control negativo (`negativo 2 600`): se sube un punto de `L` una unidad más allá del borde. Fallan `205` de `600`. La hipótesis no sobra.
- Nota: la primera corrida dio fallas solo en instancias con `|L| = 1`, donde `L` no es una recta y el marco no aplica. El programa ahora exige `|L| ≥ 2`.

### 4.2 El hueco de CW

`gp_ag_cobertura.py`: mismo generador que el sondeo general de `RESULTADO.md` §6.9 (de 3 a 7 puntos de `L` con peso distinto de 1). Para cada instancia, en orden: CW; si no, RS1 (prueba todo `r_1`, hasta 50 desempates de `R` y todo `h`); si no, CW′ con base RS1; si no, buscador exhaustivo con tope de 30 s.
Cada pila RS1 hallada pasa `check_1axis` dentro del programa (un `assert`).

| `k` | Pesos de `R` | Pesos de los puntos pesados de `L` | Instancias | CW | RS1 | CW′ | Solo `(P1)` | Sin certificado | Tope |
|---|---|---|---|---|---|---|---|---|---|
| 4 | `1..20` | `2..4` | 300 | 272 | 28 | 0 | 0 | 0 | 0 |
| 5 | `1..20` | `2..4` | 300 | 223 | 77 | 0 | 0 | 0 | 0 |
| 6 | `1..20` | `2..4` | 200 | 127 | 69 | 3 | 0 | 0 | 1 |
| 5 | `1..30` | `2..4` | 200 | 109 | 91 | 0 | 0 | 0 | 0 |
| 5 | `1..20` | `2..8` | 200 | 190 | 9 | 1 | 0 | 0 | 0 |
| 5 | `1..9` | `2..9` | 200 | 200 | 0 | 0 | 0 | 0 | 0 |
| 6 | `1..30` | `2..30` | 200 | 200 | 0 | 0 | 0 | 0 | 0 |

Total: `1.600` instancias. CW `1.321`, RS1 `274`, CW′ `4`, tope `1`. Ninguna necesitó el buscador de pilas. La instancia del tope (`k = 6`) no tiene ninguno de los tres certificados y el buscador no terminó en 30 s: queda sin decidir.
Comparación con `RESULTADO.md` §6.9: en los regímenes `R` en `1..20`, `L` en `2..4`, la tabla vieja tenía `25` y `69` instancias "solo `(P1)`". Acá, con otras semillas y el mismo generador, las instancias sin CW de esos regímenes caen en RS1.
Las corridas con `k = 7` se cortaron a los 20 minutos (regla de la tarea): la búsqueda CW con 7 puntos es lenta. No hay datos de `k = 7` en esta tabla.

`gp_ag_cw_rs1.py`: solo instancias **sin** certificado CW. Busca CW′ con base RS1 y arma `Γ` en 3 ejes si la masa es `≤ 75`.

| `k` | Pesos de `R` | Pesos de los puntos pesados de `L` | Instancias sin CW | Con CW′ (base RS1) | `Γ` en 3 ejes | Malos |
|---|---|---|---|---|---|---|
| 4 | `1..20` | `2..4` | 300 | 300 | 284 | 0 |
| 5 | `1..20` | `2..4` | 300 | 299 | 146 | 0 |
| 6 | `1..20` | `2..4` | 200 | 200 | 25 | 0 |
| 5 | `1..30` | `2..4` | 200 | 199 | 19 | 0 |
| 5 | `1..20` | `2..6` | 200 | 200 | 53 | 0 |

Total: `1.200` instancias sin CW; `1.198` con CW′; `527` ideales `Γ` completos en 3 ejes, `0` malos. Las dos sin CW′ se examinan en `gp_ag_sin_cw2.py` y `gp_ag_sin_cw2.log` (§4.3).

`gp_ag_hueco.py` (instancias sin CW): RS1 sin pelado aplica en `60` de `60` con `k = 4` y en `40` de `40` con `k = 5`.

### 4.3 Instancias fuera de las tres familias

`gp_ag_cw_rs1.py` dejó 2 instancias sin CW ni CW′. `gp_ag_sin_cw2.py` las regenera y las examina. Registro: `gp_ag_sin_cw2.log`.
- Instancia 1 (`k = 5`): rectas `r_0r_1 ∩ r_2r_4`, `r_1r_3 ∩ r_0r_2`, `r_0r_4 ∩ r_1r_2`, `r_1r_4 ∩ r_0r_3`, `r_3r_4`, un punto libre. Pesos `r_0 = 13, r_1 = 1, r_2 = 1, r_3 = 6, r_4 = 19`; `L`: `2, 4, 3, 3, 3` y el libre `4`.
  RS1 no aplica con ningún `r_1`, desempate ni `h`. El buscador exhaustivo halla pila `(P1)` en `70` de los `120` órdenes.
  Patrón de esas pilas: el punto más pesado, `r_4`, se borra **al final** o casi. Su clase va en un extremo en todas las etapas y hace de ancla, como `h` en RS1. Los dos puntos de peso 1 se borran temprano. Las clases puras de peso 3 y 4 exceden ventanas de 1 en 2 o 3, y el orden las acomoda.
  Lectura: RS1 ancla en un punto de `L`. Esta instancia pide un ancla en una ficha pesada que vive hasta el final. No lo probé.
- Instancia 2 (`k = 5`, `R` en `1..30`; `gp_ag_sin_cw2b.py`, registro `gp_ag_sin_cw2b.log`): rectas `r_0r_3 ∩ r_2r_4`, `r_1r_4`, `r_1r_2 ∩ r_3r_4`, `r_0r_1`, `r_0r_4`, `r_0r_2` con punto en `L`; `r_1r_3` y `r_2r_3` sin punto en `L`; dos puntos libres.
  Pesos `r_0 = 29, r_1 = 1, r_2 = 1, r_3 = 12, r_4 = 23`; `L`: `4, 1, 3, 2, 4, 1` y libres `1, 3`.
  Sin CW, sin RS1, sin CW′ (búsqueda no exhaustiva). El buscador exhaustivo de pilas `(P1)` **no terminó** en 600 s. **Sin decidir.** Es candidata a contraejemplo de "CW o `(P1)`"; hace falta una corrida larga por la cola de la Mac.
- En las corridas RL de §4.4 hubo `3` instancias donde solo el buscador halló pila. El programa no guardó sus datos.
La instancia 1 **no** es un contraejemplo a "CW o `(P1)` cubren todo": tiene pila. La instancia 2 está sin decidir. Sí muestra que RS1 y CW′ no alcanzan solas.
Advertencia: la búsqueda de CW′ no es exhaustiva. Elige el conjunto pelado con una regla de punto fijo, prueba hasta 20 desempates y pela a lo sumo 6 puntos.

### 4.4 Conjetura RL (`gp_ag_rl.py`)

Pesos de `L` en `1..G`, de `R` en `G + 1 .. G + 1 + c`, con `G ∈ \{2, 3, 4, 6, 10\}` y `c ∈ \{0, 1, 2, 5, 15\}` (muchos empates exactos). `k` de 4 a 7.

| Corrida | Instancias | RS1 | CW′ | Solo `(P1)` | Sin pila | Tope |
|---|---|---|---|---|---|---|
| `gp_ag_rl.py 51 300 6` | 300 | 240 | 60 | 0 | 0 | 0 |
| `gp_ag_rl.py 52 600 7` | 600 | 432 | 165 | 3 | 0 | 0 |

Total: `900` instancias RL, `897` con certificado explícito (RS1 o CW′) y `3` donde solo el buscador halló pila. Ninguna sin pila.

## 5. Ideas que fallaron

### 5.1 "RL vale para todo orden `σ`" es falso

Motivo de la idea: en las instancias del hueco, casi todo `σ` tiene pila. En `gp_ag_hueco.py` con `k = 4`, el `99,0 %` de los `σ` probados tiene pila; con `k = 5`, el `94,9 %` (mínimo `0,58` por instancia).
`gp_ag_todo_sigma.py` (30 o menos `σ` al azar por instancia RL): `1.145` instancias decididas; en `1.142` todos los `σ` probados tienen pila. En `3` hay un `σ` sin pila.
Los tres casos están en `gp_ag_contra_sigma.py` y `gp_ag_contra_sigma.log`. Son cuadrángulos tipo Fano (`k = 4`, tres puntos de fusión, sin puntos libres). Ejemplo:
- rectas `r_1 r_2 ∩ r_0 r_3 = u_0`, `r_1 r_3 ∩ r_0 r_2 = u_1`, `r_0 r_1 ∩ r_2 r_3 = u_2`;
- pesos `r_0 = 6, r_1 = 13, r_2 = 7, r_3 = 5`; `u_0 = 3, u_1 = 2, u_2 = 4`. Vale RL: `4 < 5`;
- `σ = (r_0, r_3, r_2, r_1)` no tiene pila `(P1)`. Lo confirman `search_sigma` (otra IA) y una búsqueda completa propia (`gp_ag_familias.buscar`, familia "libre"), escrita sin usar la poda de la otra.
- Los otros `23` órdenes sí tienen pila, y RS1 aplica.
Consecuencia: una prueba de RL tiene que elegir `σ`. El orden decreciente desde `r_2` de RS y RS1 no es un capricho.

### 5.2 "Toda etapa `s + 1` se puede cubrir" es falso

Idea: si para todo orden `π_{s+1}` existiera un `π_s` que lo cubre, la búsqueda hacia atrás nunca fallaría.
`gp_ag_paso_atras.py 1 200 6`: `2.343` pares (etapa, orden al azar de la etapa siguiente) con `σ` al azar; `2.337` se cubren y `6` no.
Ejemplo: clases de la etapa `s` con pesos `6, 2, 6, 2` y ventana `4`; orden siguiente con pesos `1, 2, 2, 7`. Sus cortes `1, 3, 5` piden cortes en `[1, 5]`, `[3, 7]` y `[5, 9]`, y ningún orden de `6, 2, 6, 2` los da.
Lectura: los órdenes malos ponen arena liviana en un extremo y una ficha pesada al lado. Una prueba hacia atrás necesita una familia invariante de órdenes.

### 5.3 Reglas fijas sin hipótesis de empates

`gp_ag_candidatas.py` y `gp_ag_cand2.py`: con `σ` decreciente, `D_s` al final y el medio ordenado por peso de ficha decreciente, la regla falla en `14` de `500` instancias RL para todo `r_1`. Con fichas en orden `r_k, …, r_{s+1}` y las clases puras primero (`gp_ag_cand3.py`), falla en `1` de `200` para todo `σ`. Ninguna regla fija sin condición sobre los empates sobrevivió.
`gp_ag_familias.py`: restringir las fichas a un orden fijo (`r_k … r_{s+1}` o `r_{s+1} … r_k`) y dejar libre solo la arena da pila en todos los casos decididos donde el `σ` elegido tiene alguna (`115` y `138` instancias; `34` y `11` cortadas por tope). Es evidencia débil de que alcanza con mover la arena, pero el tope corta mucho.

## 6. Qué queda abierto

- **Conjetura RL.** Sigue abierta. RS1 la prueba bajo la condición de empates de §2.3. El caso que falta: un bloque de empates (o casi empates) de `R` donde varias rectas internas del bloque llevan puntos de `L` de peso `≥` brecha `+ 2`. Ahí varias clases exceden la ventana en 2 o más a la vez. En `900` instancias RL, solo `3` cayeron fuera de RS1 y CW′.
- **Conjetura GP.** En los sondeos de §4.2, CW, RS1 o CW′ dieron certificado salvo una instancia cortada por tope. No hay prueba de que cubran todo.
- **Descripción del caso que resta (meta M4).** Las dos instancias de §4.3 tienen la misma forma:
  - **dos** puntos de `R` de peso 1 (RS1 neutraliza solo uno, como `r_1`);
  - puntos de `L` de peso 3 o 4, que exceden en 2 o más las ventanas de peso 1;
  - un punto de `R` mucho más pesado que el resto.
  Las pilas halladas borran los puntos livianos de `R` temprano y el pesado al final, con su clase en un extremo.
- **Conjetura FA (ancla en una ficha), formulada y no verificada.** Sea `r_*` el punto más pesado de `R`. Hay pila `(P1)` con `r_*` último en `σ`, la clase de `r_*` primera en cada etapa, y la ficha que muere última, si toda otra clase pesa a lo sumo la ventana más 1 o es una clase pura de `L` ubicable en la cola de puntos puros. La prueba de RS1 se adapta al ancla (la clase de `r_*` cambia de punto de `L` entre etapas; hace falta `a(H_s) − δ_s ≤ a(H_{s+1})`). La parte "cola de puntos puros" es la idea del Hecho P y no está escrita. Es el próximo paso concreto.
- **Base con dos extremos.** Una base con dos puntos pesados de `L` y la ficha que muere al final no sale directo: la receptora de `D_s` usa la última clase de la etapa siguiente, y la clase de `h_2` también la quiere. La cola de puntos puros del Hecho P es una salida posible: `\{u_s\}` última en la etapa `s + 1` es receptora exacta de `D_s`. Funciona mientras esos puntos sigan puros. No lo probé.
- **Revisión.** RS1 y CW′ no tienen revisión de otra IA. La prueba de CW′ depende del Teorema W1 (`R8`, otra IA) y del Teorema CW (`RESULTADO.md`, sin revisión).

## 7. Cómo correr

```
python3 gp_ag_rs1.py control 1 1200        # Teorema RS1 en el borde; ideales completos
python3 gp_ag_rs1.py negativo 2 600        # control negativo
python3 gp_ag_cobertura.py 42 300 5 20 4   # CW, RS1, CW', buscador
python3 gp_ag_cw_rs1.py 33 300 5 20 4      # CW' con base RS1 en el hueco; Gamma en 3 ejes
python3 gp_ag_rl.py 51 300 6 30            # Conjetura RL
python3 gp_ag_contra_sigma.py              # contraejemplos de §5.1
python3 gp_ag_paso_atras.py 1 200 6        # §5.2
python3 gp_ag_sin_cw2b.py                  # §4.3, instancia 2
```
Registros: `gp_ag_cobertura.log`, `gp_ag_cw_rs1.log`, `gp_ag_rl.log`, `gp_ag_todo_sigma.log`, `gp_ag_contra_sigma.log`, `gp_ag_sin_cw2.log`, `gp_ag_sin_cw2b.log`, `gp_ag_hueco_k4.log`, `gp_ag_hueco_k5.log`.
Programas exploratorios sin resultado citado como teorema: `gp_ag_candidatas.py`, `gp_ag_cand2.py`, `gp_ag_cand3.py`, `gp_ag_familias.py`, `gp_ag_patrones.py` (con `gp_ag_patrones_*.json`), `gp_ag_paso_atras2.py`.
