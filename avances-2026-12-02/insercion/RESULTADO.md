# Lema de inserción: puntos privados en el modelo de fichas

Fecha: 3 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-02/insercion/`.
Referencia: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (Lema de fichas, condición `(F)`, Lema de cámara, Conjetura G).

## 0. Estados

Leé esta tabla con cuidado. Distingue lo probado de lo que solo tiene evidencia.

| # | Enunciado | Estado |
|---|---|---|
| INS | **Lema de inserción**: insertar un punto privado en su rango de peso conserva `(F)` y `(NA)` | Prueba escrita en §2. **Sin revisión independiente todavía** |
| G1 | **Teorema G1**: `R` en posición general con una sola fusión. Conjetura A literal para todo `|R|`, todo `|L|` y todo peso | Sale de INS y de una fila verificada a mano (§3). **Sin revisión independiente todavía** |
| NUC | **Teorema del núcleo**: si un núcleo tiene fila insertable en cada cámara, vale lo mismo con cualquier cantidad de puntos privados | Sale de INS (§4) |
| T2 | Filas insertables en cada cámara para los núcleos de dos fusiones con a lo sumo 6 puntos fusionados, y para una fusión triple | **Cómputo simbólico exacto**, con las tablas verificadas por un programa independiente (§5) |
| T2b | Núcleos de 7 y de 8 puntos fusionados (`n7`, `d8`): fila insertable en cada cámara | **Cómputo simbólico exacto**, con las tablas verificadas por un programa independiente (§5) |
| G2 | **Candidato a teorema**: `R` en posición general con a lo sumo 2 fusiones de dos rectas. Conjetura A literal para todo `|R|` | Saldría de INS, NUC, T2 y T2b. **No lo declaro todavía**: las tablas ya tienen control independiente, pero la prueba de INS no tiene revisión |
| EV | Prueba de extremo a extremo: fila de la tabla, inserción de 0 a 5 puntos privados, chequeo de `(F)` | **Evidencia**: `5.400` instancias con `|R| ≤ 13`, `0` fallas. Controles negativos: sin `(NA)` fallan `264` de `600` y `50` de `600` |

Lectura corta.
- La Conjetura G de `H4R` pide una solución de `(F)` para `R` en posición general con a lo sumo 2 fusiones y todo `|R|`.
- `H4R` la tiene hasta `|R| = 7`, por tablas.
- Acá aparece un mecanismo para todo `|R|`: los puntos sin fusiones entran de a uno, cada uno en su rango de peso.
- Con INS, la conjetura queda reducida a una lista finita de núcleos.
- Todo es Conjetura A literal: pilas en 1 eje con `(P1)`.

**Advertencia.** Los programas de búsqueda de §5 y de §6 los escribí yo, con una misma lectura de las condiciones.
Que dos programas míos coincidan no es un control independiente. El control independiente de las tablas está en §5.
La prueba del Lema INS no tiene revisión todavía. Todo lo demás depende de ella.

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

**Solución insertable.** Una pareja `(σ, ω)` es insertable para los pesos `a` si cumple `(F)` y cumple `(NA)` en todos los huecos `s = 1, …, n − 1`.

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
Si no, `D(P) = D'_i(P)`, y vale `(F)` de `σ'`.

*(T2) Transición `r_j → e`.* Muere `e` en `f_{r_j}`, la última posición de `B`. Cada ficha `r_t` (`t > j`) pasa de su ancla a `f_{r_t}`, que está justo antes.
Si `P` no contiene a `f_{r_j}`, es una parte de `B` sin fichas: `D(P) = 0`.
Si `P` contiene a `B`: `D(P) = a(e) − a(r_t)` cuando `P` termina exactamente en `f_{r_t}`, y `D(P) = a(e)` en los demás casos.
Por (I2), `0 ≤ D(P) ≤ a(e)`.

*(T3) Transición `e → r_{j+1}`.* Muere `r_{j+1}` en `f_{r_{j+1}}`. Cada ficha `r_t` (`t > j + 1`) pasa de `f_{r_t}` a `pos'_{j+1}(t)`.
Comparo con la transición `r_j → r_{j+1}` de `σ'`. La única diferencia es que cada ficha sale de `f_{r_t}` y no de su ancla. Entonces
$$D(P) = D'_j(P) + \sum_{t ≥ j+1} a(r_t)\,[P \text{ termina exactamente en } f_{r_t}].$$
Si `P` no termina en una posición nueva, `D(P) = D'_j(P) ∈ [0, a(r_{j+1})]`.
Si `P` termina en `f_{r_t}`, entonces `D(P) = D'_j(S_j(t)) + a(r_t) ≥ 0`.
- Para `t > j + 1`: (I3) da `D(P) ≤ a(r_{j+1})`.
- Para `t = j + 1`: el Hecho 3 da `D'_j(S) = 0`, y `D(P) = a(r_{j+1})`.

