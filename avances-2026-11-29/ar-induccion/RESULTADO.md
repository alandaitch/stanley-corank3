# AR por inducción: minería, transversales y una clase cerrada

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana ni de otra IA.
Rutas relativas a `avances-2026-11-29/ar-induccion/`. Programas: `base.py`, `mineria.py`, `transversal.py`, `k4fano.py`, `k4pg.py`, `induccion.py`. Salidas: `*.log`.

## Tabla de estados

| # | Afirmación | Estado |
|---|---|---|
| E1 | Minería (43 arreglos de 4 a 7 puntos): 24 se desarman por una recta según la recursión; 19 no. Todos tienen al menos un par superpuesto. | dato (cómputo) |
| E2 | Lema de ejes: criterio exacto para que exista una recta transversal a todo `A` que pase por un punto `x` dado. | probado |
| E3 | Corolario: con inducción fiel por transversales, por un punto pasan a lo sumo 3 rectas agregadas. Las rectas de 4 o más puntos no se construyen así. | probado |
| E4 | Teorema I: si `N` (simple, rango 3) tiene rectas de a lo sumo 3 puntos y un orden donde cada punto nuevo completa a lo sumo una recta, entonces `N = N_A` para un arreglo en PG. Con el Teorema A: AR y Stanley para `N` con todo vector de pesos. No usa C5. | probado salvo detalles (genericidad, ver 3.4) |
| E5 | Cómputo del Teorema I: 200 de 200 instancias (5 a 8 puntos, pesos 1 y 2) dan `N_A = N` y `H_A = H_N`. | evidencia |
| E6 | K4 → Fano: hay arreglos con `h = (1,3,6,6)` y una transversal de masas `(2,2,2)`; `A ∪ L` tiene `h = (1,3,6,10,8)` (Fano), controlado directo con `general_check`. Ninguno de esos arreglos está en PG. | dato (cómputo) |
| E7 | En 300 arreglos fieles de K4 en PG no hay transversal `(2,2,2)` por los cruces diagonales. | evidencia (no prueba) |
| E8 | Paso con dos rectas previas (recta tropical por dos cruces): funciona a veces (K4 fiel en PG: 300 construcciones). Criterio general. | abierto |
| E9 | Conjetura AR en general. | abierto |

## 1. Minería (tarea 1)

`mineria.py` lee `catalogo.jsonl`, `especiales.jsonl`, `fijo.jsonl` y `fano.jsonl` de `realizar`. Toma los objetivos de 4 a 7 puntos con pesos 1 y matroide conocida: 43 arreglos.
El programa controla primero `H_A = h = H_N` en los 43.

(a) Desarme. Para cada recta `L` de `A`, transversal a las demás, el programa busca un punto `e` de `N` con el mismo peso, `H_{A∖L} = H_{N∖e}` y masas de cruce iguales a las clases de `N/e`.
(b) Fidelidad débil: igual cantidad de rectas que de puntos e igual multiconjunto de pesos.

| fiel (b) | se desarma (a) | arreglos |
|---|---|---|
| sí | sí | 23 |
| sí | no | 15 |
| no | sí | 1 |
| no | no | 4 |

- Ningún arreglo de una recta de 4 o más puntos se desarma (cat5_3, cat6_5, cat6_8, cat7_9, cat7_13, cat7_22).
- No se desarman: Fano (`fijo`, 7 rectas; `fano.jsonl`, 6 rectas con una de peso 2), no-Fano (`fijo`), cuadrilátero de `especiales`.
- El cuadrilátero de `fijo` se desarma: quitar la recta 2 da un borrado de K4 con las masas de su contracción.
- Los arreglos no fieles realizan Fano (cat7_21, 6 rectas) y otras geometrías densas con menos rectas que puntos.

(c) Pares superpuestos (pares sin PG, o sea ápices que difieren en un múltiplo de `e_k`):

| pares superpuestos | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| arreglos | 2 | 6 | 7 | 8 | 7 | 7 | 2 | 1 | 2 | 1 |

Direcciones: `e1` 63, `e2` 61, `e3` 70. No hay dirección preferida.
Ningún arreglo hallado está en PG. Es un efecto de la grilla chica de la búsqueda: el Teorema I da arreglos en PG para muchas de esas geometrías.
Fano (`fijo`): 9 pares superpuestos (`e1` 2, `e2` 4, `e3` 3). No-Fano (`fijo`): 4 pares (`e1` 3, `e3` 1).

## 2. Transversales (tarea 2)

### 2.1 Lema de ejes (E2). Probado.

Cerca de un punto `x`, una recta tropical que pasa por `x` tiene una de dos formas:
- `x` es su ápice: tres semirrectas `x − t e_j`.
- `x` está en su rayo `ρ_k(c)`, con `c = x + s e_k`, `s > 0`: cerca de `x` es la recta clásica `x + R e_k`. Llamamos `k` su eje en `x`.

Hechos usados. Dos rectas `L_c`, `L_{c'}` son transversales (`gp(c, c')`) si y solo si se cortan en un solo punto.
Ida: Hecho 1 de `arreglos/PRUEBA_COORDINADOR.md`. Vuelta: sin PG, dos diferencias coinciden, luego `c' − c ≡ t e_k` y las dos rectas comparten el rayo `ρ_k` del ápice menor.

