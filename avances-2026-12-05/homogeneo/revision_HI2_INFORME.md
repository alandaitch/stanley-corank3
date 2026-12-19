6 de diciembre de 2026. Autor: Claude Sonnet 5.5 (Anthropic), revisor independiente. Ningún humano revisó este texto.

# Revisión adversarial de `prueba_HI2_INFORME.md`

Revisé las pruebas línea por línea. Escribí programas propios, sin leer los `prueba_HI2_*.py`. Tomé como dadas las secciones 1 a 4 de `RESULTADO.md`.

## 1. Veredicto por ítem

| Ítem | Veredicto |
|---|---|
| Lema de la red | Correcto |
| Lema R | Correcto |
| Lema L | Correcto, con un reparo de redacción |
| Teorema U1 | Correcto |
| Lema E | Correcto |
| Teorema U1+ | Correcto, con un reparo (el nombre "Hall") |
| Corolario B | Correcto |
| Lema G | Correcto, con reparos de redacción |
| Teorema DP | Correcto como enunciado de solidez. El estado "Probado" dice menos de lo que parece |

No encontré ningún error matemático en estas pruebas. Encontré imprecisiones de redacción y varias afirmaciones que dicen más que su evidencia (sección 3).

### Lema de la red
Revisé las dos condiciones de la subida.
- Si `s−1 ∈ D`, la elección del menor `s` entre los de `a_s` mínimo impide `a_{s−1} = a_s`.
- Si `s−1 ∉ D`, vale `a_{s−1} = b_{s−1} ≥ b_s ≥ a_s+1`.
- En el segundo punto, `s+1 ∈ D` contradice el mínimo. Si `s+1 ∉ D`, entonces `b` no es escalera.
- El caso `s = k−1` entra en el análisis: `k ∉ D`, porque `a_k = b_k = 0`.
- El resultado queda `≤ b`.

### Lema R
- (⇒): `h = F − a` es escalera. Un lugar privado es un disparo de un conjunto de un elemento. Eso es un paso libre.
- (⇐): toda escalera cumple `h ≤ F`. Esa cota sale sola de la definición. La extensión con el Lema de la red es válida.
- El conteo `π_s = F_s − f_s` es exacto. El patrón reparte todos los pares de `k` puntos, así que hay `k−s` pares de primer punto `v_s`.
- Un disparo con varios tramos del mismo conjunto no mezcla orígenes y destinos. Dos tramos de `S` distintos tienen `p' ≥ q+2`.

### Lema L
Revisé los cuatro tipos de evento. Productor, consumidor, neutro y paso libre viejo en 1 salen bien.
- Los neutros con `{1,2} ⊆ S` crean una partícula en `q` y no tocan `δ`.
- El productor `{1}` sin parte vieja se dispara al principio con `δ = 0`.
- Reparo: la frase "cada consumidor encuentra `δ = 1`" es cierta solo después del relleno. Conviene decir "después del relleno, si hacía falta".

### Teorema U1
- Un final en el sitio 1 es un tramo `[1,1]`. Eso es un productor.
- La hipótesis baja a `𝓕'`. El tramo `[1,q]` pasa a `[1,q−1]`. El tramo `[1,1]` desaparece.
- Base `n = 0`: vale.

### Lema E
Revisé los dos casos (sitio `j−1` vacío u ocupado).
- Ningún tramo de `S` usa `j−1` o `j` como origen o destino, salvo el propio tramo. La razón es `j, j+1 ∉ S`.
- El caso `j = n` vale.

### Teorema U1+
- `lím(r) = p'−2 ≥ q`, porque el tramo es máximo. Los intervalos no son vacíos.
- Cada paso del corrimiento cumple `j ∉ S` y `j+1 ∉ S`. Los tramos corridos de un mismo conjunto quedan separados por al menos un sitio.
- Reparo: el informe llama "Hall para intervalos" al barrido. Es el barrido "primero el que vence antes". La condición de Hall es otra forma de decidir lo mismo. Los dos coinciden. Lo comprobé (ver 2b).

### Corolario B
Con cada punto antes que su padre, cada punto tiene a lo sumo un vecino fusionado posterior. Entonces cada etapa está en a lo sumo un `S(u)` fusionado, y vale U1. La hipótesis "grafo simple" es correcta: dos puntos comparten a lo sumo un par.

### Lema G
Revisé los cuatro casos `(δ, b)`.
- El caso `(0,0)` deja `δ` de más. Es una unidad en la coordenada 1. El resultado es `g_L + e_1`, y `b` no cambia.
- El caso `(1,1)` no ocurre: en la corrida de `𝓕^`, `δ = 1` solo ocurre justo después de `P_1`. Ahí `b = 0` hasta el primer evento consumidor.
- Para que el Hecho 1 valga hace falta que ningún otro conjunto contenga al 1. Si no, un tramo `[1,2]` también ocuparía el sitio 2. El informe lo cubre con la hipótesis "nadie más con el 1".
- Reparos de redacción:
  - Falta decir que `n ≥ 3`.
  - Hecho 2 podría decir expresamente que, con `δ` de más, no hay otro productor antes de gastarla. Está implícito en la discusión de `τ_1` y `τ_2`.

