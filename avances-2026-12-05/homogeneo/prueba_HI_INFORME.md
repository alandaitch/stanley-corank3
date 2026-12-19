5 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

# Conjetura HI: clases probadas, búsqueda de contraejemplos y datos nuevos

Carpeta: `avances-2026-12-05/homogeneo/`. Uso la notación de `RESULTADO.md` (§1 a §4).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| HI | Conjetura HI para todo `k` | **Abierta.** No hallé prueba ni contraejemplo |
| Z2 | **Teorema Z2**: el coloreo `x + y` de `Z_2^n` cumple HI con `σ = 0, 1, …, 2^n − 1` | **Probado** (§2). Control por cómputo hasta `n = 8` |
| J | **Lema J** (unión): pegar dos patrones válidos con colores cruzados que cubren un lado | **Probado** (§3). Control por cómputo: 2.000 casos |
| U | **Lema U**: si los colores de `x` están todos en `v`, `v` va delante de `x` | **Probado** (§4), sale del Lema D. Control: 2.000 casos |
| GKred | **Corolario**: en una 1-factorización de `K_k`, HI para `K_k` sale de HI para `K_k` menos un punto cualquiera | **Probado** (§4) |
| C | **Teorema C**: el coloreo por sumas de `Z_n` cumple HI con `σ` en zigzag, para todo `n` | **Probado** (§5). Control hasta `n = 400` |
| GK | **Corolario GK**: la 1-factorización `GK_{2n}` cumple HI, para todo `n` | **Probado** (§5.3). Control hasta `k = 400` |
| S | **Teorema S**: el coloreo por sumas enteras de `{0, …, n − 1}` cumple HI con `σ` en zigzag | **Probado** (§6). Control hasta `n = 400` |
| F | Familias con estructura hasta `k = 18`: todas tienen solución | **Probado por cómputo** (§7.1) |
| G2 | Si cada punto está en a lo sumo 2 pares fusionados, sirve todo `σ` | **Evidencia** (§7.3): todos los `σ` en 2.640 patrones de 6 a 8 puntos; muestras con 10 y 12. Sin prueba |
| DU | Búsqueda local de patrones duros con 8, 9 y 10 puntos | **Evidencia** (§7.4). Ningún contraejemplo |

Lectura corta.
- HI sigue abierta. No hay contraejemplo en ninguna familia con estructura que probé.
- Probé HI para tres familias infinitas: `Z_2^n`, `Z_n` con sumas (y `GK_{2n}`), y sumas enteras sobre un intervalo.
- En las tres el orden `σ` es explícito y `ω` tiene una fórmula cerrada.
- Probé dos herramientas de inducción: el Lema J (unión) y el Lema U (un punto que domina los colores del siguiente).
- El zigzag no sirve en general. Falla en sumas de subconjuntos de `Z_N` y, pocas veces, en sumas de subconjuntos de enteros.

---

## 1. Recordatorio

`σ = (v_1, …, v_k)`. `T_s` es el conjunto de colores de los pares `(v_s, v_t)` con `t > s`. HI pide un orden `ω` de los colores con (E1): para todo `s` y todo segmento inicial `P`, `|T_s ∩ P| − |T_{s+1} ∩ P| ∈ {0, 1}`.
Uso la forma (E3) de `RESULTADO.md` §2: (E1) vale para el paso `s → s + 1` si y solo si, a lo largo de `ω`, los colores de `T_s ∖ T_{s+1}` y los de `T_{s+1} ∖ T_s` se alternan, con uno de `T_s ∖ T_{s+1}` al principio y al final.
Consecuencia que uso siempre: los colores de `T_s ∩ T_{s+1}` y los colores fuera de `T_s ∪ T_{s+1}` no importan para ese paso.
Otra consecuencia: si `ω` vale para un patrón, la restricción de `ω` a cualquier conjunto de colores que contenga a todos los `T_s` también vale, y al revés.

---

## 2. Teorema Z2: el grupo `Z_2^n`

**Patrón.** Puntos `Z_2^n`, leídos como enteros `0, …, 2^n − 1`. El color del par `{x, y}` es `x ⊕ y` (suma bit a bit). Cada color es un emparejamiento perfecto.

**Teorema Z2.** Con `σ = (0, 1, …, 2^n − 1)` y `ω` el orden de los colores `c` según la clave `κ(c) = 0.a_1 a_2 … a_b 1` (en binario), donde `c = 1 a_1 … a_b` en binario, vale (E1).

