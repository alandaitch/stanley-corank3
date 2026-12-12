# Stanley para tres excepciones iguales de peso menor

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres con una recta L y sin ternas colineales entre los puntos exteriores. Supongamos que tres exteriores pesan A y todos los demás pesan B, con `A≤B`. Entonces el vector h del dual de la expansión ponderada es una O-sucesión pura. Son arbitrarios el número de exteriores y los pesos enteros positivos en L.

Se usa una pila virtual y hasta dos listas de paredes por otros ejes. Es una prueba de Stanley. La [tabla del primer extremo](../virtual-extension/GENERAL.md) y la [de los dos extremos](EXTREMOS.md) suministran el entrelazado. Para cada caso con una sola lista se usa [UNA](UNA.md).

## 1. Reducir la cuestión a dos listas

Sean m los exteriores de peso B. Con `m≤2` vale el [teorema de dos excepciones](../virtual-extension/GENERAL.md) intercambiando los grupos. Tomá en adelante `m≥3` y

```
K=⌊m/2⌋,      n=m−1,      T=m(m−1)/2.
```

Cada punto de L aloja un emparejamiento de exteriores. Llamá t a su número de parejas AB, y llamá carga p a su número de parejas BB. Por disjunción, `2p+t≤m`. Sean U,V,W las cantidades de puntos con t igual a 1, 2, 3, respectivamente, y `d=m−W`. Se tiene `U+2V≤3d`. Si `U+V≤d` basta la tabla de sufijos de [UNA, §2](UNA.md). También allí se resolvieron `V>d`, y `V=d` con carga máxima de tipo 1 mayor que la de tipo 2, quitando una sola lista del tipo 2.

Restan los siguientes casos, con `U+V>d`. Conservá en la base todos los tipos 0, 2, 3.

* Si `V<d`, conservá además un punto de tipo 1 de carga máxima. Será el primer extremo h.
* Si `V=d`, tomá como h un punto de tipo 2 de carga máxima. Su carga alcanza la de cualquier punto de tipo 1.

Los restantes puntos del tipo 1 se quitan. Sea b la carga de h. En la base quedaron a lo sumo m anfitriones mixtos. Usá una marca para cada uno y completá hasta m con marcas nulas. Tomá como último extremo h′ una marca distinta de h con carga máxima entre las restantes, de ser necesario nula. Su carga b′ satisface `b′≤⌊(m−2)/2⌋`, pues toda otra marca positiva es del tipo 2 o 3. Escribí g y g′ para los pesos de h y h′, con valor cero para una marca nula.

Entre los puntos quitados distinguí E, los que carecen de pareja AA, y F, los que tienen una. Si E es vacío, basta una lista. En otro caso, sea e la mayor carga en E. La primera lista comprende E en orden creciente de carga y a continuación los de F con carga al menos e, también en orden creciente. La segunda comprende los restantes de F, en orden creciente. Si una lista queda vacía, aplicá [UNA, §§2 y 4](UNA.md) con el extremo h. En efecto, b alcanza la carga de toda la lista y nunca se abre una pareja AA al pasar al siguiente punto de esa lista.

Para dos listas no vacías, llamá P y Q a sus respectivas cargas máximas. Se cumple

```
b ≥ P > Q ≥ 0,        P ≤ ⌊(m−1)/2⌋.
```

Al quitar las listas quedan S parejas BB sin anfitrión, contando las que ya eran libres. En particular `S≥P+Q`.

## 2. Cuántas parejas hacen falta en los extremos

Para el primer extremo fijá `q₁=b` si `g≥B`, y `q₁=max(b,2P)` en otro caso. Para el segundo fijá inicialmente `q₂=b′` si `g′≥B`, y `q₂=max(b′,2Q)` en otro caso. Las cargas son inferiores, es decir, no incluyen la primera fila prescrita. Se tiene `q₁≤n`, `q₂≤n−1`. En paridad par valen incluso `q₁≤m−2` y `q₂≤max(K−1,m−4)`.

Financiá primero los `q₁−b≤P` usos adicionales del primer extremo. Llamá `S′=S−(q₁−b)≥Q` a la cantidad de parejas sueltas restantes. Calculá

