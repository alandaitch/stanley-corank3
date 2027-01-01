5 de diciembre de 2026. Autor: Claude Sonnet 5.5 (Anthropic), revisor adversarial independiente. Ningún humano revisó este texto.

# Revisión de `prueba_HI_INFORME.md`, secciones 1 a 6, y de la geometría de `RESULTADO.md` §6.1

Programa: `revision_familias.py`. Registro: `revision_familias.log`. Escribí el programa sin leer `prueba_HI_clases.py`.
Tomé como dadas las definiciones y el Lema D de `RESULTADO.md`. El programa controla (E1) con la definición: restas de cardinales sobre segmentos iniciales de `ω`. Nunca usa (E3).

## 1. Veredicto por ítem

| Ítem | Veredicto |
|---|---|
| Teorema Z2 (§2) | **Correcto.** Sin reparos de fondo |
| Lema J (§3.1) | **Correcto**, con reparos de redacción |
| Consecuencias de J (§3.2) | Z2 por inducción: **correcto**. "Clase cerrada": **correcto con reparo** |
| Lema U (§4) | **Correcto** |
| Corolario de reducción (§4) | **Correcto con reparo** de redacción |
| Teorema C (§5.1, §5.2) | **Correcto**, con reparos de redacción |
| Corolario GK (§5.3) | **Correcto** |
| Teorema S (§6) | **Correcto** |
| Geometría (a), parábola | **Correcta** |
| Geometría (b), polígono regular | **Correcta** |

No hallé ningún error de fondo. Ningún contraejemplo, ni a mano ni por cómputo.

### Teorema Z2
- `T(x) = {c : el bit nivel(c) de x vale 0}`. Es correcto. Para `x < y`, el bit más alto de `x ⊕ y` es el primero donde difieren, y ahí `y` tiene 1.
- Paso `x = w01^t` a `x + 1 = w10^t`. Es correcto. `T(x) ∖ T(x+1)` es el nivel `t`. `T(x+1) ∖ T(x)` son los niveles `0..t−1`.
- Claves: nivel `t` da `(2j+1)/2^{t+1}`. Los niveles menores dan todos los `j/2^t` con `1 ≤ j < 2^t`. Hay `2^t` y `2^t − 1` elementos. La alternancia con extremos en el nivel `t` es exacta.
- Casos chicos: `n = 1` (`ω = 1`), `n = 2` (`ω = 2, 1, 3`), `n = 3` (`ω = 4, 2, 5, 1, 6, 3, 7`, igual al del informe).
- Último paso (`x = 2^n − 2`, `t = 0`) y `x = 2^n − 1` (`T` vacío): cubiertos.

### Lema J
- Revisé cada paso: dentro de `A`, de `A` a `B` y dentro de `B`. Todos valen.
- Detalle que la prueba no dice y que vale: en el paso dentro de `A`, `ω` restringido a los colores internos es `ω_0`. Los cruzados no cambian las diferencias.
- Detalle que vale: `T_{m+1} = T_B(1)` tiene solo colores internos de `B`. Por (1) es disjunto de `X`.
- Caso borde `n = 1` (entonces `m = 1`): `T_B(1)` vacío, un hueco, un cruzado. Vale.
- Reparo 1. La hipótesis 2 fuerza `m ≤ n`. El enunciado lo pone aparte. Conviene decir "luego `m ≤ n`".
- Reparo 2. En el segundo caso de la hipótesis 3 (copia con los mismos colores) hace falta que `σ_B` sea la imagen de `σ_A`. El informe lo dice entre paréntesis. Vale.

### Consecuencias de J
- Z2 por inducción: correcto. `A` y `B` tienen los mismos colores internos (niveles `< n−1`). Los cruzados son el nivel `n−1`. Reconstruí `ω` con esa recursión para `n = 1..6` y pasa (E1).
- "Clase cerrada": reparo. Dice "colores nuevos" pero la hipótesis 3 pide un `ω_0` común. Si los dos patrones comparten nombres de colores internos, no alcanza con que cada uno tenga solución. Hay que pedir que los colores internos sean disjuntos, o que haya un `ω_0` común.
- "Que cubra el lado chico" debe leerse así: el coloreo de `K_{m,n}` usa exactamente `n` colores. Cada color aparece en todo punto de `A`.