*Prueba.* El **nivel** de un color `c` es `b = ⌊log_2 c⌋`, la posición de su bit más alto.
Sea `x < y`. El bit más alto de `x ⊕ y` es el bit más alto donde difieren. Ahí `y` tiene 1 y `x` tiene 0.
Entonces `T(x) = { c : el bit número nivel(c) de x vale 0 }`. Es la unión de los niveles enteros `b` con bit `b` de `x` igual a 0. Cada nivel `b` tiene `2^b` colores.
Paso de `x` a `x + 1`. Escribí `x = w 0 1^t`. Entonces `x + 1 = w 1 0^t`.
Los ceros de `x` son los de `w` más la posición `t`. Los ceros de `x + 1` son los de `w` más las posiciones `0, …, t − 1`.
Entonces `T(x) ∖ T(x+1)` es el nivel `t`. Y `T(x+1) ∖ T(x)` es la unión de los niveles `0, …, t − 1`.
Claves del nivel `t`: los números `(2j + 1)/2^{t+1}`, con `0 ≤ j < 2^t`.
Claves de los niveles `0, …, t − 1`: todos los múltiplos de `2^{−t}` en `(0, 1)`. Son `j/2^t`, con `1 ≤ j < 2^t`.
Las dos listas se alternan: `1/2^{t+1} < 1/2^t < 3/2^{t+1} < … < (2^{t+1} − 1)/2^{t+1}`. Empieza y termina el nivel `t`. Vale (E3). ∎

Ejemplo: con `n = 3`, `ω = 4, 2, 5, 1, 6, 3, 7`. Es el orden recursivo de la sesión anterior.
**Control por cómputo**: `prueba_HI_clases.py`, `n = 1, …, 8` (hasta 256 puntos). Registro: `prueba_HI_clases.log`.
El Teorema Z2 también sale del Lema J (§3.2).

---

## 3. Lema J: unión de dos patrones

### 3.1 Enunciado y prueba

Sea `V = A ⊔ B` con `1 ≤ |A| = m ≤ |B| = n`. Llamo **internos** a los colores de pares dentro de `A` o dentro de `B`, y **cruzados** a los colores de pares entre `A` y `B`.

**Lema J.** Suponé:
1. ningún color cruzado es interno;
2. todo color cruzado tiene un par en cada punto de `A` (hay entonces `n` colores cruzados);
3. hay órdenes `σ_A` de `A`, `σ_B` de `B`, y un orden `ω_0` de los colores internos que vale (E1) para el patrón restringido a `A` con `σ_A` y para el restringido a `B` con `σ_B`.

Sea `T_B(1)` el conjunto de colores del primer punto de `σ_B` dentro de `B`. Tiene `n − 1` colores, que cortan `ω_0` en `n` huecos. Sea `ω` el orden que resulta de poner un color cruzado en cada hueco.
Entonces `σ = (σ_A, σ_B)` y `ω` cumplen (E1).

*Prueba.* Por (2), cada punto de `A` tiene sus `n` pares cruzados con `n` colores distintos. Todos son cruzados, así que el conjunto es el de todos los colores cruzados, `X`.
- Etapa de un punto de `A` en la posición `s`: `T_s = T_A(s) ∪ X`. Todos sus pares hacia `B` son posteriores.
- Paso dentro de `A`: `X` es común a `T_s` y `T_{s+1}`, así que no importa. Queda el paso de `T_A(s)` a `T_A(s+1)`. Vale porque `ω_0` vale para `A` y los colores cruzados no están en esos conjuntos.
- Paso de `A` a `B`: el último punto de `A` tiene `T_m = X`, porque no tiene pares internos posteriores. El siguiente tiene `T_{m+1} = T_B(1)`. Por (1) son disjuntos. Por construcción, en `ω` los `n` colores de `X` y los `n − 1` de `T_B(1)` se alternan, con `X` en los extremos. Vale (E3).
- Paso dentro de `B`: solo hay colores internos de `B`. `ω_0` vale para `B`. ∎

Casos de la hipótesis 3.
- Si los colores internos de `A` y de `B` son disjuntos: `ω_0` es cualquier mezcla de un `ω_A` y un `ω_B`.
- Si `B` es una copia de `A` con los mismos colores (una biyección que conserva colores y lleva `σ_A` en `σ_B`): `ω_0 = ω_A`.