**Lema.** Sea `A` un arreglo y `x` un punto. Existe una recta `L ∋ x` transversal a toda recta de `A`, con `x` no ápice de `L`, si y solo si:
1. ninguna recta de `A` tiene ápice en `x`;
2. las rectas de `A` por `x` usan a lo sumo dos ejes; sea `β` un eje libre;
3. el semieje abierto `x − R_{>0} e_β` no contiene ápices de `A`.

Además, ninguna recta con ápice en `x` es transversal a una recta de `A` que pase por `x`.

Prueba.
- Si `L` y `L_p` pasan por `x` con el mismo eje, comparten un segmento. Si una tiene ápice en `x` y la otra pasa por `x`, comparten una semirrecta. En los dos casos no son transversales. Eso da 1, 2 y la última frase.
- Sea `L = L_{c_L}` con `x ∈ ρ_β(c_L)`, o sea `c_L = x + T e_β`, `T > 0`. Si un ápice `c_r = x − u e_β`, `u > 0`, entonces `c_L − c_r ∝ e_β`. Eso viola PG para todo `T`. Eso da 3.
- Suficiencia. Sea `c_r` un ápice. Si `c_r = x + s e_k` con `k ≠ β`, la diferencia `c_r − c_L = s e_k − T e_β` tiene coordenadas `s, −T, 0`: distintas. Si `c_r = x + u e_β` con `u > 0`, la recta `L_r` pasa por `x` con eje `β`: excluido por 2. Si `c_r = x − u e_β`: excluido por 3. En otro caso las coordenadas de `c_r − x` fuera de `β` son distintas; la coordenada `β` de `c_r − c_L` cambia con `T`. PG falla para a lo sumo dos valores de `T`. ∎

Control. En `induccion.py`, 11 pasos por un cruce (de unos 900) no hallaron transversal en 30 valores de `T`. Los 11 tienen un ápice o un vértice en el semieje `x − R_{>0} e_β`.

### 2.2 Corolario (E3). Probado.

Si cada recta nueva es transversal a las anteriores, por un punto `x` pasan a lo sumo tres rectas agregadas, una por eje. La primera y la segunda fijan dos ejes; la tercera usa el libre; una cuarta no tiene eje.
Consecuencia: la inducción fiel por C5 no construye una recta de `N` con 4 o más puntos, salvo que la base ya traiga rectas superpuestas (un haz) en esa recta.
Coincide con la minería: ningún arreglo de una recta de 4 o más puntos se desarma.

### 2.3 Caso clave K4 → Fano (E6, E7)

`transversal.py`: 60 arreglos con `h = (1,3,6,6)` (2 hallados y 58 al azar en la grilla `[-5,5]^2`). Ápice de `L` en `[-25,25]^2`.

| partición de cruce λ | arreglos que la logran (de 60) |
|---|---|
| (1,1,1,1,1,1) | 46 |
| (1,1,1,1,2) | 60 |
| (1,1,1,3) | 57 |
| (1,1,2,2) | 59 |
| (1,2,3) | 33 |
| (2,2,2) | 16 |

Ejemplo: `A` con ápices (2,−1), (1,1), (−2,4), (4,−5), (2,−5), (−4,0); `L` con ápice (−25,−22). `general_check(A ∪ L)` da `(1,3,6,10,8)`, el `h` de Fano. Este control no usa C5.
Los dos arreglos hallados del cuadrilátero no tienen transversal `(2,2,2)` con ápice en `[-60,60]^2`.

`k4fano.py` (1.558 arreglos al azar con `h = (1,3,6,6)`): 291 tienen la transversal `(2,2,2)`. Todos tienen al menos un par superpuesto; la grilla chica no da PG.

`k4pg.py`: 300 arreglos fieles de K4 en PG (construidos con el paso de dos ejes). Para cada uno se probaron todas las rectas tropicales por dos de los tres cruces diagonales `{0,5}, {1,4}, {2,3}`. Ninguna es transversal con masas `(2,2,2)`.
Lectura: Fano se obtiene de K4 por una transversal solo en arreglos no fieles y con superposiciones. Es coherente con que Fano no sea `N_A` de un arreglo en PG. Eso último no está probado.

## 3. Teorema I (tarea 3)

### 3.1 Enunciado

Clase `𝒞`: matroides simples `N` de rango 3 con un orden `p_1, …, p_m` de sus puntos tal que:
- toda recta de `N` tiene a lo sumo 3 puntos;
- cada `p_i` está en a lo sumo una recta de `N` con dos puntos anteriores.

**Teorema I.** Si `N ∈ 𝒞`, existe un arreglo `A` en PG con `N_A = N`. Por el Teorema A, para todo vector de pesos `a ≥ 1`, `Γ_A` (con esos pesos) es un ideal de orden puro con `Hilb = H_{(N,a)}`. Luego AR y la conjetura de Stanley valen para `(N, a)`.

