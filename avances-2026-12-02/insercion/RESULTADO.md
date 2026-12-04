# Lema de inserción: puntos privados en el modelo de fichas

Fecha: 3 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-02/insercion/`.
Referencia: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (Lema de fichas, condición `(F)`, Lema de cámara, Conjetura G).

## 0. Estados

Leé esta tabla con cuidado. Distingue lo probado de lo que solo tiene evidencia.

| # | Enunciado | Estado |
|---|---|---|
| INS | **Lema de inserción**: insertar un punto privado en su rango de peso conserva `(F)` y `(NA)` | **Probado sin computadora** (§2). Una IA revisora no halló errores ni contraejemplos; sus correcciones de redacción están aplicadas (§8) |
| G1 | **Teorema G1**: `R` en posición general con una sola fusión, de dos rectas. Conjetura A literal para todo `|R|`, todo `|L|` y todo peso | **Probado sin computadora** (§3). Revisado por la misma IA: sin errores |
| NUC | **Teorema del núcleo**, con el Lema de transporte: alcanza una fila insertable por órbita de órdenes | **Probado sin computadora** (§4). Revisado por otra IA en `revision_NUC.md`: sin errores; correcciones aplicadas |
| T2 | Filas insertables en cada cámara para los núcleos de dos fusiones con a lo sumo 6 puntos fusionados, y para una fusión triple | **Cómputo simbólico exacto**, con las tablas verificadas por un programa independiente (§5) |
| T2b | Núcleos de 7 y de 8 puntos fusionados (`n7`, `d8`): fila insertable en cada cámara | **Cómputo simbólico exacto**, con las tablas verificadas por un programa independiente (§5) |
| G2 | **Teorema G2**: `R` en posición general con a lo sumo 2 fusiones, cada una de dos rectas. Conjetura A literal para todo `|R|`, todo `|L|` y todo peso | **Probado** (§4): Teorema T de `H4R`, G1, INS, NUC y las tablas de §5 (cómputo exacto, verificadas por un programa independiente). La prueba por casos y el transporte entre núcleos fueron revisados el 4 de diciembre por otra IA: correctos (§8). No cubre fusiones de tres rectas |
| D | **Teorema D**: cualquier cantidad de fusiones de dos rectas sobre cuádruplas disjuntas. Conjetura A literal, todo `|R|` | **Probado** por otra IA (`disjuntas_INFORME.md`), con revisión adversarial y control por cómputo de una tercera (`revision_DISJ.md`): sin errores. El texto tenía una frase falsa, ya corregida. Ver §9 |
| EV | Prueba de extremo a extremo: fila de la tabla, inserción de 0 a 5 puntos privados, chequeo de `(F)` | **Evidencia**: `5.400` instancias con `|R| ≤ 13`, `0` fallas. Controles negativos: sin `(NA)` fallan `264` de `600` y `50` de `600` |

Lectura corta.
- La Conjetura G de `H4R` pide una solución de `(F)` para `R` en posición general con a lo sumo 2 fusiones y todo `|R|`.
- `H4R` la tiene hasta `|R| = 7`, por tablas.
- Acá aparece un mecanismo para todo `|R|`: los puntos sin fusiones entran de a uno, cada uno en su rango de peso.
- Con INS, la conjetura queda reducida a una lista finita de núcleos. Los de fusiones de dos rectas están resueltos. Los de fusiones de tres rectas siguen abiertos (§9).
- Todo es Conjetura A literal: pilas en 1 eje con `(P1)`.

**Sobre los controles.** Los programas de búsqueda de §5 y de §6 los escribí yo, con una misma lectura de las condiciones. Que coincidan entre sí no es un control.
Los controles independientes son tres: el verificador de tablas de §5, la revisión de §8 y la revisión de §4 en `revision_NUC.md`. Los tres son de otras IA. Ningún humano revisó nada.

---

## 1. Definiciones

Uso las definiciones de `H4R` §2: `N = L ∪ R`, orden `σ = (r_1, …, r_n)` de `R`, orden total `ω` de las posiciones.
`R` está en posición general: las rectas de `R` son los pares.
`pos(x, y)` es la posición de la recta `{x, y}`. `pos_s(t) = pos(r_s, r_t)` es la posición de la ficha `r_t` en la etapa `s`.
Para un segmento inicial `P` de `ω`:
$$D_s(P) = \sum_{t > s,\ pos_s(t) ∈ P} a(r_t) − \sum_{t > s+1,\ pos_{s+1}(t) ∈ P} a(r_t).$$
`(F)` pide `0 ≤ D_s(P) ≤ a(r_{s+1})` para todo `s` y todo `P`.

**Punto privado.** Un punto `e ∈ R` es privado si ninguna recta por `e` está en una fusión.
Es decir: para todo `x ∈ R ∖ e`, la posición `pos(e, x)` no es la posición de ninguna otra recta de `R`.

**Ancla.** En la transición `s → s + 1`, el ancla de la ficha `r_t` (`t > s + 1`) es `pos_s(t)`: donde está antes de moverse.
`S_s(t)` es el segmento inicial formado por las posiciones anteriores al ancla.

**Condición (NA) en el hueco `s`.** Para toda ficha `t > s + 1`:
$$D_s(S_s(t)) + a(r_t) ≤ a(r_{s+1}). \tag{NA}$$

**Solución insertable.** Sea `m` el largo de `σ`. Una pareja `(σ, ω)` es insertable para los pesos `a` si cumple `(F)` y cumple `(NA)` en todos los huecos `s = 1, …, m − 1`.

**Hecho 1 (cuándo (NA) es automática).** Si ninguna ficha llega al ancla `pos_s(t)` en la transición `s → s + 1`, entonces `(NA)` vale para `t`.
*Prueba.* Sea `P = S_s(t) ∪ {pos_s(t)}`. En esa posición sale `r_t` y no llega nadie. Luego `D_s(P) = D_s(S_s(t)) + a(r_t)`, y `(F)` da `D_s(P) ≤ a(r_{s+1})`. ∎

**Hecho 2.** Una ficha `t''` llega al ancla de `t` solo si `pos(r_s, r_t) = pos(r_{s+1}, r_{t''})`. Es una fusión entre las rectas `{r_s, r_t}` y `{r_{s+1}, r_{t''}}`.
Entonces `(NA)` solo puede fallar en un hueco cuyos dos puntos están en una misma fusión, en pares distintos, con sus dos compañeros todavía vivos.

**Hecho 3 (la ficha que muere).** Sea `S` el segmento anterior a `pos_s(s+1)`. Entonces `D_s(S) = 0`.
*Prueba.* Ninguna ficha llega a `pos_s(s+1)`: una recta `{r_{s+1}, r_{t''}}` comparte el punto `r_{s+1}` con `{r_s, r_{s+1}}` y no puede tener la misma posición.
Como en el Hecho 1, `D_s(S) + a(r_{s+1}) ≤ a(r_{s+1})`. Además `D_s(S) ≥ 0`. ∎

---

## 2. Lema de inserción

**Datos.** `e` es un punto privado de `R`. `R' = R ∖ e` y `N' = N ∖ e`.
`(σ', ω')` es una solución de `(F)` para `N'`, con `σ' = (r_1, …, r_n)`.
Las posiciones `f_x := pos(e, x)`, con `x ∈ R'`, son **nuevas**: en `N'` no tienen fichas en ninguna etapa. Sacalas de `ω'`.
Fijá `j` con `1 ≤ j ≤ n`.