**Control por cómputo**: 2.000 uniones al azar con `|A|` de 1 a 6 y `|B|` de `|A|` a 7. Colores cruzados de un cuadrado latino al azar. Con `|A| = |B|`, la mitad de las veces `B` copia a `A` con los mismos colores. El `ω` de la prueba vale en todas. Registro: `prueba_HI_clases.log`.

### 3.2 Consecuencias

- **Teorema Z2 por inducción.** `A` = puntos con bit alto 0, `B` = con bit alto 1. Sumar `2^{n−1}` conserva los colores internos. Los colores cruzados son los de nivel `n − 1`: no son internos y cada uno es un emparejamiento perfecto entre `A` y `B`.
- **Clase cerrada.** Si dos patrones sobre conjuntos disjuntos cumplen HI y uno tiene a lo sumo tantos puntos como el otro, cualquier coloreo propio de los pares cruzados con colores nuevos que cubra el lado chico da un patrón con HI.
- La hipótesis 2 es fuerte: en un patrón cualquiera, los colores cruzados comparten colores con los internos. Por eso el Lema J no da HI en general.

---

## 4. Lema U: un punto que domina al siguiente

**Lema U.** Sea `(σ', ω')` válido para `V ∖ v`, con primer punto `x`. Si todo color de un par de `x` dentro de `V ∖ v` tiene también un par de `v`, entonces `σ = (v, σ')` tiene un orden `ω` válido.

*Prueba.* Uso el Lema D de `RESULTADO.md` §4.2. Ahí `B⁻` son los colores de `x` en `V ∖ v` sin pares de `v`. Por hipótesis `B⁻ = ∅`.
Hay un solo hueco. Como `|A⁺| = |B⁻| + 1 = 1`, el hueco tiene a lo sumo un color viejo de `A⁺`. El Lema D da `ω`. ∎

**Corolario (reducción de 1-factorizaciones).** En una 1-factorización de `K_k`, todo punto ve todos los colores. Entonces, si `K_k` menos un punto `v` cumple HI con cualquier primer punto `x`, `K_k` cumple HI con `v` primero.
**Control por cómputo** del Lema U: 2.000 casos al azar con `k` de 3 a 8 que cumplen la hipótesis. Registro: `prueba_HI_clases.log`.

Advertencia (dato de la sesión principal, no verificado por mí): con `k = 7` hay patrones donde un punto dado no puede ir primero. Entonces no sirve una inducción del tipo "cualquier punto puede ir primero". El Lema U pide solo **una** solución de `V ∖ v` cuyo primer punto quede dominado por `v`.

---

## 5. Teorema C: sumas en `Z_n`

### 5.1 Patrón y orden

Puntos `Z_n = {0, …, n − 1}`. El color de `{i, j}` es `i + j mod n`. Es un coloreo propio: `i + j = i + j'` obliga `j = j'`.
`σ` en **zigzag**: `0, n − 1, 1, n − 2, 2, …`. La etapa `2a + 1` es el punto `a`. La etapa `2a + 2` es el punto `n − 1 − a`.

**Conjuntos de etapas.** Después de la etapa `2a + 1` quedan los puntos `a + 1, …, n − 1 − a`.
- `T_{2a+1}` (punto `a`): sumas `a + t` con `t ∈ [a+1, n−1−a]`. Es `H_a = [2a + 1, n − 1]`. No da la vuelta.
- `T_{2a+2}` (punto `n − 1 − a`): sumas `n − 1 − a + t` con `t ∈ [a+1, n−2−a]`. Módulo `n` es `W_a = [0, n − 3 − 2a]`.

**Diferencias.** Sea `b_j = j − 1` (el `j`-ésimo residuo desde abajo) y `t_j = n − j` (el `j`-ésimo desde arriba).
- Paso `H_a → W_a` (tipo A). Sea `r = min(2a, n − 3 − 2a)`. Entonces `H_a ∖ W_a = {t_1, …, t_{r+2}}` y `W_a ∖ H_a = {b_1, …, b_{r+1}}`.
- Paso `W_a → H_{a+1}` (tipo B). Sea `r = min(n − 3 − 2a, 2a + 2)`. Entonces `W_a ∖ H_{a+1} = {b_1, …, b_{r+1}}` y `H_{a+1} ∖ W_a = {t_1, …, t_r}`.