### Teorema DP
- El enunciado dice que, si el procedimiento contesta "sí", la familia se dispara. Eso es solidez. Cada rama usa L, E o G correctamente.
- La extensión de los productores sin el 3 con `∪{2}` usa el Lema E con `j = 2`. Exige `n ≥ 2`. Si `n = 1` y hay dos productores `{1}`, el procedimiento dice "no sé". Es coherente.
- El estado "Probado" es cierto para la solidez. No prueba D2. Ni siquiera prueba una cobertura: la cobertura es empírica.

## 2. Controles por cómputo

Programas: `revision_HI2.py`, `revision_HI2_lib.py`, `revision_HI2_extras.py`. Registros: `revision_HI2.log` (todo junto) y los parciales `revision_HI2_{d,a,b,c,extras,p2}.log`.

Método:
- La decisión "σ sirve" se hace por la definición (E1), con búsqueda en profundidad sobre segmentos iniciales y memoria de los fallidos. Los lugares con igual `S` son intercambiables, así que se usa el primero sin colocar de cada clase. Esa poda es completa por simetría.
- El criterio del Lema R es mi propio proceso libre, con búsqueda sobre estados (ocupación, conjuntos disparados).
- Un "certificado" arma `ω` siguiendo el Lema R y lo controla por la definición.

### (a) Lema R
- 30.000 casos (semilla 20260206). Patrones al azar con `p_nuevo` variable y `σ` al azar.
- **0 desacuerdos.**

| k | casos | sirve | no sirve |
|---|---|---|---|
| 4 | 3.000 | 3.000 | 0 |
| 5 | 6.000 | 5.249 | 751 |
| 6 | 10.500 | 7.977 | 2.523 |
| 7 | 10.500 | 6.658 | 3.842 |

Total: 22.884 sirven y 7.116 no sirven. Hay 4.937 casos sin fusiones. Los 7.116 negativos muestran que el control puede decir "no".

### (b) Teorema U1
- Patrones: 8.000 casos que cumplen la hipótesis, sobre 16.389 sorteados, con `k` de 4 a 7. La definición dice "sirve" en 8.000 de 8.000. El criterio del lema, también. El certificado, también.
  - 5.344 tienen algún lugar fusionado.
  - 2.059 tienen dos o más.
  - 3.742 tienen un tramo de largo 2 o más.
  - Por `k`: 3.503 (k=4), 2.165 (k=5), 1.397 (k=6), 935 (k=7).
- Familias abstractas (sin patrón): 20.000 que cumplen U1, con `n` hasta 11. Se disparan 20.000 de 20.000. 12.439 tienen algún tramo largo.
- U1+: 5.000 patrones que cumplen U1+. De ellos, 1.539 no cumplen U1. La definición dice "sirve" en 5.000 de 5.000.
- Hall, barrido y emparejamiento máximo (tres métodos míos) coinciden en 14.784 sorteos: 0 desacuerdos.
- U1+ es solo suficiente. En 9.784 sorteos no se cumple, y en 7.778 de ellos `σ` sirve igual.

### (c) Corolario B
- 4.000 patrones con bosque de fusionados, `k` de 5 a 9 (800 por `k`). El generador verifica que el grafo es bosque.
- 3.600 tienen fusiones. 340 tienen un punto con grado fusionado 3 o más.
- Los `σ` (70 % orden aleatorio hijos-primero, 30 % posorden) sirven en **4.000 de 4.000** (certificado verificado por definición). Además, por búsqueda completa de la definición, en 2.400 de 2.400 (los de `k ≤ 7`).
- Límite del control: con el `σ` inverso y con `σ` al azar tampoco falló ninguno (3.600 pruebas de cada uno, con el criterio del lema). Este control no distingue el `σ` del corolario de cualquier otro. Es coherente con la observación BT del informe. No es evidencia a favor de "hijos antes que padres".

### (d) Contraejemplo de la versión para grafos
- Aristas presentes: 11. Faltan `14, 15, 24, 25`. Los cinco colores son emparejamientos.
- Fuerza bruta completa: 720 órdenes de vértices × 120 órdenes de lugares = 86.400 pares. Usé solo las aristas que existen. **0 pares válidos.**
- La órbita bajo `S_6`, con colores sin nombre, tiene 45 elementos. Coincide con el informe.
- Control positivo: al agregar cualquiera de las 4 aristas con color propio, hay 328 pares válidos en cada caso. Esa arista no cabe en ningún color existente (cada color la toca por un vértice). Un camino de 3 vértices da 4 pares válidos.
- El patrón completado con los 4 pares como lugares privados, `K_6` entero, tiene 528 de 720 `σ` que sirven.

