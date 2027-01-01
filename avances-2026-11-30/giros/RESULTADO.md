# Ruta 2: giros locales en el espacio de pesos

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch.
Ningún humano revisó este texto. Tratá cada afirmación como afirmación hasta revisarla.
Notación de `RESULTADO.md` raíz, secciones 2 a 4. Las etapas se numeran desde 1.

## 0. Estado

| # | Enunciado | Estado |
|---|---|---|
| 1 | Lema P: un camino desde un punto genérico cruza solo paredes genéricas. | Probado sin computadora |
| 2 | Lema C (cola libre): la última etapa se elige anidada para todo peso. | Probado sin computadora |
| 3 | Corolario C1: una pared que rompe solo el último par se cruza con la cola libre. | Probado sin computadora |
| 4 | Corolario C2: la Conjetura A equivale a llegar a un lápiz con etapas anidadas. | Probado sin computadora |
| 5 | LG1: en toda pared sirve un giro simple (G1, G2 o G3). | Falso, probado por cómputo (C1, Fano, pared genérica) |
| 6 | LG2: en toda pared se llega a `V+` con giros por tipos válidos en la pared. | Falso, probado por cómputo (C2; también AG(2,3) y diez puntos) |
| 7 | LG2′: lo mismo con cambios libres de dos etapas consecutivas. | Falso, probado por cómputo (C2) |
| 8 | LG3: alcanza cambiar menos de `k` etapas consecutivas. | Falso, probado por cómputo (C3, Fano, `k = 4`) |
| 9 | LG4 (lema de cola): se conservan las etapas previas al primer par roto. | Falso, probado por cómputo (C4, Fano) |
| 10 | Toda pared genérica tiene un solo lado (`V+ ⊆ V−` o `V− ⊆ V+`). | Falso, probado por cómputo (120 de 300 paredes de Fano) |
| 11 | Toda pared genérica tiene un tipo válido a ambos lados. | Evidencia (300 de 300 paredes de Fano) |
| 12 | Paredes sin giro simple: 14 % en Fano, 21 % en AG(2,3), 27 % en diez puntos. | Evidencia |
| 13 | Paredes cuyo primer par roto es el penúltimo: un giro simple sirve en el 99 %. | Evidencia |
| 14 | Prueba de la Conjetura A con giros locales. | Abierto; la forma local queda refutada |

Los contraejemplos C1 a C4 están probados por cómputo exhaustivo. Ver la sección 4.

## 1. Respuesta corta

- No hay lema de giro local. Los datos lo refutan en Fano, AG(2,3) y un espacio de diez puntos.
- Contraejemplo central (C2). Fano, pesos `A = (3, 32, 2, 64, 4, 15, 7)`, pared `a_6 = a_0 + a_4`.
- En C2 el tipo que llega queda en un callejón de 40 tipos.
- Ningún giro alcanza un tipo que siga. Tampoco una cadena de giros por tipos válidos en la pared.
- El callejón persiste con cambios libres de dos etapas consecutivas (84 tipos).
- Un giro simple alcanza en el 86 % de las paredes de Fano. El resto pide más.
- Lo que sí vale: la última etapa es libre (Lema C). Toda pared que rompe solo el último par se cruza.
- Las paredes difíciles rompen pares del comienzo de la pila. Ahí fallan todos los giros locales.

## 2. Definiciones

**Segmento.** Tomá pesos `a0`, `a1` y `v = a1 − a0`. El segmento es `a(t) = a0 + t v`, con `t ∈ [0, 1]`.

**Formas.** Cada desigualdad del Lema 4 es `c · a ≥ 0` con `c ∈ F = {−1, 0, 1}^m − {0}`.
Prueba: las dos desigualdades son `a(L) − a(L') ≥ 0` y `a(L') + a(j') − a(L) ≥ 0`.
`L'` no contiene a `j'`. Entonces cada coeficiente vale −1, 0 o 1.

**Peso lexicográfico.** Un tipo vale en `(A, v)` si vale en `A + εv` para todo `ε > 0` chico.
Equivale a evaluar cada forma así: `c·A > 0`, o `c·A = 0` y `c·v ≥ 0`.
El programa codifica `(A, v)` como el entero `A_p · B + v_p`, con `B = Σ |v_p| + 1`.