Cuentas del tipo A con `r = 2a`: `H_a ∖ W_a = [max(2a+1, n−2−2a), n−1] = [n−2−2a, n−1]`, que son `2a + 2` residuos. Con `r = n − 3 − 2a`: es `[2a + 1, n − 1]`, con `n − 1 − 2a = r + 2` residuos. El tipo B es igual.
En el tipo A vale `2r + 3 ≤ n`. En el tipo B vale `2r + 1 ≤ n`. Entonces los `b` y los `t` de un mismo paso son residuos distintos.

### 5.2 El orden `ω` y la prueba

Pongo cada residuo en una posición entera no nula. Las posiciones negativas son la **izquierda**; las positivas, la **derecha**.
- `b_j` va a la izquierda si `j` es par y a la derecha si `j` es impar, a distancia `j` del centro.
- `t_j` va a la izquierda si `j` es impar y a la derecha si `j` es par, a distancia `j`.

Leído de izquierda a derecha: `…, b_4, t_3, b_2, t_1 | b_1, t_2, b_3, t_4, …`.
Cada residuo `c` es a la vez `b_{c+1}` y `t_{n−c}`. Elijo uno de los dos papeles:
- `c < (n − 1)/2`: papel `b`. `c > (n − 1)/2`: papel `t`.
- `n` impar y `c = (n − 1)/2`: papel `t` si `n ≡ 3 (mod 4)`, papel `b` si `n ≡ 1 (mod 4)`.

**Teorema C.** Con `σ` en zigzag y este `ω` vale (E1), para todo `n ≥ 2`.

*Prueba.* Primero, cada residuo solo aparece en los pasos con el papel elegido.
Un residuo `c` aparece como `b` en un paso solo si `c ≤ r`. En el tipo A, `r ≤ (n − 3)/2`. En el tipo B, `r ≤ (n − 1)/2`.
Aparece como `t` solo si `c ≥ n − r − 2` (tipo A) o `c ≥ n − r` (tipo B). En los dos casos `c ≥ (n − 1)/2`.
Con `n` par, el corte es limpio. Con `n` impar, el único residuo dudoso es `c = (n − 1)/2`:
- como `b` aparece solo en un paso de tipo B con `r = (n − 1)/2`. Eso pasa si y solo si `n ≡ 1 (mod 4)`;
- como `t` aparece solo en un paso de tipo A con `r = (n − 3)/2`. Eso pasa si y solo si `n ≡ 3 (mod 4)`.
Nunca aparece con los dos papeles, y la regla elige el que aparece.

Ahora la alternancia. Paso de tipo A con `r`: los colores son `t_1, …, t_{r+2}` y `b_1, …, b_{r+1}`.
A la izquierda quedan, de afuera hacia el centro, posiciones con índices consecutivos `j = 1, 2, …`, sin huecos, porque los índices van de 1 a `r + 1` en los dos papeles, más `t_{r+2}` de un solo lado.
Del centro hacia afuera, la izquierda lee `t_1, b_2, t_3, …` y la derecha `b_1, t_2, b_3, …`. Leído de izquierda a derecha todo alterna `t, b, t, b, …`: en el centro hay `t_1 | b_1`.
Extremos: a la izquierda el índice más alto es `r + 2` si `r + 2` es impar (un `t`), o `r + 1` impar (un `t`). A la derecha es `r + 2` si es par (un `t`), o `r + 1` par (un `t`). Empieza y termina con `t`. Vale (E3).
Paso de tipo B con `r`: los colores son `b_1, …, b_{r+1}` y `t_1, …, t_r`. La lectura alterna igual. A la izquierda el extremo es `b_{r+1}` si `r + 1` es par, o `b_r` con `r` par. A la derecha, `b_{r+1}` si `r + 1` es impar, o `b_r` con `r` impar. Empieza y termina con `b`. Vale (E3). ∎

**Control por cómputo**: `n = 2, …, 400`, con `ω` armado por esta regla. Registro: `prueba_HI_clases.log`.
Control negativo: con el papel equivocado para `c = (n − 1)/2`, la regla falla en todo `n` impar de 3 a 299 (cómputo hecho en la sesión, sin registro aparte).

### 5.3 Corolario GK