**Construcción.**
- `σ = (r_1, …, r_j, e, r_{j+1}, …, r_n)`.
- `ω` es `ω'` con estos agregados:
  - el bloque `B = (f_{r_1}, f_{r_2}, …, f_{r_j})` al principio de todo;
  - para cada `t > j`, la posición `f_{r_t}` inmediatamente antes del ancla `pos'_j(t) = pos(r_j, r_t)`.
- Las anclas `pos'_j(t)`, con `t > j`, son distintas dos a dos: son rectas distintas por `r_j`. La construcción no es ambigua.

**Hipótesis.**
- (I1) `a(e) ≤ a(r_i)` para `2 ≤ i ≤ j`.
- (I2) `a(e) ≥ a(r_t)` para `t > j`.
- (I3) Si `j < n`: `(σ', ω')` cumple `(NA)` en el hueco `j`.

**Lema INS.** Con (I1), (I2) e (I3), la pareja `(σ, ω)` cumple `(F)` para `N`.
Si además `(σ', ω')` es insertable, `(σ, ω)` es insertable.

*Prueba de `(F)`.* Las etapas de `σ` son: las etapas `i ≤ j` de `σ'` con la ficha `e` agregada en `f_{r_i}`; la etapa de `e`, con cada ficha `r_t` (`t > j`) en `f_{r_t}`; y las etapas `i > j` de `σ'`, sin cambios.
Un segmento inicial `P` de `ω`, cortado con las posiciones viejas, es un segmento inicial de `ω'`. Escribo `D'` para las cantidades de `(σ', ω')`.