**Pared.** Un tipo `T` sale en `A` si vale en `A` y en `(A, −v)`. Además no vale en `(A, v)`.
`V_A`, `V+` y `V−` son los tipos válidos en `A`, `(A, v)` y `(A, −v)`.

**Pared genérica.** `A` cumple una sola relación `c0 · A = 0` con `c0 ∈ F`, salvo el signo.

**Giros.** Sea `T = (j_1, π_1), …, (j_k, π_k)`.

- G1t: transponer dos clases vecinas de una etapa.
- G1e: llevar una clase a una punta de su etapa.
- G1x: reordenar libremente una etapa.
- G2: intercambiar `j_s` y `j_{s+1}` con órdenes inducidos.
  La etapa nueva `s` toma `π_{s+1}` y agrega `j_s` a su clase.
  Si `j_s` forma una clase nueva, se prueba cada posición.
  La etapa nueva `s+1` toma `π_s` sin `j_{s+1}`.
- G2x: el mismo intercambio con órdenes libres en las dos etapas.
- G3: rehacer las dos últimas etapas con otra recta final y cualquier cola.

Un giro simple es un giro de una de las seis clases. Los giros gruesos son G1x, G2x y G3.
G1t y G1e caben en G1x. G2 cabe en G2x.

**Distancia.** Menor cantidad de giros gruesos de `T` a `V+`. Todo tipo intermedio está en `V_A`.

**Callejón.** Componente de `T` en el grafo de giros gruesos sobre `V_A`. No contiene tipos de `V+`.

**Ventana mínima.** Es el menor `r` que cumple lo siguiente. Un tipo de `V+` coincide con `T` fuera de `r` etapas consecutivas.
Una ventana interior conserva los puntos borrados dentro de ella. Una ventana final admite cualquier cola.

**Lápiz.** Un conjunto `Q = L ∪ {z}`, con `L` colineal sobre la recta `ℓ`, `|L| ≥ 2` y `z ∉ ℓ`.
El conjunto `Q_k` de la última etapa es siempre un lápiz.

**Notación de tipos.** `2:01,45,36 | 0:1,56,34` dice: borrar 2 con clases `{0,1}`, `{4,5}`, `{3,6}`; después borrar 0.
Rectas de Fano: `012, 034, 056, 135, 146, 236, 245`.

## 3. Resultados probados sin computadora

### Lema P (paredes genéricas)

Sea `H_c` el hiperplano `c · x = 0`. Sea `a1` cualquier peso.
Sea `a0` fuera de una unión finita de hiperplanos, que incluye todos los `H_c`.
Sea `0 < t < 1`. Entonces `a(t)` está en a lo sumo un `H_c`, salvo el signo de `c`.

*Prueba.* Suponé `a(t) ∈ H_c ∩ H_c'` con `c` y `c'` independientes. Sea `K = H_c ∩ H_c'`.
Si `a1 ∈ K`, la recta por `a1` y `a(t)` queda en `K`. Entonces `a0 ∈ K ⊆ H_c`. Se excluye.
Si `a1 ∉ K`, `a0 = (a(t) − t a1)/(1 − t)` está en el espacio generado por `K` y `a1`.
Ese espacio es un hiperplano. Hay finitos pares `(c, c')`. Se excluyen esos hiperplanos. ∎

En una pared genérica, la validez en `(A, v)` depende solo del signo de `c0 · v`.
Ese signo no es cero: si no, `a0` estaría en `H_{c0}`.
Consecuencia: una prueba por caminos necesita el lema de giro solo en paredes genéricas.
El arranque sirve: la región del Teorema 3 contiene puntos genéricos.
Los contraejemplos C1 a C4 están en paredes genéricas. Bloquean el método, no un caso degenerado.

### Lema C (cola libre)

Sea `(w, π)` una etapa. Sea `Q` el conjunto que queda, un lápiz `L ∪ {z}` sobre la recta `ℓ`.
Definí la cola libre:

- (a) `w ∉ ℓ`: una etapa `(z, σ)`. `σ` es la traza de `π` sobre `L`: sacá `z` de su clase.
- (b) `w ∈ ℓ` y `|L| ≥ 3`: borrá `x ∈ L` con orden `(L − x, {z})` si `π` empieza con `L`.
  Si `π` empieza con `{z}`, usá `({z}, L − x)`. Repetí con `(x, ·)` como etapa previa.
- (c) `w ∈ ℓ` y `L = {x, y}`: borrá `x` con orden `(y, z)` si `π` empieza con `L`; si no, `(z, y)`.