`GK_{2n}`: puntos `Z_{2n−1}` y `∞`. Color de `{i, j}`: `i + j`. Color de `{∞, i}`: `2i`. Es una 1-factorización.
Con `∞` primero: `T_1` son todos los colores. `T_2` son los colores del punto `0` en `Z_{2n−1}`. Vale `T_2 ⊆ T_1` y `|T_1 ∖ T_2| = 1`. Ese paso vale con cualquier `ω`.
El resto es el Teorema C con `m = 2n − 1`. Es también el Lema U. ∎
**Control por cómputo**: `n = 2, …, 200`. Registro: `prueba_HI_clases.log`.

---

## 6. Teorema S: sumas enteras

Puntos `{0, …, n − 1}`. Color de `{i, j}`: `i + j` (sin módulo). Con `n ≥ 3` hay `2n − 3` colores.
Es el mismo patrón para toda progresión aritmética. También para sumas en `Z_N` con `N ≥ 2n − 2`.

**Conjuntos de etapas** con `σ` en zigzag:
- punto `a` (etapa `2a + 1`): `[2a + 1, n − 1]`;
- punto `n − 1 − a` (etapa `2a + 2`): `[n, 2n − 3 − 2a]`.

Renombro. Para `1 ≤ p ≤ n − 1`, `L_p` es el color `p`. Para `1 ≤ q ≤ n − 2`, `U_q` es el color `2n − 2 − q`.
Entonces `T_{2a+1} = { L_p : p ≥ h }` y `T_{2a+2} = { U_q : q ≥ h }`, con `h = 2a + 1`. Los dos conjuntos son disjuntos.

**Orden `ω`.** Primero los pares `(L_{2i}, U_{2i−1})` para `2i ≤ n − 1`, con `i` creciente. Después los pares `(L_{2i+1}, U_{2i})` para `2i + 1 ≤ n − 1`, con `i` decreciente. Al final `L_1`.
Ejemplo con `n = 8`: `L2 U1 L4 U3 L6 U5 L7 U6 L5 U4 L3 U2 L1`. Es una alternancia total `L U L U … L`.

**Teorema S.** Con `σ` en zigzag y este `ω` vale (E1), para todo `n ≥ 2`.

*Prueba.* Paso `T_{2a+1} → T_{2a+2}`, con `h` impar. Hay que ver que `{L_p : p ≥ h}` y `{U_q : q ≥ h}` alternan, con `L` en los extremos.
Primera mitad: el par `(L_{2i}, U_{2i−1})` entra entero si `2i − 1 ≥ h`. Si no, no entra ninguno: `2i ≥ h > 2i − 1` obligaría `h = 2i` par.
Segunda mitad: el par `(L_{2i+1}, U_{2i})` entra entero si `2i ≥ h`. Si `2i + 1 = h`, entra solo `L_h`, que es el último de los que entran. `L_1` entra solo si `h = 1`, y queda último.
Lo que entra es una sucesión de pares `L U` seguida de un `L` final. Alterna y empieza y termina con `L`.
Paso `T_{2a+2} → T_{2a+3}`. Hay que ver que `{U_q : q ≥ h}` y `{L_p : p ≥ h + 2}` alternan, con `U` en los extremos.
Primera mitad: del par con `2i − 1 = h` entra solo `U_h`, y es el primero. Los pares con `2i − 1 ≥ h + 2` entran enteros. Los demás no entran.
Segunda mitad: el par `(L_{2i+1}, U_{2i})` entra entero si `2i ≥ h + 1`. Si no, no entra ninguno. `L_1` no entra.
Lo que entra es `U_h` seguido de pares `L U`. Alterna y empieza y termina con `U`. ∎

**Control por cómputo**: `n = 2, …, 400`. Registro: `prueba_HI_clases.log`.
Nota: `RESULTADO.md` §6 dice que el coloreo por sumas es el patrón de puntos de una cónica con una tangente. No lo controlé.

---

## 7. Cómputo

### 7.1 Familias con estructura

Programa: `prueba_HI_familias.py`. Usa la búsqueda completa con poda de `buscar_sigma.py`. Cada solución pasa `control_F`.