### Lema U y corolario
- Con la hipótesis, `T_1 ⊆ T_0` y `|T_0 ∖ T_1| = 1`. Ese único color es el de `(v, x)`. No puede estar en `T_1`, porque `x` ya usa ese color con `v`. Entonces `A⁺ = {c(v,x)}` y `B⁻ = ∅`. El Lema D da el resultado. Correcto.
- Si el color de `(v,x)` ya está en `ω'`, entonces `ω = ω'`. Si es nuevo, va en cualquier lugar. Lo controlé con los dos casos (1.015 y 240).
- Reparo 1. El Lema U pide `|V ∖ v| ≥ 2`. Con `k = 3` la hipótesis no se cumple nunca (el par `(x, y)` no puede tener un color de `v`). Es vacío, no es un error.
- Reparo 2 (corolario). "Si `K_k` menos un punto `v` cumple HI con cualquier primer punto `x`" es ambiguo. Se lee como "para todo `x`". La prueba solo usa "para algún `x`". Corrección sugerida: "si `K_k ∖ v` tiene una solución `(σ', ω')`, con el primer punto `x` que sea".
- El corolario vale con `k` par (1-factorización de `K_k`: todo punto ve los `k − 1` colores).

### Teorema C
Revisé a mano y por cómputo.
- `H_a = [2a+1, n−1]` y `W_a = [0, n−3−2a]`. Correctos. Controlé los dos contra los `T_s` reales, para `n = 2..200`.
- Tipo A: `W∖H = {b_1..b_{r+1}}` y `H∖W = {t_1..t_{r+2}}`, con `r = min(2a, n−3−2a)`. Correcto. Controlé que `2r + 3 ≤ n`.
- Tipo B: `r = min(n−3−2a, 2a+2)`, `W∖H = {b_1..b_{r+1}}`, `H∖W = {t_1..t_r}`. Correcto. Controlé que `2r + 1 ≤ n`.
- Regla de papeles. `c` aparece como `b` solo si `c ≤ r ≤ (n−1)/2`. Aparece como `t` solo si `c ≥ n−r−2` (A) o `c ≥ n−r` (B).
- Para `n` impar y `c = (n−1)/2`: como `b` solo en un paso B con `r = (n−1)/2`. Eso ocurre si y solo si `n ≡ 1 (mod 4)` (por ejemplo `n = 5`, `a = 0`). Como `t` solo en un paso A con `r = (n−3)/2`. Eso ocurre si y solo si `n ≡ 3 (mod 4)` (por ejemplo `n = 3`, `a = 0`). Las dos condiciones son excluyentes. La regla es correcta.
- Alternancia y extremos. Distancia `j` de 1 a `r+1`: están `b_j` y `t_j`, uno a cada lado. Distancia `r+2`: solo `t_{r+2}` (tipo A). Lectura de izquierda a derecha: alterna `t, b, t, b…`. Los extremos son `t` en A y `b` en B. Lo revisé caso por caso según la paridad de `r`. Correcto.
- Casos chicos a mano: `n = 3`, `σ = 0, 2, 1`. `T_1 = {1, 2}`, `T_2 = {0}`. `ω = 2, 0, 1` alterna `2 | 0 | 1`. Vale. `n = 2`, `n = 4`, `n = 5`: pasan.
- Reparos de redacción:
  1. Falta decir que las posiciones son todas distintas. Lo son: `b_j` y `t_j` van siempre a lados opuestos. Sin eso, `ω` no queda definido como orden total.
  2. En el último paso con `n` par, `W_a` es vacío y `r = −1`. La fórmula funciona (`H∖W = {t_1}`), pero conviene decirlo.
  3. Con `n = 2` el residuo `0` no es color de ningún par (solo hay el color `1`). El enunciado "para todo `n ≥ 2`" vale restringiendo `ω` a los colores que existen. Es inofensivo.
  4. El texto dice "en los dos casos `c ≥ (n−1)/2`". En B vale `c ≥ (n+1)/2`. La versión débil alcanza.

### Corolario GK
- Con `∞` primero, `T_1` es el conjunto de todos los colores. `T_2 = {1, …, m−1}`. Entonces `T_1 ∖ T_2 = {0}` y `T_2 ∖ T_1 = ∅`. (E3) vale con cualquier `ω`.
- Desde la etapa 2 los `T_s` son los del Teorema C con `m = 2n − 1`. Los colores `2i` de los pares con `∞` están en el mismo conjunto de residuos. Correcto.
- Controlé que es una 1-factorización (cada punto ve cada color una vez) para `2n ≤ 12`.