**Lema C.** Para todo peso, la cola libre está anidada con `(w, π)`. Sus etapas también están anidadas entre sí.

*Prueba de (a).* Toda recta por `w` corta `ℓ` en a lo sumo un punto.
Entonces cada clase de `π` es un punto de `L`. La excepción es la clase `C_z`, que contiene a `z`.
`C_z` es `{z}` o `{z, y0}`, con `y0 ∈ L`. Por la misma razón, las clases en `z` son los puntos de `L`.
Sea `t` la posición de `C_z` en `π`.
Si `C_z = {z, y0}`, `σ` cambia `C_z` por `{y0}`. El corte `i` de `σ` es el corte `i` de `π`, menos `a_z` si `i ≥ t`.
Si `C_z = {z}`, `σ` lo saca. El corte `i` de `σ` es el corte `i` de `π` si `i < t`.
Si `i ≥ t`, es el corte `i + 1` de `π` menos `a_z`. Ese corte de `π` es propio.
En todos los casos el testigo cumple `l' ≤ l ≤ l' + a_z`. ∎

*Prueba de (b).* La recta `wz` corta `ℓ` solo en `w`. Entonces las clases en `w` son `L` y `{z}`.
El único corte de `π` es `a(L)` o `a_z`.
Las clases en `x` dentro de `Q − x` son `L − x` y `{z}`.
Con `π = (L, {z})`: el corte nuevo es `a(L) − a_x`. Vale `l' ≤ a(L) = l' + a_x`.
Con `π = ({z}, L)`: el corte nuevo es `a_z`, igual al testigo.
`Q − x` es otra vez un lápiz con borrado previo en `ℓ`. Seguí por inducción. ∎

*Prueba de (c).* Las clases en `w` son `{x, y}` y `{z}`. En `x` quedan `{y}` y `{z}`.
Con `π = (L, {z})`: el corte nuevo `a_y` tiene testigo `a_x + a_y = a_y + a_x`.
Con `π = ({z}, L)`: el corte nuevo `a_z` coincide con el testigo. El final `{y, z}` es colineal. ∎

**Primer lápiz.** Suponé que `P` no es un lápiz. Sea `Q_{s+1}` el primer lápiz de una pila.
Entonces `s ≥ 1` y `j_s ∉ ℓ`.
*Prueba.* Si `j_s ∈ ℓ`, `Q_s = (L ∪ {j_s}) ∪ {z}` ya es un lápiz. ∎
Entonces en el primer lápiz siempre alcanza el caso (a): una sola etapa.

**Corolario C1 (giro final).** Suponé que en la pared se rompe solo el último par de `T`.
Tomá `z = j_k` y `L = Q_{k+1}`. Cambiá la última etapa por la cola libre desde `Q_k`.
El tipo nuevo vale en `(A, v)`.
En el caso (a) es un giro G1x de la última etapa.
En los casos (b) y (c) es un giro G3: la última etapa pasa a `|L| − 1` etapas con otra recta final.
*Prueba.* Los pares anteriores valen en `(A, v)`. La cola libre vale para todo peso. ∎

**Corolario C2.** `(N, a)` tiene una pila anidada si y solo si vale una de dos condiciones.
(i) `P` es un lápiz. (ii) Existen etapas anidadas `(j_1, π_1), …, (j_s, π_s)` que dejan un lápiz.
*Prueba.* Hacia la izquierda, agregá la cola libre. Hacia la derecha, cortá la pila en su primer lápiz.
Los conjuntos intermedios contienen al lápiz. Entonces tienen rango 3. ∎
El corolario saca la última etapa del problema. Sus paredes desaparecen.

**Simetría.** Invertir todos los órdenes a la vez conserva el anidamiento.
*Prueba.* El corte `l` pasa a `W − l`. La ventana `l' ≤ l ≤ l' + a_{j'}` se conserva con `W' = W − a_{j'}`. ∎
Por eso los callejones aparecen en pares espejo.

Control: `ultima_etapa.py` aplica la cola libre a los 1.959.552 tipos de Fano. También a 20.000 tipos de AG(2,3) y 20.000 del espacio de diez puntos.
Hubo casos (a), (b) y (c). Ninguna falla de anidamiento. Registro: `ultima_etapa.log`.

## 4. Contraejemplos exactos en Fano (probados por cómputo)