```
D = q₂−b′−S′.
```

Si `D≤0`, asigná provisionalmente `q₂−b′` parejas sueltas al segundo extremo. Las que sobren van cada una en su propia columna nula. Las demás columnas conservan sus cargas verdaderas. Si hay al menos n columnas de carga positiva ya se puede usar [EXTREMOS](EXTREMOS.md).

### Cuándo hace falta un donante

Hay dos motivos posibles para solicitar carga de columnas de tipo 0.

**Déficit positivo.** Si `D>0`, necesariamente `g′<B`, `q₂=2Q` y `D≤Q−b′`. También `q₁>b`, pues en otro caso quedarían `S≥P+Q>2Q` parejas. Luego `q₁=2P`. La carga total de tipo 0 es por lo menos

```
T − (2P+2Q−1) − (m−2)b′.
```

En efecto, `b+b′+S=2P+2Q−D`, y las demás marcas tienen carga a lo sumo b′. Para `m=2K` usá `P≤K−1, Q≤K−2, b′≤K−3`: quedan al menos `3K+1`. Para `m=2K+1` usá `P≤K, Q≤K−1, b′≤K−2`: quedan al menos `2K+1`. En particular hay carga de tipo 0 suficiente para tomar `D+1`.

**Falta de soporte sin déficit.** Si hay a lo sumo `m−2` columnas positivas, con un solo extremo por encima de K sumarían como máximo `n+(m−3)K<T`. Luego ambos superan K. En paridad impar incluso con los dos sumarían a lo sumo `2n−1+(m−4)K=T−1`. Por lo tanto m es par. Hay por lo menos dos extremos positivos y a lo sumo `m−4` columnas regulares positivas. En particular `q₁+q₂≥3K`, y ambas se inflaron. Si sobrara una pareja suelta en columna nula, el máximo sería `4K−4+1+(m−5)K=T−3`. Por eso `D=0`. Si no hubiera carga positiva de tipo 0, cada columna regular positiva sería mixta y tendría carga a lo sumo `K−1`. Entonces `4K−4+(m−4)(K−1)<T`. También en este caso hay carga de tipo 0 para tomar `D+1`.

### Obtener el segundo extremo

En cualquiera de esos dos casos se tiene `g′<B` y `q₂=2Q>b′`. Conservá la asignación del primer extremo. Para el segundo agrupá momentáneamente en h′ algunas columnas de tipo 0, llamadas donantes.

* Si hay una de peso `c≥B` con carga positiva r, tomá solo esa y usá `q₂=b′+r`. Dejamos sueltas las `S′≥Q≥1` parejas. En el apartado 3 se obtendrá ancho al menos B aun tras desactivar el extremo.
* En caso contrario agregá columnas de tipo 0 con carga positiva hasta que su carga conjunta C llegue por primera vez a `D+1`. Pesan menos que B. Se tiene `D+1≤C≤D+K`. Usá `q₂=max(2Q,b′+C)`. Como `b′+D≤Q`, vale `q₂≤Q+K`. Se necesitan `max(0,2Q−b′−C)≤S′−1` parejas sueltas.

En ambos casos eliminá temporalmente las columnas donantes de la tabla y asigná una columna nula propia a cada pareja que sobra. Para m impar queda `q₂≤m−2`, para m par `q₂≤m−1`. En la segunda alternativa esto resulta de `Q<P` y en la primera de `b′≤⌊(m−2)/2⌋` y `r≤K`. Por tanto `q₁+q₂≤2n−1`. Hay al menos n columnas positivas. En efecto, la única paridad que podría fallar es la par, y queda al menos una columna nula de carga uno. Si el soporte fallara, ahora la suma a lo sumo sería `(m−2)+(m−1)+1+(m−5)K=T−2`. Ya se cumplen todas las hipótesis de [EXTREMOS](EXTREMOS.md).

## 3. Desplegar las clases