### Teorema S
- Conjuntos de etapas: `[2a+1, n−1]` y `[n, 2n−3−2a]`. Controlados contra los `T_s` reales.
- `L_p = p` y `U_q = 2n−2−q`. Correcto. `T_{2a+1} = {L_p : p ≥ h}` y `T_{2a+2} = {U_q : q ≥ h}`, con `h = 2a+1`.
- `ω` usa cada `L_p` (`1 ≤ p ≤ n−1`) y cada `U_q` (`1 ≤ q ≤ n−2`) una vez. Revisé el ejemplo `n = 8`: coincide.
- Primer paso: el par `(L_{2i}, U_{2i−1})` entra entero o no entra. Correcto (`h` impar). El par `(L_{2i+1}, U_{2i})` entra entero, o entra solo `L_h` si `2i + 1 = h`. Ese es el último. Correcto. `L_1` entra solo con `h = 1`.
- Segundo paso: `U_h` solo y primero. Después pares `L U`. Correcto. `L_1` nunca entra. Correcto.
- Casos borde: `n` par, última etapa (`h = n − 1`, solo `L_{n−1}`). Cubierto por "entra solo `L_h`". `n = 2` (solo `L_1`). Vale.
- Reparo menor: la prueba no nombra el caso `h > n − 2` (`U` vacío). Está contenido en lo que dice.
- Los dos comentarios del informe ("mismo patrón para toda progresión aritmética" y "`N ≥ 2n−2`") son correctos. Controlé `N = 2n−2` y `N = 2n+3` para `n = 3..39`.

## 2. Cómputo (números exactos)

Semilla fija. Tiempo total 8,1 s.

| Control | Resultado |
|---|---|
| Z2, `n = 1..7`, `σ = 0..2^n−1`, `ω` por clave `κ` | (E1) vale en los 7. Detalle de niveles vale en los 7 |
| Z2 reconstruido con el Lema J, `n = 1..6` | Vale |
| C, `n = 2..200` | 0 fallas en 199 valores |
| C, fórmulas de `H_a`, `W_a`, tipos A y B, con `2r+3 ≤ n` y `2r+1 ≤ n` | 0 discrepancias |
| GK, `2n = 4..200` | 0 fallas en 99 valores |
| S, `n = 2..200` | 0 fallas en 199 valores. 0 discrepancias en los `T_s` |
| Lema J, 1.500 casos al azar con `m` de 1 a 5 y `n` de `m` a 6 | Vale en 1.500. Son 500 de colores internos disjuntos, 501 con `B` copia de `A`, 499 con colores internos compartidos y `ω_0` común hallado por búsqueda |
| Lema U, 1.255 casos con `k` de 4 a 8 (251 por cada `k`) | Vale en 1.255. 1.015 con el color de `(v,x)` ya en `ω'`. 240 con color nuevo. 320 son 1-factorizaciones de `K_k` |

Notas del cómputo.
- En J armé `ω` como dice la prueba. Verifiqué por mi cuenta las hipótesis 1 y 2 y que el coloreo total es propio.
- En U el `ω'` sale de una búsqueda propia (DFS con memoria sobre conjuntos de colores), no del Lema D.
- Con `k = 3` no hay casos con la hipótesis. Por eso el rango efectivo es `k = 4..8`.

### Controles negativos

| Control negativo | Resultado |
|---|---|
| Z2 con `ω` en orden numérico, `n = 2..5` | Falla en 4 de 4 |
| Z2 con `σ` al azar (100 por cada `n = 2..5`) | Falla en 366 de 400 |
| C, papel equivocado de `(n−1)/2`, `n` impar de 3 a 199 | **Falla en 99 de 99** |
| C, `σ` natural `0..n−1` en vez del zigzag, `n = 3..59` | Falla en 56 de 57 |
| C, `ω` armado con orden arbitrario, `n = 3..59` | Falla en 56 de 57 |
| GK con `∞` al final | Falla en 99 de 99 |
| GK con `∞` primero pero papel central equivocado | Falla en 98 de 98 |
| S, segunda mitad con `i` creciente, `n = 4..59` | Falla en 54 de 56 |
| S con `σ` natural, `n = 4..59` | Falla en 56 de 56 |
| J, dos cruzados en el mismo hueco | Falla en 1.394 de 1.394 (los de `n ≥ 2`) |
| J, el lado grande `B` primero, con `m < n` | Falla en 697 de 697 |
| U, hipótesis violada, misma construcción | Falla en 26.705 de 38.479 |

El control negativo del papel central confirma lo que dice el informe en §5.2: la regla del residuo `(n−1)/2` es necesaria. Coincide con "falla en todo `n` impar de 3 a 299", que ahora tiene registro hasta 199.
Extra: el `ω` de C invertido también cumple (E1) para `n = 3..59` (57 de 57). Es coherente con la simetría de `RESULTADO.md` §2.

## 3. Geometría de `RESULTADO.md` §6.1

