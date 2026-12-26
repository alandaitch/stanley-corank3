# Dos pesos exteriores y hasta una marca por ordinario

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea N simple de rango tres con una recta L. Fuera de L hay a puntos de peso A y m puntos de peso B en posición general, con `A≥B` y `a,m≥1`. Llamamos ordinarios a los m segundos. Una pareja mixta está formada por un punto de cada grupo. Los pesos de L son enteros positivos arbitrarios.

**Teorema.** Si las secantes mixtas encuentran en total a lo sumo m puntos distintos de L, vale Stanley. Se permiten secantes sin anfitrión. Se admite la coincidencia, en un mismo anfitrión, de parejas de los tres tipos AA, AB y BB.

La pila es virtual. La prueba usa la [corrección por pareja](../virtual-extension/APLICACION.md), así que la conclusión se refiere a la función de Hilbert. Se permite incluso el siguiente criterio por peso. Sean `n_g` los puntos de L de peso g, y `P_g,M_g,Q_g` los números de pares AA, AB y BB allí alojados. Basta que

```
Σ_(g>0) ⌈M_g/a⌉ ≤ m.
```

En efecto, para la restricción por cantidad de puntos basta contar los anfitriones originales. Para el criterio por peso se los puede reagrupar como sigue.

## 1. Reservas

En cada grupo de peso g reservá `r_g=⌈M_g/a⌉` columnas y repartí las `M_g` fusiones entre ellas sin superar a por columna. Es posible porque `2P_g+M_g≤a n_g`. Llamá `t_j` al número así fijado en cada columna, incluidos los ceros. Para las parejas AA reservá en cada columna capacidad

```
c_j = min(⌈a/2⌉, a−t_j).
```

La suma de capacidades alcanza para `P_g`. En efecto, cada sumando es al menos `(a−t_j)/2`. Elegí cargas enteras de AA dentro de estas capacidades. Para las BB usá las cargas verdaderas, acotadas por `⌊m/2⌋`. Agregá una columna de masa cero por cada AA o BB que no tenga anfitrión, con una sola carga del tipo correspondiente.

Marcá las columnas con `t_j>0` y completá hasta m marcas con columnas nuevas de masa cero. En cada fila de pivote A habrá una ficha B por marca. Una ficha puede quedar libre aun si la marca tiene masa positiva. Se harán exactamente `t_j` fusiones en la marca j.

## 2. Dos tablas unicolores

Borrá primero los a puntos de peso A y después los m de peso B. Construí la [tabla con primera fila prescrita](../virtual-extension/RESULTADO.md) para B con esas m marcas. La fila prescrita será la última de pivote A, y representa una ficha B por marca. Las m filas siguientes tienen `m−1,…,0` fichas y usan las cargas BB.

El orden de las columnas queda fijado. En él construí una tabla de fichas A en las a primeras filas, con sumas `a−1,…,0` y las cargas AA anteriores. La existencia en **cualquier** orden resulta del flujo y del suavizado sin primera fila fija de [Aplicación, §3](../virtual-extension/APLICACION.md). El único dato necesario allí es la cota `⌈a/2⌉`. Para a igual a uno la tabla es vacía.

En cada marca j elegí `t_j` filas de pivote A donde no haya ficha A en esa columna. Existen por la definición de `c_j`. En ellas se fusionan la ficha B y el anfitrión. Incluí siempre la última fila A si `t_j>0`, pues carece de fichas A. Desde esa fila hasta el final ya vale el entrelazado de la tabla B.

## 3. Cómo abrir una marca sin perder un testigo

En una columna no marcada de base g, una fila de pivote A aporta una sola clase de masa `g+εA`, donde ε es la entrada de la tabla A. En una columna marcada hay, además, una ficha B. Si toca fusión se usa la clase `g+B` y necesariamente ε es cero. Si queda libre, se usa uno de estos dos órdenes

```
izquierda     B, g+εA
derecha       g+εA, B.
```

Las clases nulas se omiten. En cada borde entre columnas, la diferencia de prefijos de dos filas A consecutivas es cero o A por entrelazado de la tabla A. Sea δ esa diferencia justo antes de la marca. Los cortes en bordes están cubiertos. Para los interiores elegí orientaciones de arriba abajo, en cada marca por separado.

* Si ambas filas abren la marca, repetí la orientación anterior. A izquierda, el corte interior tiene diferencia δ. A derecha, la diferencia es la del borde final de la columna.
* Si arriba hay fusión y abajo se abre con `δ=0`, entonces abajo tampoco puede haber ficha A, pues al final la diferencia sería negativa. Usá derecha. El final de la clase anterior cubre g con exceso B.
* Si arriba hay fusión y abajo se abre con `δ=A`, usá izquierda. El borde previo superior cubre B con exceso `A−B`.
* En la primera fila la orientación inicial es libre. Una fusión en la fila posterior solo pide el borde final.

Cuando el corte pedido es propio y positivo, también lo es su testigo, por la diferencia A de las masas totales. Se tienen todas las inclusiones de escaleras. Se usaron exactamente las cuotas por tipo y peso de anfitrión. Las fichas B sin fusionar cuentan automáticamente las parejas mixtas libres, porque en las a primeras filas había am fichas. La identidad de Tutte y la pureza de las losas concluyen la prueba. ∎

## 4. El primer extremo

Si distinguimos una marca de peso positivo g se la puede poner primera por [GENERAL, §2](../virtual-extension/GENERAL.md). En toda la parte superior se puede hacer que la primera clase pese al menos B. Si `g≥B`, cualquiera de las orientaciones sirve. Si `g<B`, exigí siempre izquierda en esa marca. El único caso adicional es una apertura tras una fusión con `δ=0`. El corte B está cubierto por `g+B`, con exceso `g≤A`.

Al bajar a los ordinarios, la primera clase pesa `g+B` en las primeras tantas filas como indique la carga BB de la marca y g en las demás. Si g es al menos B, da entonces una ventana B hasta el final. En la última fila A la ventana disponible es `g+B` porque se impuso la fusión en esa fila.