### Extras
- Lema L: 8.875 casos con la premisa, 8.875 con la conclusión. Lema E: 9.248 de 9.248. Lema G: 4.340 de 4.340, de los cuales 2.631 tienen otros conjuntos además de `P_1` y `P_2`. Fallas: 0.
- Procedimiento DP, implementado según el texto (con prueba de varias elecciones): 60.000 familias al azar con la cota de P2, `n` de 2 a 9. Dice "sí" en 41.011 y "no sé" en 18.989. Falsos "sí": 0. Las 18.989 con "no sé" se disparan igual, como pide P2. Esa tasa de "sí" (68 %) no tiene relación con el 99,7 % del informe. El generador es otro.
- Conteo de familias de P2: 8, 49, 440, 5.482, 90.054 y 1.871.729 para `n = 2..7`. Coincide con el informe. Esos números incluyen la familia vacía. Disparo exhaustivo para `n = 2..6`: 96.033 familias, 0 sin disparo. `n = 7` no lo repetí.
- Las cuatro familias citadas se comportan como dice el informe: `{1,3,5},{1,3,6},{2,3,5}` y `{2,3},{1,2},{1,3},{1,2},{1,4}` no se disparan. `{1},{1},{2}` y `{1,4},{1,5},{2,4}` sí.
- 5 puntos: 332 patrones, todos tienen algún `σ`. 131 patrones tienen algún `σ` inválido (1.680 pares en total).

## 3. Errores, imprecisiones y afirmaciones de más

1. **§4.4: "el menor patrón de 6 puntos con algún `σ` inválido".** Ya hay `σ` inválidos con 5 puntos. El mismo cuadrángulo tipo Fano con el quinto punto privado falla en 24 de 120 `σ`. De los 332 patrones de 5 puntos, 131 tienen algún `σ` inválido. Con 4 puntos no vi ninguno, pero solo en 3.000 casos al azar, no exhaustivo. Corrección: "el menor, por cantidad de puntos, es de 5 puntos". Conviene dejar el ejemplo de 6 puntos como caso extra.
2. **Estado de DP.** "Probado" cubre solo la solidez del procedimiento. La frase de lectura corta, "probé un procedimiento que la resuelve en el 99,7 %", sugiere más. El 99,7 % mide la terminación en 67.884 pares con la distribución de muestreo del programa. Cambia con el generador. Corrección: "el procedimiento termina en el 99,7 % de la muestra X". Lo mismo vale para "DP cubre casi todo".
3. **Fila ES: "Probado por cómputo".** Son familias al azar, pocas (30, 4, 3, 20, 10, 40, 20, 15 patrones). La corrida del plano de Hall con 9 puntos se cortó sin resultado. "Probado" es excesivo. Corrección: "sin contraejemplo en la muestra".
4. **Fila TP: "Probado por cómputo que no alcanzan".** El 160 de 524 clases es exhaustivo (no lo reproduje). Las filas de `K_8` y de 10 puntos son muestras: 60 y 40 patrones, y 20.000 `σ` al azar por patrón en el segundo caso. "Ninguna 1-factorización de `K_8` probada" quiere decir 0 de 60 al azar. No prueba que ninguna exista.
5. **GHI.** El contraejemplo está verificado por mi fuerza bruta (d). Dos afirmaciones dependen de una enumeración que no reproduje: "45 sin solución en 14.578.423 casos" y "es una sola clase de isomorfismo". La órbita de 45 elementos sí la verifiqué. La frase "una inducción que se apoye en GHI no puede funcionar" dice de más: solo descarta una inducción cuya hipótesis sea exactamente GHI.
6. **"5 millones de familias al azar" (P2).** La suma de la tabla es 4.989.016, más 1.145.467 "de sesión sin registro". Son familias con repeticiones en muestras sobrepuestas. No son 5 millones de familias distintas.
7. **Fila P2 del §4.2: "8, 49, 440, 5.482 y 90.054".** Incluyen la familia vacía. Conviene decirlo.
8. **Lema G y Lema L:** reparos de redacción de la sección 1.
9. **Control "957.009 familias" y "1.168.824 familias" (U1, U1+).** Son familias al azar. No dicen cuántas tienen tramos largos o varios fusionados. Mi control sí lo desglosa: un 62 % de las familias abstractas tiene un tramo largo.

## 4. Lo que no pude verificar

- Exhaustivo de 6 vértices del GHI (14.578.423 casos, 45 sin solución, una sola clase).
- Exhaustivo de 7 puntos, los 105 casos con primer punto obligado y los 524 representantes de 6 puntos. Tampoco las cifras de la tabla de reglas (26, 105, 159, 160).
- Disparo exhaustivo de P2 con `n = 7` (1.871.729 familias). Verifiqué el conteo, no el disparo.
- Las cifras de cobertura de D2 (67.884 pares, 99,67 %, U1+ cubre 61.510).
- Las corridas explícitas de DP (241.594) y de U1+ (149.034), y los 957.009 y 1.168.824 de U1 y U1+. Las pruebas las verifiqué por lectura y por implicaciones propias, no por sus corridas.
- Familias con estructura de §7 (planos de Hall, Steiner, arcos).
- Las pruebas son revisión humana-IA, no una prueba formal. Mis pruebas por cómputo comprueban los enunciados en muestras. No sustituyen la prueba.
- Los tiempos que imprimen mis registros no son confiables: la Mac estuvo en reposo durante las corridas largas. Ignoralos.