*(T4) Transiciones `r_i → r_{i+1}`, con `i > j`.* Son las de `σ'`. Las posiciones nuevas no tienen fichas.

Caso `j = n`: `e` va último. Solo hay transiciones (T1) y la última, donde muere `e`: `D(P) = a(e)[f_{r_n} ∈ P]`. No hace falta (I3). ∎

*Prueba de que `(σ, ω)` sigue insertable.* Reviso `(NA)` en cada hueco de `σ`.
- **Hueco `(r_i, r_{i+1})`, con `i < j`.** Para una ficha vieja `t`, el segmento `S_i(t)` contiene todo `B`. El aporte de `e` es `0` y la condición es la de `σ'`.
  Para la ficha `e`: su ancla es `f_{r_i}` y el segmento anterior no tiene fichas. La condición es `a(e) ≤ a(r_{i+1})`, que es (I1).
- **Hueco `(r_j, e)`.** Para `t > j`, el segmento anterior al ancla termina en `f_{r_t}`. Por (T2), `D = a(e) − a(r_t)`. La condición es `a(e) ≤ a(e)`.
- **Hueco `(e, r_{j+1})`.** El ancla de `t > j + 1` es `f_{r_t}`. El segmento anterior no termina en una posición nueva. Por (T3), `D = D'_j(S_j(t))`.
  La condición es `(NA)` de `σ'` en el hueco `j`.
- **Hueco `(r_i, r_{i+1})`, con `i > j`.** Es el de `σ'`. ∎

**Corolario (rango).** Sea `(σ', ω')` insertable, con `a(r_2) ≥ a(r_3) ≥ … ≥ a(r_n)`. Insertá `e` en su rango: después de los `r_i` con `i ≥ 2` más pesados que `e`, y antes de los más livianos.
Valen (I1), (I2) e (I3). El resultado es insertable y conserva la forma "primer punto libre, resto decreciente".
Se puede repetir con otro punto privado. El orden en que se insertan no importa para la validez.

Casos ya conocidos.
- `j = n` es el Lema de absorción de `H4R` §3.
- Sin fusiones, toda solución es insertable (Hecho 1). Empezando con dos puntos e insertando el resto, sale el Teorema T de `H4R`.

---

## 3. Teorema G1: una fusión, todo `|R|`

**Teorema G1.** Sea `N = L ∪ R` con `R` en posición general y exactamente una fusión: las rectas `{p, q}` y `{r, s}` comparten la posición `A`.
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

**Teorema NUC.** Suponé que, para cada orden de los pesos de `C`, hay una solución insertable de la forma "primer punto libre, resto decreciente", válida en toda la cámara de ese orden.
Sea `N = L ∪ R` con `R = C ∪ Q`, donde todo punto de `Q` es privado. Entonces `(N, a)` admite una pila anidada en 1 eje con `(P1)`, para todo peso y todo `|Q|`.

*Prueba.* Tomá la fila del orden de los pesos de `C`. Insertá los puntos de `Q` con el Corolario de rango. ∎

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
- Cobertura: en cada núcleo las filas tienen un representante por órbita. `|G| ×` órbitas `= k!` en los 9.
- Inserción con código propio: `2.700` instancias con 0 a 5 puntos privados. `(F)` vale en todas.
- Controles negativos: en `paralelogramo` sin `(NA)` las 3 filas violan `(NA)` y la inserción falla en `96` de `300`. En `d8` sin `(NA)`, `83` filas violan `(NA)` y la inserción falla en `27` de `300`.
- **Límite.** El agente verificó las definiciones que yo le escribí. Confirma que las tablas cumplen esas condiciones. No confirma que las condiciones sean las correctas: eso depende de la prueba de §2.

**Qué falta para declarar un teorema con dos fusiones.**
- Los núcleos con fusiones de tres rectas más otra fusión. La Conjetura G de `H4R` los incluye. Acá solo está la fusión triple sola.
- Una revisión de la prueba del Lema INS.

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
Es evidencia con pesos concretos y `|R| ≤ 12`. No reemplaza la prueba de §2.

## 7. Cómo correr

```
python3 insercion.py                      # Teorema G1 con pesos al azar
python3 insertable.py una,paralelogramo,paralelogramo+1,n5 1
python3 insertable.py n6a,n6b,triple 1
python3 insertable.py n7 1                # unos minutos
python3 insertable_dfs.py d8 1            # búsqueda en profundidad
python3 extremo.py                        # extremo a extremo
python3 insertable.py paralelogramo 0     # tabla sin (NA), para el control negativo
```