| Familia | Puntos | Resultado | Nodos de la búsqueda |
|---|---|---|---|
| Sumas en `Z_9`, `Z_3 × Z_3` | 9 | solución | 15 y 9 |
| Sumas en `Z_10`, `Z_2 × Z_5`; `GK_10` | 10 | solución | 33, 56 y 16 |
| Hiperóvalo de `PG(2,8)` con recta exterior | 10 | solución | 56 |
| Cónica de `PG(2,9)` con recta exterior | 10 | solución | 27 |
| Sumas en `Z_11`; cónica de `PG(2,11)` con tangente | 11 | solución | 523 y 18 |
| Sumas en `Z_12`, `Z_2 × Z_6`; `GK_12` | 12 | solución | 1.377, 821 y 959 |
| Cónica de `PG(2,11)` exterior; cónica de `PG(2,13)` secante | 12 | solución | 1.008 y 1.271 |
| Sumas en `Z_13` | 13 | solución | 1.598 |
| Sumas en `Z_14`; `GK_14`; cónica de `PG(2,13)` exterior | 14 | solución | 404, 1.544 y 1.568 |
| Sumas en `Z_15` | 15 | solución | 2.145 |
| Sumas en `Z_16`, `Z_2 × Z_8`, `Z_4 × Z_4`, `Z_2 × Z_2 × Z_4`, `Z_2^4`; `GK_16` | 16 | solución | entre 26.328 y 86.826 |
| Sumas en `Z_17`; cónica de `PG(2,16)` exterior | 17 | solución | 27.090 y 121.352 |
| Hiperóvalo de `PG(2,16)` con recta exterior | 18 | solución | 262.370 |
| `GK_18`; sumas en `Z_3 × Z_3 × Z_2` | 18 | solución | 254.224 y 9.293 |

Registros: `prueba_HI_familias_chicas.log`, `prueba_HI_familias_medianas.log`, `prueba_HI_familias_grandes.log`.
Las familias de grupos y `GK` ya están cubiertas por los Teoremas Z2, C y el Corolario GK cuando el grupo es `Z_n` o `Z_2^n`. Los grupos no cíclicos distintos de `Z_2^n` (`Z_3 × Z_3`, `Z_2 × Z_6`, `Z_4 × Z_4`, `Z_2 × Z_2 × Z_4`, `Z_2 × Z_8`, `Z_3 × Z_3 × Z_2`) y los arcos de planos proyectivos no tienen prueba: para ellos es solo cómputo.
Los arcos son el caso geométrico original: `R` sobre una cónica o un hiperóvalo, `L` una recta.

Ninguna búsqueda terminó sin solución. Ninguna se cortó por tope.

### 7.2 El zigzag fuera de las clases probadas

Cómputo hecho en la sesión, sin programa guardado. Lo dejo como observación.
- Sumas de subconjuntos al azar `A ⊆ Z_N`, con `N` entre `k` y `3k`: el zigzag de `A` falla seguido. Falla en 44 de 60 casos con `k = 12`.
- Sumas de subconjuntos al azar de enteros: el zigzag falla poco. Hallé 7 fallas en unos 15.000 conjuntos con `k` de 5 a 9. Ejemplo: `A = {4, 5, 6, 8, 10, 12, 14}`.
- En esas 7 fallas, casi todo `σ` sirve: por ejemplo 5.012 de 5.040 con `A = {4, 5, 6, 8, 10, 12, 14}`. El orden natural `0, 1, …, k − 1` sirve en todas.
- Conclusión: el zigzag es una regla para intervalos y para `Z_n` completo, no para patrones de sumas en general.

### 7.3 Grado fusionado a lo sumo 2

Pregunta: si cada punto está en a lo sumo 2 pares fusionados, ¿sirve todo `σ`? Con a lo sumo 1 es el Corolario D1 (probado).
Programa: `prueba_HI_grado2.py`. Arma patrones al azar sin pasar el grado fusionado pedido. Con `k ≤ 8` prueba todos los `σ`.

| Puntos | Patrones | `σ` probados por patrón | Patrones con algún `σ` inválido |
|---|---|---|---|
| 6 | 2.000 | todos (720) | 0 |
| 7 | 600 | todos (5.040) | 0 |
| 8 | 40 | todos (40.320) | 0 |
| 10 | 300 | 2.000 al azar | 0 |
| 12 | 200 | 2.000 al azar | 0 |

Registro: `prueba_HI_grado2.log`. Es evidencia fuerte para un **Corolario D2** sin probar: con grado fusionado a lo sumo 2, todo `σ` sirve.

Control: con grado fusionado a lo sumo 3 ya hay `σ` inválidos. Con `k = 6`, 23 de 100 patrones tienen alguno.
**Por qué no sale la prueba con el Lema D.** Al poner `v` delante, los colores viejos de `A⁺` son a lo sumo 2: los de los pares fusionados de `v`. Si son 2, `c_1` y `c_2`, hace falta un color de `x` entre ellos en `ω'`. Nada en la inducción controla dónde quedan `c_1` y `c_2` respecto de los colores de `x`. Hace falta una hipótesis más fuerte sobre `ω'`, y no la hallé.

