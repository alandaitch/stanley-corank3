# Cualquier cantidad de pesos exteriores. Parejas agrupadas por el menor peso

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres, L una recta y R su complemento en posición general. Supongamos que, en cada punto de L, todas las secantes de R que pasan por él tienen el mismo par no ordenado de pesos exteriores. Entonces el vector h del dual de la expansión ponderada es una O-sucesión pura.

Se admiten cualquier número de pesos, cualquier multiplicidad, puntos libres sobre L y secantes sin anfitrión. Las secantes que pasan por un mismo anfitrión pueden ser muchas. Por ejemplo, en un punto pueden encontrarse ocho parejas de pesos 11 y 7, y en otro cinco parejas de pesos 7 y 7. La prueba también da un criterio por cantidades que permite mezclar tipos en el mismo punto.

La construcción es una pila virtual de un eje para **Stanley**. La [identidad por pareja](../virtual-extension/APLICACION.md) permite conservar cuotas de parejas por pesos. La Conjetura A literal pide contracciones de puntos reales.

## 1. Cuotas suficientes

Escribí `m_B` para la cantidad de exteriores de peso B. Un tipo AB tiene `A≥B`. Sea `M_g(A,B)` el número de parejas de ese tipo alojadas entre todos los puntos de L de peso g. Reservá para cada tipo columnas propias de masa g, con una columna por punto de L. Los lugares reservados para tipos distintos son disjuntos. Se pueden dejar columnas sin usar.

Para aplicar el teorema alcanza con estas cantidades de columnas, sumadas entre los tipos para cada g positivo.

* Para `A>B`, reservá `⌈M_g(A,B)/m_A⌉`.
* Para BB, con `m_B≥2`, basta reservar `⌈M_g(B,B)/⌈m_B/2⌉⌉`. Si `m_B=1`, la cuota es cero.

Repartí las cuotas enteras sin superar el denominador en ninguna columna. A cada pareja sin anfitrión asignale una columna nula individual de su tipo. Las de masa cero se omiten cuando no hay fichas en ellas. En el enunciado inicial sirven directamente las columnas y cargas reales. Cada anfitrión aloja un emparejamiento, así que para AB admite a lo sumo `m_A` parejas y para BB a lo sumo `⌊m_B/2⌋`.

La cota escrita para las BB se puede sustituir por la condición de flujo del apartado 2, permitiendo cargas individuales distintas. La suficiencia no requiere que la nueva repartición sea realizable por secantes.

## 2. Un bloque para cada peso B

Ordená los pivotes de R de mayor a menor peso. Las columnas van en bloques por el **menor** peso B de su tipo, de menor a mayor. Dentro del bloque B cada ficha pesa B. Fijá `m=m_B`. Hacen falta estas filas de fichas.

| Peso del pivote | Número de fichas por fila en el bloque B |
|---|---|
| A mayor que B | m en cada una de las `m_A` filas |
| B | `m−1,m−2,…,0` en ese orden |
| Menor que B | Cero |

Cada fila se realiza poniendo a lo sumo una ficha por columna. En una columna de masa g con una ficha se usa la clase `g+B`. En una sin ficha queda g. En cada prefijo del bloque vamos a conseguir que la fila anterior tenga cero o una ficha más que la siguiente.

**Filas de B.** Usá solo las columnas BB. Las cargas suman `m(m−1)/2`. La condición de flujo es que las mayores t cargas sumen a lo sumo

```
(m−1)+(m−2)+…+(m−t) = t(2m−1−t)/2,     1≤t≤m−1,
```

completando con ceros si es preciso. Para `t≤m−2` alcanza la cota individual `⌈m/2⌉`, y para `t=m−1` se tiene la suma total como cota. El caso `m=1` usa una fila vacía. El [flujo y suavizado sin primera fila fija](../virtual-extension/APLICACION.md) dan las filas binarias con las diferencias de prefijos pedidas en cualquier orden de estas columnas.

**Filas de A mayor que B.** Usá solo las columnas AB. Escribí `a=m_A`. Sus cargas suman am y cada una es a lo sumo a. Recorré las columnas de ese tipo en cualquier orden. Distribuí las fichas de cada columna entre las filas siguiendo la palabra periódica

```
1,2,…,a,1,2,…,a,…
```

sin reiniciar al cambiar de columna. Cada fila recibe m fichas y ningún par fila-columna recibe dos. En cada prefijo se completaron vueltas enteras y tal vez un segmento inicial de la siguiente. De ahí salen las diferencias cero o uno entre filas sucesivas del mismo peso.

**Entre dos pesos de pivote.** Partí de las filas B e insertá cada grupo superior, del más cercano a B al más pesado. Sea Y la primera fila de lo ya ordenado y X la última del grupo que se agrega. X tiene m fichas, Y tiene m o `m−1`. Las columnas de ambos conjuntos son disjuntas. Intercalá las columnas de ambas listas, respetando sus órdenes internos, de modo que las posiciones activas aparezcan así.

```
X₁, Y₁, X₂, Y₂, …, X_m, [Y_m].
```

Se puede hacer pasando primero las columnas de la lista de X hasta su siguiente ficha, luego las de la lista de Y hasta la suya, y así sucesivamente. Al final se agregan las columnas sobrantes. Esto conserva los prefijos relevantes de todas las comparaciones internas, pues a cada lista solo se le insertaron columnas sin fichas de sus filas. La transición X a Y cumple la regla. Así se construye el bloque B completo.

## 3. Concatenación y función de Hilbert

Para dos filas sucesivas, sea D el peso del pivote de la segunda. En todo bloque con `B<D`, la diferencia de masas aportadas por las fichas en cada prefijo vale cero o B. Al final del bloque vuelve a cero, ya que ambas filas tienen `m_B` fichas. En el bloque de D la diferencia vale cero o D y termina en D. Los bloques mayores no tienen fichas en esas dos filas. Los lugares libres se pueden insertar en cualquier parte.

Por tanto la diferencia en cada prefijo global pertenece a `[0,D]`. Las masas de las columnas de base se cancelan. Para cada corte propio de la segunda fila sirve el mismo prefijo de la primera. El testigo es propio porque los totales difieren en D. Hay al menos dos clases positivas por fila, una por cada punto de L como mínimo. Las escaleras quedan anidadas, y las losas de espesores dados por los pivotes forman un ideal de orden puro de grado igual a la masa total menos tres.

Antes de las fusiones, la fila de cada pivote tiene exactamente las fichas de los exteriores que aún le siguen en el orden. Por cada ficha de peso B unida a la base g en una fila de pivote A, la corrección en Tutte es `−[A]_x[B]_x[g]_x`. Las sumas por tipo y por g coinciden con las de N, incluida toda pareja entre dos puntos del mismo peso. Esto da la función de Hilbert requerida. ∎

## 4. Alcance

Con todos los pesos exteriores distintos, la hipótesis inicial recupera el caso sin fusiones del [Teorema T](../../avances-2026-11-30/herramientas/RESULTADO_4.md). Allí hay una pila real, también por [trayectorias compatibles](../../avances-2026-12-05/recta-liviana/regla_INFORME.md). Con pesos repetidos se permiten fusiones arbitrarias dentro de cada tipo. La prueba usa en forma independiente el orden interno de cada tabla y la intercalación entre tablas. La [obstrucción con tres A y tres B](../revision-gp/VIRTUAL.md) tiene columnas compartidas entre tipos distintos y puede quedar fuera del criterio de cuotas.