Dependencias: Teorema A (`arreglos/RESULTADO.md`, revisado por IA). No usa C5: el arreglo es fiel y en PG, y el Teorema A ya da la función de Hilbert.
Las matroides sin lazos con puntos paralelos entran como `N` simple con pesos.

### 3.2 Invariante

`(Inv)`: `A` está en PG y `N_A = N'`, donde `N'` es la restricción de `N` a los puntos ya puestos.
`(Gen)`: para cada vértice `x` de `A` en exactamente dos rectas, con eje libre `β_x`, el semieje abierto `x − R_{>0} e_{β_x}` no tiene ápices ni vértices de `A`.

### 3.3 Paso

Base: tres rectas genéricas. Dan `N' = U_{3,3}` y cumplen `(Inv)` y `(Gen)` fuera de un conjunto de medida cero.

Paso libre (`e` no está en una recta de 3 puntos con puntos anteriores). Elegí el ápice `c_L` fuera de un conjunto finito de rectas y semirrectas del plano:
- las tres rectas clásicas `c_r + R e_k` (falla de PG con `L_r`);
- las rectas tropicales min por cada vértice de `A` (`L` pasaría por un vértice).
Entonces `L` corta cada `L_r` en un punto propio, distinto de los demás. `N_{A∪L} = N' + e` libre.

Paso por un cruce (`e` completa la recta `{p, q, e}`). Sea `x = L_p ∩ L_q`. Por PG, `x` no es ápice y está en rayos de ejes distintos `γ ≠ α` (Hecho 1). Por `(Inv)`, solo `L_p` y `L_q` pasan por `x`. Sea `β` el tercer eje.
Tomá `c_L = x + T e_β`, con `0 < T < u_0`, donde `u_0` es la distancia al primer vértice de `A` en `x + R_{>0} e_β` (infinito si no hay).
- Por el Lema y `(Gen)`, `L` es transversal a toda recta de `A` salvo para finitos `T`.
- `L ∩ L_p = L ∩ L_q = {x}`. El vértice `x` pasa a tener el bloque `{p, q, e}`.
- `L` no pasa por otros vértices de `A`: los del eje bajo `x` están excluidos por `(Gen)`; los del eje sobre `x` quedan sobre `c_L` por la cota `T < u_0`; los demás piden finitos `T`.
- Dos rectas `L_r`, `L_s` con `r, s ∉ {p, q}` no cortan a `L` en el mismo punto: ese punto sería un vértice de `A`.
Luego `N_{A∪L} = N`.

### 3.4 El detalle que falta

`(Gen)` en los vértices nuevos. Los vértices nuevos `y_r = L ∩ L_r` que caen sobre el rayo `ρ_β(c_L)` no dependen de `T`. Su semieje libre puede contener un ápice viejo por una coincidencia de los datos viejos.
Ese evento es una condición lineal extra sobre los ápices dentro del tipo combinatorio. La salida esperada: perturbar `A` dentro de su tipo combinatorio fijo, donde las incidencias son ecuaciones lineales, y ver que la condición extra no es consecuencia de ellas. No lo escribí. Por eso el estado es "probado salvo detalles".
En el cómputo, 11 de unos 900 pasos chocaron con este semieje (ápices enteros chicos). El generador eligió otro paso; no se perdió ninguna instancia.

### 3.5 Cómputo (E5)

`induccion.py`: 200 instancias al azar. Cada una tiene 5 a 8 puntos, pesos 1 o 2 (todo peso 1 si la masa pasa de 13). Pasos: 240 libres y 451 por un cruce.
Resultado: `N_A = N` en 200 de 200; `general_check` da `H_A = H_N` (conteo de bases) en 200 de 200.

## 4. Dos rectas previas (tarea 4). Abierto.

Paso: `e` completa dos rectas `{p, q, e}` y `{r, s, e}`. Hace falta una recta tropical por `x = L_p ∩ L_q` e `y = L_r ∩ L_s` que use el eje libre en cada uno y sea transversal a lo demás.
Por dos puntos genéricos pasa una sola recta tropical (estable). Sus ejes en `x` e `y` quedan fijos por la posición relativa. Entonces el paso es una condición, no una elección.
Cómputo (`induccion.py dos`): 2 pasos con dos cruces lograron transversal, 93 no. Igual, la construcción de K4 fiel en PG (cuyo último punto está en dos rectas) salió 300 veces en 4.034 intentos (`k4pg.py`).
Falta un criterio: qué posición relativa de `x` e `y` (ejes libres y semiejes) permite el paso, y si se puede forzar eligiendo antes los parámetros `T`.

## 5. Qué queda abierto

1. Cerrar 3.4 (genericidad dentro del tipo combinatorio).
2. Rectas de 4 o más puntos: el Corolario E3 obliga a usar haces en la base o arreglos no fieles. Ningún arreglo hallado con una recta larga se desarma por la recursión.
3. Criterio del paso con dos cruces.
4. Fano: probar que no es `N_A` en PG; explicar por qué las transversales `(2,2,2)` aparecen solo con superposiciones.
5. Probar C5. El Teorema I no la necesita, pero la ruta general de AR sí.