Método: enumeración completa de `V_A`, `V+` y `V−`. Cada pared es genérica y `v = c0`.
Cada tipo `T` vale en `A` y en `(A, −v)`. Un camino llega con `T` y sale en `A`.
Programa: `verifica_contraejemplos.py`. Registro: `verifica_contraejemplos.log`.

| Caso | `A` | Pared (cruce hacia) | `T` | Par roto |
|---|---|---|---|---|
| C1 | (5, 15, 5, 4, 26, 52, 8) | `a_0 > a_2` | `3:15,04,26 \| 5:24,1,06 \| 2:4,01,6 \| 6:14,0 \| 4:1,0` | (2, 3) |
| C2 | (3, 32, 2, 64, 4, 15, 7) | `a_6 > a_0 + a_4` | `2:01,45,36 \| 0:1,56,34 \| 1:46,35 \| 3:6,4,5 \| 6:4,5` | (1, 2) |
| C3 | (18, 48, 4, 8, 154, 58, 17) | `a_3 + a_5 > a_0 + a_1` | `2:01,45,36 \| 1:35,46,0 \| 3:5,04,6 \| 4:5,0,6` | (1, 2) |
| C4 | (28, 12, 28, 11, 30, 66, 34) | `a_0 > a_2` | `4:16,25,03 \| 5:13,06,2 \| 6:1,23,0 \| 0:3,12 \| 2:3,1` | (2, 3) |

| Caso | Giros simples en `V+` (suma por clase) | Distancia | Componente en `V_A` | Ventanas de 2 etapas | Ventana mínima |
|---|---|---|---|---|---|
| C1 | 0 de 169 | 2 | conexa con `V+` | llega a `V+` | 3 |
| C2 | 0 de 241 | callejón | 40 tipos, 0 en `V+` | 84 tipos, 0 en `V+` | 3 |
| C3 | 0 de 1.091 | callejón | 80 tipos, 0 en `V+` | llega a `V+` | 4 = `k` |
| C4 | 6 de 169 (G2x) | 1 | conexa con `V+` | llega a `V+` | 2 |

**C1 (falla LG1).** El corte `{0,1,4}` de la etapa 3 vale 46. Su único testigo es `{1,2,4}`, también 46.
Al cruzar, `a_0 > a_2` y el testigo queda corto. Ningún giro simple de las seis clases sirve.

**C2 (falla LG2 y LG2′).** El corte `{1,5,6}` de la etapa 2 usa el testigo `{0,1,4,5}`. Los dos valen 54.
Al cruzar, `a_6 > a_0 + a_4` y el testigo queda corto.
Mecanismo: las dos primeras etapas quedan trabadas en `A`.
Fijá la etapa 1. El par (1, 2) admite entonces un solo orden de la etapa 2: `(1, 56, 34)`.
Fijá la etapa 2. El par (1, 2) admite entonces un solo orden de la etapa 1: `(01, 45, 36)`.
Ningún G2x de las etapas 1 y 2 vale en `A`. Tampoco uno de las etapas 2 y 3.
Los giros gruesos de `T` válidos en `A` cambian solo las etapas 3 a 5. No tocan el par roto.
Los 40 tipos del callejón comparten las dos primeras etapas.
La salida pide mover el borrado de 0 dos lugares: `2:01,45,36 | 1:0,46,35 | 3:04,6,5 | 0:4,56 | 6:4,5`.
En esta pared salen 632 tipos. 352 están en ocho callejones: 40, 40, 41, 41, 41, 41, 54, 54.

**C3 (falla LG3).** `k = 4` y la ventana mínima es 4. Ningún tipo de `V+` comparte la etapa 1 con `T`.
En esta pared salen 160 tipos. Ninguno tiene giro simple. Forman dos callejones de 80 tipos.
Entonces todo camino que llegue con un tipo que sale queda trabado con giros gruesos.

**C4 (falla LG4).** El primer par roto es (2, 3). Ningún tipo de `V+` conserva la etapa 1 de `T`.
El arreglo cambia una etapa anterior al par roto: un G2x de las etapas 1 y 2.

## 5. Callejones en AG(2,3) y en diez puntos (probados por cómputo)