*(T1) Transición `r_i → r_{i+1}`, con `i < j`.* La ficha `e` pasa de `f_{r_i}` a `f_{r_{i+1}}`, que son vecinas dentro de `B`.
Su aporte es `a(e)` si `P` termina exactamente en `f_{r_i}`, y `0` si no.
Si `P` termina en `f_{r_i}`, no contiene posiciones viejas: `D(P) = a(e) ≤ a(r_{i+1})` por (I1).
Si no, `D(P) = D'_i(P ∩ \text{viejas})`, y vale `(F)` de `σ'`. Las posiciones nuevas intercaladas junto a las anclas no llevan fichas en estas etapas.

*(T2) Transición `r_j → e`.* Muere `e` en `f_{r_j}`, la última posición de `B`. Cada ficha `r_t` (`t > j`) pasa de su ancla a `f_{r_t}`, que está justo antes.
Si `P` no contiene a `f_{r_j}`, es una parte de `B` sin fichas: `D(P) = 0`.
Si `P` contiene a `B`: `D(P) = a(e) − a(r_t)` cuando `P` termina exactamente en `f_{r_t}`, y `D(P) = a(e)` en los demás casos.
Por (I2), `0 ≤ D(P) ≤ a(e)`.

*(T3) Transición `e → r_{j+1}`.* Muere `r_{j+1}` en `f_{r_{j+1}}`. Cada ficha `r_t` (`t > j + 1`) pasa de `f_{r_t}` a `pos'_{j+1}(t)`.
Comparo con la transición `r_j → r_{j+1}` de `σ'`. La única diferencia es que cada ficha sale de `f_{r_t}` y no de su ancla. Entonces
$$D(P) = D'_j(P) + \sum_{t ≥ j+1} a(r_t)\,[P \text{ termina exactamente en } f_{r_t}].$$
En esta fórmula y en lo que sigue, `D'_j(P)` abrevia `D'_j(P ∩ \text{viejas})`.
Si `P` no termina en ninguna `f_{r_t}` con `t ≥ j + 1`, entonces `D(P) = D'_j(P) ∈ [0, a(r_{j+1})]`. Esto incluye el caso en que `P` termina dentro de `B`: ahí `P` no tiene posiciones viejas y `D(P) = 0`.
Si `P` termina en `f_{r_t}`, las posiciones viejas de `P` son las anteriores al ancla de `t`: entre `f_{r_t}` y su ancla no hay ninguna posición. Luego `P ∩ \text{viejas} = S_j(t)` y `D(P) = D'_j(S_j(t)) + a(r_t) ≥ 0`.
- Para `t > j + 1`: (I3) da `D(P) ≤ a(r_{j+1})`.
- Para `t = j + 1`: el Hecho 3 da `D'_j(S) = 0`, y `D(P) = a(r_{j+1})`.

*(T4) Transiciones `r_i → r_{i+1}`, con `i > j`.* Son las de `σ'`. Las posiciones nuevas no tienen fichas.

Caso `j = n`: `e` va último. Solo hay transiciones (T1) y la última, donde muere `e`: `D(P) = a(e)[f_{r_n} ∈ P]`. No hace falta (I3). ∎

*Prueba de que `(σ, ω)` sigue insertable.* Reviso `(NA)` en cada hueco de `σ`.
- **Hueco `(r_i, r_{i+1})`, con `i < j`.** Para una ficha vieja `t`, el segmento `S_i(t)` contiene todo `B`. El aporte de `e` es `0` y la condición es la de `σ'`.
  Para la ficha `e`: su ancla es `f_{r_i}` y el segmento anterior no tiene fichas. La condición es `a(e) ≤ a(r_{i+1})`, que es (I1).
- **Hueco `(r_j, e)`.** Para `t > j`, el segmento anterior al ancla termina en `f_{r_t}`. Por (T2), `D = a(e) − a(r_t)`. La condición es `a(e) ≤ a(e)`.
- **Hueco `(e, r_{j+1})`.** El ancla de `t > j + 1` es `f_{r_t}`. El segmento anterior a `f_{r_t}` no termina en ninguna `f_{r_{t'}}` con `t' ≥ j + 1`: la posición que sigue a cada `f_{r_{t'}}` es su ancla vieja.
  (Puede terminar en `f_{r_j}`, la última de `B`, si el ancla de `t` es la primera posición vieja. Entonces los dos lados valen `0`.) Por (T3), `D = D'_j(S_j(t))`.
  La ficha `r_{j+1}` muere en esta transición y no necesita condición.
  La condición es `(NA)` de `σ'` en el hueco `j`.