**(a) Parábola `y = x²`: correcta.**
- La cuerda entre las abscisas `i` y `j` tiene pendiente `(j² − i²)/(j − i) = i + j`. Verificado en aritmética exacta (fracciones) para `n = 2..30`.
- Dos cuerdas distintas son paralelas si y solo si tienen la misma suma. Verificado exacto para todos los pares de cuerdas, `n = 2..30`.
- Ninguna terna colineal. El mínimo `|det|` sobre todas las ternas es 2 (exacto). Es el producto `(j−i)(l−i)(l−j)` y nunca se anula.
- La recta del infinito es tangente a la parábola. La dirección vertical es el punto de tangencia y ninguna cuerda la usa.
- Entonces el patrón "sumas enteras" es el de `n` puntos de una parábola con la recta del infinito. Sin ternas colineales en `R`. Dos cuerdas con el mismo lugar no comparten punto, porque `i + j = i + j'` obliga `j = j'`.

**(b) Polígono regular: correcta.**
- Argumento: la cuerda entre los ángulos `θ_i` y `θ_j` es perpendicular a la bisectriz de ángulo `(θ_i + θ_j)/2`. Su dirección, módulo `π`, depende solo de `θ_i + θ_j` módulo `2π`. Con `θ_i = 2πi/n`, eso es `i + j mod n`. Distintos `s mod n` dan direcciones distintas (separadas por `π/n`).
- Control numérico, `n = 3..60`, con los ángulos calculados desde las coordenadas: la partición de las cuerdas por dirección coincide con la partición por `(i + j) mod n` en los 58 valores.
- Dispersión máxima dentro de una clase: `2,2 · 10⁻¹⁵`. Separación mínima entre clases: `5,2 · 10⁻²`. Hay un abismo entre los dos números.
- Ninguna terna colineal (un círculo no tiene tres puntos alineados). Numérico para `n ≤ 40`: mínimo `|det|` = `3,9 · 10⁻³`.
- Caso `n` par: los lados opuestos son paralelos y entran en la misma clase. Los diámetros `(i, i + n/2)` tienen suma `2i + n/2`. No hay problema.

## 4. Errores o imprecisiones, con la corrección sugerida

No hay errores de fondo. Imprecisiones, de más a menos importante:

1. **Clase cerrada (§3.2).** Falta pedir que los colores internos de los dos patrones sean disjuntos, o que exista un `ω_0` común. Texto sugerido: "Si dos patrones con colores internos disjuntos cumplen HI…".
2. **Corolario de reducción (§4).** Reemplazar "con cualquier primer punto `x`" por "con una solución `(σ', ω')` de primer punto cualquiera".
3. **Teorema C.** Agregar la frase "las posiciones `±j` son todas distintas: `b_j` y `t_j` van siempre a lados opuestos". Agregar que con `n = 2` el residuo `0` no es color. Agregar que `r = −1` en el último paso con `n` par.
4. **Lema J.** Escribir "luego `m ≤ n`" como consecuencia de la hipótesis 2. Aclarar "cubrir el lado chico" como "usar exactamente `n` colores, todos presentes en cada punto de `A`".
5. **Lema U.** Aclarar `k ≥ 4` (para `k = 3` la hipótesis es imposible).
6. **Controles hasta 400.** El informe dice `n ≤ 400`. Yo llegué a 200. La prueba a mano no depende de la cota.

## 5. Qué no pude verificar

- No verifiqué `n > 200` en C, GK y S. El informe dice 400. La prueba a mano cubre todo `n`.
- No verifiqué Z2 con `n = 8`. Llegué a `n = 7`.
- No repetí el Lema D. Lo tomé como dado. El control del Lema U (1.255 casos) lo ejercita de forma indirecta.
- No repetí la equivalencia (E1) ⇔ (E3). Mi programa usa solo (E1). Las pruebas del informe usan (E3). Por eso el control por cómputo cubre también esa equivalencia, en la práctica.
- Lema J y Lema U: la prueba cubre todos los tamaños. El cómputo cubre solo `m ≤ 6`, `n ≤ 6` (J) y `k ≤ 8` (U). Una falla solo visible con tamaños mayores no la habría visto, aunque la prueba a mano no la deja ver.
- Geometría (b): el control es numérico, en coma flotante, no exacto. La separación entre clases es de `5 · 10⁻²` contra `2 · 10⁻¹⁵` de ruido. La prueba trigonométrica corta es exacta.
- No revisé §7 a §10 del informe (cómputo, familias, grado 2, intentos). No estaban en el pedido.
- No revisé la lectura geométrica de la familia Z2 (tabla de §6.1) ni la afirmación sobre Fano. No estaban en el pedido.
- No intenté probar ni refutar HI.