Espacio de diez puntos: PG(2,3) sin el triángulo `{0, 4, 7}`, numeración lexicográfica del repositorio.
Es el espacio del contraejemplo a la Conjetura B (`continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md`).
Los puntos `1, 2, 3, 5, 6, 8, 9, 10, 11, 12` pasan a `0, …, 9`.
AG(2,3) usa el punto `(x, y) ↦ 3x + y`.
`pilas.catalogo(10)` lee `catalog3_10.pkl` igual que `control_teorema_od.py`. Acá no hizo falta.

Método: búsqueda en anchura sin tope desde `T`, con giros gruesos por tipos válidos en `A`.
La componente se cierra sin tocar `V+`. Ningún giro simple sirve. No hace falta enumerar `V_A`.
Programa: `callejones_grandes.py`. Registro: `callejones_grandes.log` (8 casos por geometría).

| Geometría | `A` | Relación | Componente | Ventana mínima |
|---|---|---|---|---|
| AG(2,3) | (30, 34, 8, 8, 84, 168, 336, 1, 2) | `a_2 = a_3` | 270 | 4 |
| AG(2,3) | (112, 28, 224, 2, 4, 6, 1, 56, 14) | `a_3 + a_4 = a_5` | 222 | 4 |
| diez puntos | (9, 80, 4, 40, 160, 640, 19, 320, 5, 2) | `a_0 = a_2 + a_8` | 144 | 6 |
| diez puntos | (1781, 761, 1692, 751, 1967, 1498, 1969, 1155, 1127, 2711) | `a_2 + a_4 = a_0 + a_3 + a_8` | 6 | 4 |

Los tipos exactos están en `callejones_grandes.log`.

## 6. Mediciones (evidencia)

**Diseño.** Segmentos con extremos de ocho familias:

- `chicos`: enteros en [1, 10]. `grandes`: enteros en [1, 1000].
- `pot2`: potencias de 2 distintas. `pot2r`: potencias de 2 al azar hasta `2^12`.
- `casi`: 1000 ± 5. `casi1`: valores 1 y 2.
- `desp`: `10^U(0,6)`, muy desparejos. `rapido`: potencias de 3 distintas (región del Teorema 3).

Tres modos. `lejos`: el camino elige el giro simple que vale más lejos.
`azar`: el camino elige un giro simple al azar. `salidas`: tipo al azar y su primera pared.
Sin giro simple, el camino sigue con el tipo de la ventana mínima.
Tope de la búsqueda en anchura: 20.000 nodos en Fano, 300 en AG(2,3) y diez puntos.

**Tabla A. Paredes y giros.**

| Geometría | Paredes | Genéricas | Sin giro simple | Callejones | Sin decidir (tope) |
|---|---|---|---|---|---|
| Fano | 139.934 | 115.601 | 19.712 (14,1 %) | 973 | 0 |
| AG(2,3) | 39.413 | 29.607 | 8.146 (20,7 %) | 85 | 6.289 |
| Diez puntos | 24.681 | 17.350 | 6.726 (27,3 %) | 80 | 5.543 |

Por modo, en Fano: `salidas` 7,9 %, `azar` 13,9 %, `lejos` 16,3 % sin giro simple.
La regla `lejos` cae en callejones: 464 en 55.105 paredes.

**Tabla B. Clase que sirve (fracción de paredes).**

| Geometría | G1t | G1e | G1x | G2 | G2x | G3 |
|---|---|---|---|---|---|---|
| Fano | 43,9 % | 50,2 % | 52,8 % | 32,9 % | 74,4 % | 24,7 % |
| AG(2,3) | 40,9 % | 44,9 % | 59,0 % | 17,0 % | 64,3 % | 7,2 % |
| Diez puntos | 34,9 % | 37,5 % | 51,8 % | 15,6 % | 55,0 % | 6,7 % |

**Tabla C. Distancia mínima con giros gruesos (Fano, 139.934 paredes).**

| 1 | 2 | 3 | 4 | 5 | 6 | Callejón |
|---|---|---|---|---|---|---|
| 120.222 | 15.169 | 3.294 | 204 | 49 | 23 | 973 |

**Tabla D. Ventana mínima.**

| Geometría | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Fano | 53,8 % | 33,9 % | 10,5 % | 1,8 % | 2 casos | – | – |
| AG(2,3) | 59,4 % | 24,4 % | 11,4 % | 3,7 % | 1,0 % | 0,2 % | – |
| Diez puntos | 52,1 % | 25,8 % | 14,2 % | 5,3 % | 1,9 % | 0,5 % | 0,1 % |