- **Hueco `(r_i, r_{i+1})`, con `i > j`.** Es el de `σ'`. ∎

**Corolario (rango).** Sea `(σ', ω')` insertable, con `a(r_2) ≥ a(r_3) ≥ … ≥ a(r_n)`. Insertá `e` en su rango: después de los `r_i` con `i ≥ 2` más pesados que `e`, y antes de los más livianos.
Valen (I1), (I2) e (I3). El resultado es insertable y conserva la forma "primer punto libre, resto decreciente". El punto `e` nunca va primero.
- **Repetición.** Un punto privado sigue siendo privado en todo subconjunto de `R` que lo contenga. Entonces se puede insertar otro punto privado, y otro. Cualquier orden de inserción da una fila válida.
- La fila final sí depende del orden de inserción: órdenes distintos dan `ω` distintos. Todos sirven.
- **Cámaras.** La construcción depende solo de `j`, y `j` depende solo del orden de los pesos. Fijado un orden total de todos los puntos, la fila final es fija.
  Si la fila de partida es insertable en toda la cámara cerrada de su orden, la fila final es insertable en toda la cámara cerrada del orden total. Con empates, elegí cualquier orden estricto que refine los pesos.

Casos ya conocidos.
- `j = n` es el Lema de absorción de `H4R` §3.
- Sin fusiones, toda solución es insertable (Hechos 1 y 2). Empezando con dos puntos e insertando el resto, sale una versión del Teorema T de `H4R`: un orden `ω` válido, que no es necesariamente el de `H4R`.

---

## 3. Teorema G1: una fusión, todo `|R|`

**Teorema G1.** Sea `N = L ∪ R` con `R` en posición general y exactamente una fusión, de dos rectas: `{p, q}` y `{r, s}` comparten la posición `A`, y ninguna otra recta de `R` pasa por `A`.
Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)`, para todo `|R|`, todo `|L|` y todo vector de pesos.

*Construcción.* Nombrá los cuatro puntos de la fusión de modo que `q` sea el más pesado de los cuatro, `p` su pareja, y `a(r) ≥ a(s)`.
- `σ` empieza con `p`. Después van todos los demás puntos de `R`, por peso decreciente.
- Núcleo: `σ' = (p, q, r, s)` y `ω' = (u_{ps}, u_{qs}, A, u_{qr}, u_{pr})`.
- Los demás puntos son privados. Entran con el Corolario de rango.

*Prueba.* Verifico que el núcleo cumple `(F)` cuando `a(q) ≥ a(r) ≥ a(s)`. El peso `a(p)` no aparece.
- Etapa `p`: `q` en `A`, `r` en `u_{pr}`, `s` en `u_{ps}`. Etapa `q`: `r` en `u_{qr}`, `s` en `u_{qs}`. Etapa `r`: `s` en `A`.
- Transición `p → q` (muere `q` en `A`). Sobre los cinco segmentos iniciales, `D` vale `a(s)`, `0`, `a(q)`, `a(q) − a(r)`, `a(q)`. Todos están en `[0, a(q)]`.
- Transición `q → r` (muere `r` en `u_{qr}`): `D` vale `0`, `a(s)`, `0`, `a(r)`, `a(r)`. Todos están en `[0, a(r)]`.
- Transición `r → s` (muere `s` en `A`): `D` vale `0`, `0`, `a(s)`, `a(s)`, `a(s)`.

El núcleo es insertable. Por el Hecho 2, `(NA)` solo puede fallar en un hueco con dos puntos de la fusión en pares distintos y sus compañeros vivos.
- Hueco `(p, q)`: son del mismo par.
- Hueco `(q, r)`: el compañero `p` de `q` ya murió.
- Hueco `(r, s)`: son del mismo par.

Por el Hecho 1, `(NA)` vale en los tres huecos. El Corolario de rango inserta todos los puntos privados. El Lema de fichas de `H4R` da la pila. ∎

Control: `insercion.py`. `4.000` configuraciones al azar con `4 ≤ |R| ≤ 12` y cuatro familias de pesos. `(F)` exacto en todas. `0` fallas.

---

## 4. Teorema del núcleo

Un **núcleo** es una configuración `C`: un conjunto de puntos en posición general con su patrón de fusiones.

**Lema de transporte.** Sean `C` y `C'` dos núcleos y `g : C → C'` una biyección que lleva los grupos de fusión de `C` exactamente a los de `C'`. El caso `C = C'` es el de un automorfismo.
Sea `(σ, ω)` una fila de `C` insertable en la cámara cerrada de un orden de pesos `o`. Entonces `(gσ, gω)` es una fila de `C'` insertable en la cámara cerrada del orden `g·o`. El orden `g·o` pone `gx` antes que `gy` si `o` pone `x` antes que `y`. La forma "primer punto libre, resto decreciente" se conserva.