La tabla tiene las m marcas en la última fila de pivote A. En las siguientes m filas, de pivotes B, lleva `m−1,…,0` fichas. Las marcas extremas están activas en las primeras `q₁,q₂` de esas filas respectivamente. Usá la construcción por sufijos de [UNA, §2](UNA.md), desplegando en las tres filas de pivote A los donantes al lado de h′, inmediatamente hacia el interior, antes de numerar las tres posiciones AA. Toda pareja AA separada de su anfitrión por el pelado usa una columna nula. Las posiciones AA se asignan en orden a las filas 1,2,1. En h′ orientá las aperturas con B al extremo derecho en lugar del izquierdo. El corte interior se compara después de contar la posible ficha A en esa columna. En las tres filas ambos extremos pesan al menos B.

En las filas ordinarias leé cada extremo desde el borde hacia el interior. Complementar los cortes transforma un exceso δ en `B−δ` entre dos filas cuya diferencia total es B. Así basta comprobar los bloques en ese sentido en cada extremo. Todos los cortes en bordes de bloques permanecen cubiertos por el entrelazado de la tabla.

**Sin donantes.** En cada extremo inflado devolvé los usos que exceden la carga verdadera abriendo la clase en B y la base del extremo. Es la apertura de [GENERAL, §3](../virtual-extension/GENERAL.md). La base pesa menos que B cuando se abre. A la derecha se usa el orden reflejado. Si la marca es nula solo queda B.

**Un donante de peso c al menos B.** La última fila A empieza desde ese borde por `g′+B,c`. En las primeras r filas B usá `c+B,g′`. En las b′ siguientes usá `c,g′+B` y después `c,g′`. Al primer cambio, el final del bloque anterior cubre `c+B` con exceso `g′<B`. Al aparecer el corte c basta el anterior `c+B`. Los demás pasos repiten c. El ancho es al menos B en todas las filas.

**Donantes de peso menor que B.** En cada una de las primeras q₂ filas B poné primero el lugar que recibe la ficha, fusionado con ella. Los demás se ponen a continuación como clases sueltas. Para los usos en préstamo poné primero B solo y después todas las bases. Repartí así una ficha por fila, con los usos reales de cada lugar y los préstamos indicados. Hasta aquí, incluido el tercer A, la primera clase mide entre B y `2B` y los saltos posteriores miden menos que B. Por eso el primer corte anterior que alcanza cada pedido de al menos B tiene exceso a lo sumo B. Al desactivar el bloque, poné primero la mayor de sus bases. La clase inicial anterior la alcanza y el exceso es a lo sumo B, pues incluía a lo sumo una de esas bases además de B. Los saltos posteriores siguen midiendo menos que B. Repetí ese orden en adelante.

Las aperturas restituyen las cargas reales. Las mismas cuentas sirven si h′ pesa cero, omitiendo clases nulas. Por la [identidad de Tutte](../virtual-extension/APLICACION.md) y las inclusiones se obtiene el ideal puro de la base con la serie correcta. Siempre se conserva h. Si es el único punto de L que queda, se usa la convención de filas vacías de [PELADO, §2](../virtual-extension/PELADO.md).

## 4. Las dos listas

En cada lista usá los rayos `A,A,A+B`, juntando los dos primeros en `2A` si hay pareja AA. Siguen p pares BB, los B restantes y la clase residual de L. En la primera lista solo se puede pasar de dos sueltos a una pareja AA. En la segunda todos tienen pareja AA. En ambas solo se pierden cortes al ir hacia adentro.

La pared interna de cada lista cubre las alturas A y 2A con exceso a lo sumo `A≤B`. Para 3A sirve `3A+B`. Para `3A+jB` faltan solo los índices pares de 2 hasta el doble de la carga máxima de esa lista. Se usa el índice siguiente con exceso B. Esos son precisamente los tramos donde se garantizó ancho al menos B. El total exterior es un corte propio gracias a h.

Pegá una lista por cada eje transversal por [CW″, §3](../../avances-2026-12-05/cubrimiento/RESULTADO.md). La primera lista trasladada queda cubierta al poner la segunda porque el corte de masa exterior total deja del otro lado toda la masa de recta ya presente. La prueba solo usa las proyecciones de la base, su pureza y su serie. Sigue valiendo con un único h y si hay filas vacías, que no piden proyección. Se obtiene el ideal puro requerido. ∎