**Tabla E. Según la distancia `d` del primer par roto al final (`d = 0`: último par).**

| Geometría | `d = 0` | `d = 1` | `d = 2` | `d = 3` | `d ≥ 4` |
|---|---|---|---|---|---|
| Fano, sin giro simple | 0 de 6.933 | 1,2 % | 19,6 % | 17,6 % | – |
| AG(2,3), sin giro simple | 0 de 673 | 0,1 % | 18,8 % | 25,5 % | 19 a 24 % |
| Diez puntos, sin giro simple | 0 de 419 | 0,8 % | 23,4 % | 30,1 % | 26 a 33 % |

La columna `d = 0` coincide con el Corolario C1.
Los callejones aparecen solo con `d ≥ 1`. Casi todos tienen `d ≥ 2`.

**Tabla F. Lema de cola (LG4) con primer par roto `s ≥ 2`.**
Fano: falla en 16 de 72.821 paredes. AG(2,3): 1 de 26.887. Diez puntos: 36 de 18.316.

**Familias.** Todas las familias dan paredes sin giro simple y callejones.
Fano: 10,4 % (`casi`) a 16,2 % (`desp`). Los pesos desparejos y las potencias dan más callejones.
Tabla completa: `resumen.log`, tabla 7.

**Lados de una pared.** En 300 paredes genéricas de Fano, `V+ ∩ V−` nunca es vacío.
En 120 de ellas la pared tiene dos lados: cada lado pierde tipos.
Ejemplo: `A = (1393, 659, 657, 1339, 1385, 1555, 665)`, 1.052 y 908 tipos de cada lado. Registro: `lados_fano.log`.

## 7. Lectura para la Ruta 2

La ruta local falla por tres motivos. Cada uno tiene un contraejemplo exacto.

1. **Traba temprana (C2).** El par roto une dos etapas trabadas. Los giros posibles no lo tocan.
2. **Arreglo lejano (C4).** El arreglo cambia una etapa anterior al par roto.
3. **Ventana total (C3).** El arreglo cambia todas las etapas.

Qué sobrevive:

- La cola libre elimina las paredes del último par (Lema C, Corolarios C1 y C2).
- Las 300 paredes genéricas medidas en Fano tienen tipos válidos a ambos lados. Un camino que los elija no se traba.
- Elegir esos tipos exige mirar la pared siguiente. Es una regla global, no un giro local.

Sugerencias concretas:

- Caracterizá las trabas de las dos primeras etapas. C2 da el patrón: cada etapa fuerza el orden de la otra.
- Probá reglas que eviten prefijos trabados. Por ejemplo, preferí tipos con más giros válidos en `A`.
- Usá el Corolario C2 en las otras rutas. La última etapa ya no impone condiciones.

## 8. Archivos y reproducción

| Archivo | Contenido |
|---|---|
| `pilas.py` | Geometrías, tipos, Lema 4 exacto, búsqueda, giros, ventanas, salidas de un segmento |
| `control.py`, `control.log` | Controles: escaleras explícitas, h-vector, fuerza bruta en Fano, salidas, ventanas |
| `experimento.py` | Caminos y salidas al azar; una línea JSON por pared |
| `correr.sh` | Corridas grandes con la cola de la Mac |
| `exp_*.log`, `giros_*.jsonl.gz` | Salidas de las nueve corridas (semillas 101 a 303) |
| `resumen.py`, `resumen.log` | Tablas de la sección 6 |
| `busca_contraejemplos.py`, `busca_contraejemplos_fano.log` | Paredes genéricas mínimas por clase de falla |
| `verifica_contraejemplos.py`, `verifica_contraejemplos.log` | Verificación exhaustiva de C1 a C4 |
| `callejones_grandes.py`, `callejones_grandes.log` | Callejones en AG(2,3) y diez puntos |
| `lados_fano.py`, `lados_fano.log` | Lados de 300 paredes genéricas de Fano |
| `ultima_etapa.py`, `ultima_etapa.log` | Control del Lema C |
| `caso_a_pg10.py`, `caso_a_pg10.log` | Pared del último par con `j_{k−1}` sobre la recta final |

Reproducción: corré `python3 control.py`, `python3 verifica_contraejemplos.py` y `python3 ultima_etapa.py`.
Las corridas grandes tardan de 1 a 13 minutos cada una. Usá `./correr.sh`.
Los programas usan Python 3.12, `numpy` y aritmética entera exacta.