*Prueba.* Dos rectas tienen la misma posición si y solo si están en un mismo grupo. Como `g` conserva los grupos, induce una biyección de las posiciones: `g·pos(x, y) = pos(gx, gy)`.
`gσ` es `σ` con cada punto cambiado por su imagen. `gω` es `ω` con cada posición cambiada por su imagen.
Dado un vector `a'` en la cámara cerrada de `g·o`, definí `a = a' ∘ g`, es decir `a(x) = a'(gx)`. Está en la cámara cerrada de `o`. Cada término de `D_s` se conserva: `a'(g r_t)[pos(g r_s, g r_t) ∈ gP] = a(r_t)[pos(r_s, r_t) ∈ P]`.
Luego `D_s` de `(gσ, gω)` sobre `gP` con pesos `a'` es `D_s` de `(σ, ω)` sobre `P` con pesos `a`. `(F)` y `(NA)` se transportan término a término. ∎

**Teorema NUC.** Sea `C` un núcleo no vacío. Suponé que, para un orden de pesos por cada órbita del grupo de automorfismos de `C`, hay una fila insertable de la forma "primer punto libre, resto decreciente", válida en toda la cámara cerrada de ese orden. El peso del primer punto es libre.
Sea `N = L ∪ R` con `R` en posición general y `R = C ∪ Q`, donde todo punto de `Q` es privado. En particular, `C` contiene todos los puntos que están en alguna fusión.
El patrón de fusiones de `C` dentro de `N` no depende de `Q`.
Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)`, para todo peso, todo `|Q|` y todo `|L|`.

*Prueba.* Elegí un orden estricto `o` que refine los pesos de `C`. Hay un automorfismo `h` con `h·o` en la tabla. Sea `(σ, ω)` la fila de `h·o`.
El Lema de transporte con `g = h^{-1}` da una fila insertable en la cámara cerrada de `o`. Los pesos están en esa cámara, también si hay empates.
Insertá los puntos de `Q` con el Corolario de rango. Las posiciones de las rectas por puntos de `Q` y los puntos libres de `L` quedan fuera del `ω` del núcleo: las primeras entran por la construcción de INS, y los segundos van en cualquier lugar.
El Lema de fichas de `H4R` da la pila. Su condición `(F)` no usa los pesos de `L`. ∎

**Teorema G2.** Sea `N = L ∪ R` con `R` en posición general y a lo sumo 2 fusiones, cada una de exactamente dos rectas.
Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)`, para todo `|R|`, todo `|L|` y todo vector de pesos.

*Prueba.* Por casos.
- **Sin fusiones.** Es el Teorema T de `H4R` §3. Incluye todo `|R| ≤ 3`. No usa NUC: no hay núcleo.
- **Una fusión.** Es el Teorema G1.
- **Dos fusiones.** Sea `C` el conjunto de los puntos que están en alguna recta fusionada. Los demás puntos son privados.
  Las dos fusiones son dos puntos distintos de `L`. Una recta tiene una sola posición. Entonces las cuatro rectas son distintas.
  Sean `{e_1, e_2}` y `{f_1, f_2}` las rectas de cada fusión. Dentro de una fusión los dos pares son disjuntos.
  Sea `M_{ij} = |e_i ∩ f_j|`. Vale `0` o `1`, porque dos rectas distintas comparten a lo sumo un punto.
  Cada `1` identifica un punto de `e_i` con uno de `f_j`. Dos `1` en una fila usan los dos puntos de `e_i`, porque `f_1 ∩ f_2 = ∅`. Igual por columnas.
  Entonces `M` fija a `C` salvo isomorfismo, y `|C| = 8` menos la cantidad de unos.
  Salvo permutar filas, permutar columnas y trasponer, `M` tiene: 0 unos (`d8`); 1 (`n7`); 2 en una fila (`n6a`); 2 en diagonal (`n6b`); 3 (`n5`); 4 (`paralelogramo`).
  Son los 6 núcleos de la tabla de abajo, sin repetidos.
  Un isomorfismo lleva `C` a uno de ellos, y el Lema de transporte trae sus filas. Las tablas de §5 dan una fila insertable por órbita. Aplicá NUC. ∎

Con a lo sumo 2 fusiones de dos rectas, los puntos en fusiones son a lo sumo 8. Los núcleos sin puntos privados son, salvo isomorfismo:

| Núcleo | Puntos | Fusiones |
|---|---|---|
| `una` | 4 | `01\|23` |
| `paralelogramo` | 4 | `01\|23`, `02\|13` |
| `n5` | 5 | `01\|23`, `02\|14` |
| `n6a` | 6 | `01\|23`, `02\|45` |
| `n6b` | 6 | `01\|23`, `04\|25` |
| `n7` | 7 | `01\|23`, `04\|56` |
| `d8` | 8 | `01\|23`, `45\|67` |

---

## 5. Filas insertables por cómputo

`insertable.py` busca, para cada orden de pesos de un núcleo, una fila `(σ, ω)` insertable en toda la cámara.
Cada condición de `(F)` y de `(NA)` es una forma lineal entera en los pesos. El programa la acepta si pasan las sumas prefijas (Lema de cámara de `H4R` §3).
El cómputo es exacto. Recorre un orden por órbita del grupo de automorfismos del núcleo.

| Núcleo | Posiciones | Órdenes representantes | Con fila insertable | Sin fila |
|---|---:|---:|---:|---:|
| `una` | 5 | 3 | 3 | 0 |
| `paralelogramo` | 4 | 3 | 3 | 0 |
| `paralelogramo` más un privado | 8 | 15 | 15 | 0 |
| `n5` | 8 | 60 | 60 | 0 |
| `n6a` | 13 | 180 | 180 | 0 |
| `n6b` | 13 | 180 | 180 | 0 |
| fusión triple `01\|23\|45` | 13 | 15 | 15 | 0 |
| `n7` | 19 | 630 | 630 | 0 |
| `d8` | 26 | 315 | 315 | 0 |

Las filas están en `filas_<núcleo>_na.json`. `insertable_dfs.py` es una segunda búsqueda, en profundidad, para núcleos con muchas posiciones.
`d8` tiene 26 posiciones: la programación dinámica sobre subconjuntos no entra en memoria y solo corrió la búsqueda en profundidad. Tardó 1 segundo.
Las dos búsquedas comparten la tabla de posiciones y mi lectura de `(NA)`. Coincidir entre ellas no es un control independiente.

**Control independiente de las tablas** (`control_insercion.py`, `control_insercion.log`). Lo escribió un agente separado. No leyó ningún programa ni este texto: solo los archivos `filas_*.json` y las definiciones.
- `1.401` filas de los 9 núcleos: `0` violan `(F)` y `0` violan `(NA)` en su cámara.
- Cobertura: el verificador recorrió todas las permutaciones y comprobó que cada una va, por un automorfismo, a un orden de la tabla. Las filas de cada tabla están en órbitas distintas. Además `|G| ×` órbitas `= k!` en los 9.
- Inserción con código propio: `2.700` instancias con 0 a 5 puntos privados. `(F)` vale en todas.
- Controles negativos: en `paralelogramo` sin `(NA)` las 3 filas violan `(NA)` y la inserción falla en `96` de `300`. En `d8` sin `(NA)`, `83` filas violan `(NA)` y la inserción falla en `27` de `300`.
- **Límite.** El agente verificó las definiciones que yo le escribí. Confirma que las tablas cumplen esas condiciones. No confirma que las condiciones sean las correctas: eso depende de la prueba de §2.

**Qué falta.**
- Los núcleos con fusiones de tres rectas más otra fusión. La Conjetura G de `H4R` los incluye. Acá solo está la fusión triple sola. Ver §9.
- Una revisión humana de todo.

Nota sobre el paralelogramo. La fila de `H4R` §5 para el paralelogramo no es insertable: `(NA)` falla en el primer hueco.
El buscador halla otras filas que sí lo son.

---

## 6. Evidencia de extremo a extremo

`extremo.py` toma la fila de la tabla, inserta de 0 a 5 puntos privados en orden al azar y comprueba `(F)` con pesos concretos.

| Núcleo | Tabla | Instancias | Fallas |
|---|---|---:|---:|
| `una` | con `(NA)` | 600 | 0 |
| `paralelogramo` | con `(NA)` | 600 | 0 |
| `paralelogramo` | solo `(F)` | 600 | **264** |
| `paralelogramo` más un privado | con `(NA)` | 600 | 0 |
| `n5`, `n6a`, `n6b`, triple | con `(NA)` | 2.400 | 0 |
| `n7` | con `(NA)` | 600 | 0 |
| `d8` | con `(NA)` | 600 | 0 |
| `d8` | solo `(F)` | 600 | **50** |