### 7.4 Patrones duros por búsqueda local

Programa: `prueba_HI_duros.py`. Busca patrones con pocos `σ` válidos en una muestra fija de órdenes. Cuando llega a cero en la muestra, corre la búsqueda completa.

| Puntos | Reinicios | Muestra de `σ` | Menor cantidad de `σ` válidos en la muestra | Búsqueda completa |
|---|---|---|---|---|
| 8 | 12 | 1.500 | 58 (exacto: 1.804 de 40.320, el 4,5 %) | solución en los 12 |
| 9 | 8 | 2.000 | 11 | solución en los 8 |
| 10 | 6 | 3.000 | 4 | solución en los 6 |

Registro: `prueba_HI_duros.log`. La búsqueda local nunca llevó la muestra a cero. Los patrones más duros son densos: casi todos los lugares tienen 4 o 5 pares.
Con 9 puntos el más duro es una 1-factorización casi perfecta de `K_9` (9 lugares de 4 pares). La búsqueda completa halló `σ` en 37 nodos.
Lectura: los `σ` válidos se vuelven raros, pero la búsqueda dirigida los halla rápido. No vi ningún patrón cerca de no tener solución.

---

## 8. Intentos que no funcionaron

- **Inducción con un punto obligado primero.** El Lema U y el Lema D piden controlar el primer punto de la solución de `V ∖ v`. La sesión principal halló patrones de 7 puntos donde un punto no puede ir primero. Entonces la hipótesis "cualquier punto primero" es falsa y no sirve para inducir.
- **Zigzag general.** Sirve en `Z_n` y en intervalos de enteros. Falla en subconjuntos (§7.2).
- **Lema J como inducción general.** Pide colores cruzados nuevos que cubran un lado. En un patrón cualquiera no hay una partición así.
- **Grado fusionado 2 por el Lema D.** Ver §7.3.

## 9. Ideas sin verificar

- **Estructura común de las pruebas.** En Z2, C y S los conjuntos `T_s` son uniones de pocas "capas" (niveles, intervalos de residuos). Los pasos piden alternar una capa contra otra, y `ω` se arma de adentro hacia afuera. Una prueba general podría buscar un `σ` que vuelva a los `T_s` intervalos en algún orden de los colores.
- **Grupos abelianos.** El coloreo `x + y` de un grupo con un subgrupo `H` de índice 2 se parte como `H ⊔ (g + H)`. Los colores cruzados forman la otra coclase y cubren `H`. El Lema J pide además un `ω` válido a la vez para `H` y para `H` trasladado por `2g`. Con `2g = 0` sale; en general no lo probé.
- **Grado fusionado 2**: la evidencia de §7.3 sugiere un Corolario D2. Falta una hipótesis más fuerte sobre `ω'` que sobreviva al Lema D.
- **Grafos cualesquiera** (dato de la sesión principal): la pregunta para grafos con coloreo propio vale de forma exhaustiva con 4 y 5 vértices. Daría una inducción que borra aristas o colores. No lo verifiqué.

## 10. Archivos

- `prueba_HI_clases.py` y `prueba_HI_clases.log`: control de los Teoremas Z2, C, S, el Corolario GK y los Lemas J y U.
- `prueba_HI_familias.py` y `prueba_HI_familias_chicas.log`, `prueba_HI_familias_medianas.log`, `prueba_HI_familias_grandes.log`: familias con estructura.
- `prueba_HI_grado2.py` y `prueba_HI_grado2.log`: grado fusionado a lo sumo 2.
- `prueba_HI_duros.py` y `prueba_HI_duros.log`: búsqueda local de patrones duros.

Cómo correr:
```
python3 prueba_HI_clases.py                       # unos 20 s
python3 prueba_HI_familias.py chicas 1000000      # segundos
python3 prueba_HI_familias.py medianas 3000000    # unos 6 minutos, por la cola
python3 prueba_HI_familias.py grandes 4000000     # por la cola
python3 prueba_HI_grado2.py 7 2 600 0 3           # todos los sigma, 600 patrones de 7 puntos
python3 prueba_HI_duros.py 8 1500 300 12 7        # búsqueda local, 8 puntos
```