Las filas "solo `(F)`" son controles negativos. Muestran que `(NA)` es la condición que hace funcionar la inserción.
Es evidencia con pesos concretos y `|R| ≤ 13`. No reemplaza la prueba de §2.

## 8. Revisión adversarial de las pruebas

Informe: [`revision_INS.md`](revision_INS.md). Programas del revisor: `revision_ins.py`, `revision_pruebas.py`, `revision_camara.py`.
La hizo otra IA, sin leer los programas de esta carpeta. Ningún humano la revisó.

**Veredicto del revisor.** Sin errores matemáticos en los Hechos 1 a 3, el Lema INS, el Corolario de rango y el Teorema G1. Ningún contraejemplo.

**Lo que estaba mal en la primera versión de este texto**, ya corregido arriba:
- Una frase falsa en la segunda prueba de INS, hueco `(e, r_{j+1})`: decía que el segmento anterior "no termina en una posición nueva". Puede terminar en la última de `B`. La conclusión vale igual.
- El enunciado de G1 admitía una fusión de tres rectas. La prueba no cubre ese caso.
- El Teorema NUC pedía una fila por orden, y las tablas dan una por órbita. Faltaba el Lema de transporte.
- En (T3) faltaba un caso y una justificación.

**Pruebas del revisor, con código propio.**

| Prueba | Casos | Fallas |
|---|---:|---:|
| Una inserción con hipótesis verdaderas | 3.000 | 0 |
| De 1 a 5 puntos privados en orden al azar, con chequeo directo del Lema 4 de la pila | 59.223 | 0 |
| Teorema G1 con `|R| ≤ 12`, con chequeo del Lema 4 | 3.000 | 0 |
| Herencia de cámara, en forma simbólica | 20.001 | 0 |

- En las pruebas al azar del revisor, violar una sola hipótesis rompió `(F)` en todos los casos probados (`800`, `800` y `614`). Es un muestreo, no una prueba de necesidad.
- El revisor reconstruyó por su cuenta la lista de núcleos de dos fusiones de pares. Coincide con la de §4.
- El chequeo del Lema 4 usa pesos de `L` al azar y puntos libres. Comprueba la pila real, no solo `(F)`.

**Lo que esta revisión no cubre.** El Lema de transporte y NUC: los cubre `revision_NUC.md`, que no halló errores y confirmó la lista de 6 núcleos con una enumeración propia. Las tablas de §5 las cubre el otro control.
La prueba por casos del Teorema G2 y el enunciado del transporte para isomorfismos se escribieron después, como pidió ese revisor.
**Revisados el 4 de diciembre** por otra IA: [`../../avances-2026-12-04/w2-fichas/revision_N_RP_G2.md`](../../avances-2026-12-04/w2-fichas/revision_N_RP_G2.md). Correctos. Faltaba escribir el argumento de la matriz `2 × 2`; ya está en §4. Su enumeración propia da los mismos 6 núcleos.

## 9. Fusiones de tres rectas: estado

La Conjetura G de `H4R` admite fusiones de dos o de tres rectas. `nucleos_triples.py` enumera los núcleos con dos fusiones por su matriz de incidencias.
- Dos fusiones de pares: 6 núcleos. Son los de §4. La enumeración nueva reproduce la lista anterior.
- Un par y una triple: 9 núcleos, de 6 a 10 puntos. Dos triples: 14 núcleos, de 6 a 12 puntos.
- La búsqueda de filas recorre los órdenes de pesos uno por uno. Con 9 puntos o más no es viable así. Esos 9 núcleos quedan abiertos.
- Los 14 núcleos con triples y a lo sumo 8 puntos: búsqueda terminada (`correr_triples_k8.log`, tablas `filas_m*_na.json`).
  **Verificado después por el programa independiente** (`control_insercion.log`, sección nueva): `62.871` filas, `0` violan `(F)` o `(NA)`; cobertura completa de órbitas en los 14; `4.196` inserciones sin fallas.
  El mismo programa confirmó el resultado negativo con una búsqueda exhaustiva propia sobre todos los subconjuntos de posiciones: en los 9 órdenes no hay fila insertable para ningún primer punto. También confirmó los 4 órdenes del núcleo ampliado.
  En `m33_001110110` esos 4 órdenes tampoco tienen fila que cumpla solo `(F)`. Coincide con `H4R` §6 ter: son las 4 cámaras excepcionales del Teorema G7, que allí se cubren con conos que dependen de los pesos.
  - 11 núcleos tienen fila insertable en todas las cámaras.
  - **3 núcleos tienen cámaras sin fila insertable**: `m33_001011110` (4 de 2.520), `m33_001110110` (4 de 630) y `m33_011101110` (1 de 60). Son dos fusiones triples muy solapadas, con 6 o 7 puntos.
  - En esas 9 cámaras la búsqueda agotó las opciones: no hay fila insertable de la forma "primer punto libre, resto decreciente". No fue por tope de tiempo.
  - `H4R` da solución de `(F)` para esos núcleos solos (Teoremas G6 y G7). Lo que falla es `(NA)`: el Teorema NUC no alcanza para agregarles puntos privados.
  - Salida probada y **fallida** en un caso: el núcleo `m33_011101110` más un punto privado (`correr_ampliados.py`, `correr_ampliados_k7.log`). De 420 órdenes, 4 siguen sin fila insertable.
    Son los órdenes que extienden la cámara mala del núcleo con el punto privado en rango medio o bajo. Con el privado entre los tres más pesados sí hay fila.
  - Lectura: en esa cámara el método de inserción no alcanza. No dice que la Conjetura G falle ahí: una fila puede cumplir `(F)` sin cumplir `(NA)`. Con 7 puntos, `H4R` (Teorema G7) da solución de `(F)`. Con 8 o más, no se sabe.
  - Los otros dos núcleos ampliados (8 puntos): corrida terminada (`correr_ampliados_k8.log`, tablas `filas_m33_001110110_mas1_na.json` y `filas_m33_001011110_mas1_na.json`).
    - `m33_001110110` más un punto privado: `5.040` órdenes representantes, `5.026` con fila insertable, **`14` sin fila**.
    - `m33_001011110` más un punto privado: `20.160` órdenes representantes, `20.140` con fila insertable, **`20` sin fila**.
    - Ninguna falta se debe al tope de búsqueda. Un solo programa; nadie lo repitió.
    - Conclusión: agregar un punto privado no arregla ninguno de los tres núcleos malos.

**Fusiones disjuntas en cualquier cantidad: evidencia.** `disjuntas.py` toma `m` fusiones de dos rectas sobre cuádruplas disjuntas y busca fila insertable en órdenes de pesos al azar.
- `m = 2` (8 puntos): 200 de 200. `m = 3` (12 puntos): 59 de 60, y 1 sin decidir por tope de búsqueda. `m = 4` (16 puntos): 20 de 20.
- **Teorema D (4 de diciembre).** `R` en posición general con cualquier cantidad `m` de fusiones de dos rectas sobre cuádruplas de puntos disjuntas, más cualquier cantidad de puntos privados. Para todo vector de pesos `≥ 0` hay una fila insertable. Luego vale la Conjetura A literal para todo `|R|` y todo `|L|`.
  - Prueba: [`disjuntas_INFORME.md`](disjuntas_INFORME.md), de otra IA. Inserta cada cuádrupla entera con dos recetas (R1 y R2) y un lema de desdoble.
  - Revisión adversarial: [`revision_DISJ.md`](revision_DISJ.md), de una tercera IA. Sin errores matemáticos ni contraejemplos.
  - Control por cómputo del revisor, con código propio y la construcción implementada solo desde el texto: `5.000` instancias al azar con `m ≤ 3`, y los `40.320` órdenes de pesos de `m = 2` con las dos bases. `0` fallas. Sus controles negativos fallan como deben.
  - **Falla hallada en el texto del autor:** decía que los puntos privados se insertan "en cualquier momento". Es falso si un privado entra dentro de una receta: rompe `(F)` o `(NA)` en `302` de `1.500` y `443` de `1.500` casos. Lo correcto: entre dos recetas.
  - El autor aplicó esa corrección y otras cinco de redacción. El informe las lista en su sección final. El revisor releyó el texto corregido: las seis están bien aplicadas y el texto nuevo no agrega afirmaciones falsas. Probó además la variante de §7 con `3.000` instancias, `0` fallas (`revision_disj_variante.py`).
  - El Teorema D no cubre fusiones que comparten puntos ni fusiones de tres rectas. Ningún humano revisó nada.

## 10. Cómo correr

```
python3 insercion.py                      # Teorema G1 con pesos al azar
python3 insertable.py una,paralelogramo,paralelogramo+1,n5 1
python3 insertable.py n6a,n6b,triple 1
python3 insertable.py n7 1                # unos minutos
python3 insertable_dfs.py d8 1            # búsqueda en profundidad
python3 extremo.py                        # extremo a extremo
python3 insertable.py paralelogramo 0     # tabla sin (NA), para el control negativo
```
