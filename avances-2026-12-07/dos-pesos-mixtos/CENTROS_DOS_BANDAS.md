# Dos bandas para añadir rectas entre los centros de peso común

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $Q$ uniforme de rango tres, con pesos enteros positivos de mínimo $l$, máximo $B$ y masa $D$. Hay $m\ge4$ centros de peso entero común $A$. Cada recta de al menos tres puntos que toca $Q$ es una terna con un centro y dos puntos de $Q$. Así, por cada centro hay un emparejamiento sobre $Q$. Los centros pueden tener rectas propias. Sea $K$ el mayor número de centros en una recta. Ponemos $\Delta=B-l$.

Usamos cualquiera de las condiciones de [CENTROS_ALTERNADOS](CENTROS_ALTERNADOS.md).

- Con emparejamientos perfectos basta $A\ge4\Delta$.
- Con $|Q|$ par basta $A\ge B+4\Delta$.
- Con $|Q|$ impar basta $A\ge B+5\Delta$.

**Teorema.** Bajo alguna de esas condiciones de pesos, basta $K\le3$ o bien
$$
 m\ge8K^2(K-1)+1
 \tag{1}
$$
para realizar la serie del dual de la expansión por un ideal puro en tres variables.

En particular, se admite $K=o(m^{1/3})$ desde cierto índice. No se restringe el número de pesos distintos en el núcleo. El argumento es a mano. La colocación de las ternas mixtas conserva sus emparejamientos reales. Las rectas internas de los centros se pagan por cantidades de partes.

## 2. Condiciones de las dos bandas

Insertamos los centros en el orden de [CENTROS_ALTERNADOS, §2](CENTROS_ALTERNADOS.md). En la fila con $r$ centros ya insertados, $0\le r<m$, la lista consta de tres tramos.

- Una banda izquierda de $\lfloor r/2\rfloor$ unidades.
- La lista real de parejas y letras individuales del núcleo para el nuevo centro.
- Una banda derecha de $\lceil r/2\rceil$ unidades.

Una unidad en las bandas tiene masa $A$. Se permiten partes formadas por varias unidades. Medimos los cortes de cada banda en unidades desde su extremo **exterior**. Incluimos los extremos. Pedimos que para cada corte de posición $t$ al pasar de $r$ a $r+1$ haya un corte de la misma banda en la nueva fila en $t$ o $t+1$.

Esto da la ventana global de ancho $A$ para los cortes de las bandas. En la derecha se usa que la masa de la lista entera crece en $A$. Para los cortes de la lista central, al pasar de $r$ par a impar se va de baja a alta sin aumentar el ancho de la banda izquierda. En el otro paso se va de alta a baja aumentando ese ancho en $A$. Por eso las ventanas de [CENTROS_ALTERNADOS, §3](CENTROS_ALTERNADOS.md) siguen valiendo. En la fila cero se usa el ideal del uniforme cuya proyección cabe en la lista central. Se apilan las losas de espesor $A$ como allí. La pureza se sigue de las esquinas al final de los espesores. Cada fila tiene al menos dos partes por las letras del núcleo.

### La cuenta global

Para $j\ge2$ pedimos en las dos bandas juntas, sumando todas las filas,
$$
 \gamma_j=\#\{F\text{ recta interna de centros}: |F|\ge j+1\}
$$
partes de tamaño exacto $j$. En las contracciones reales, una recta interna de tamaño $g$ aporta una parte de tamaño $j$ al insertar el punto número $j+1$ de esa recta, para $2\le j<g$. Las unidades se fijan por la masa total. El área de las bandas es $\binom m2$. La masa no unitaria a pagar es
$$
 \sum_{j\ge2}j\gamma_j=\binom m2-e ,
 \tag{2}
$$
donde $e$ es la cantidad de rectas internas de los centros, incluidos los pares. Cada una de tamaño $g$ aporta $\binom g2-1$ y los pares no se repiten.

La serie solo usa esas cantidades globales. En efecto, sea $C_r$ la composición de las bandas juntas con sus pesos multiplicados por $A$, y $F_r$ la del núcleo. Para la cuenta ponemos todas las letras de las bandas al principio, por invariancia de la serie de escalera ante permutaciones. Con $[u]=1+\cdots+t^{u-1}$ y $[0]=0$ resulta
$$
 H_r=[D][rA]+t^D H_{E(C_r)}+t^{rA}H_{E(F_r)} .
$$
Cada piso contribuye a la serie final con factor $[A]t^{(m-r-1)A}$. En la escalera de las bandas
$$
 (1-t)^2H_{E(C_r)}
 =1-\sum_{a\in C_r}t^{rA-a}+(|C_r|-1)t^{rA}.
$$
Se cuentan las partes con multiplicidad. La fórmula también da cero para la lista vacía. Tras multiplicar por el factor del piso, cada exponente que depende de una parte queda independiente de $r$. La cuenta global coincide entonces con la de las contracciones reales, que dan la serie por borrado y contracción. No se pide la serie de cada restricción intermedia después de redistribuir las partes.

## 3. Ternas internas

Si $K\le3$, basta formar $\gamma_2$ parejas. Podemos hacerlas en cualquier fila y banda respetando la masa disponible. En efecto, todas las partes miden uno o dos. Cualquier corte de la fila de menor masa tiene un corte en la de mayor masa en la misma posición o una después.

La capacidad total es
$$
 C_m=\sum_{r=0}^{m-1}\left(\lfloor r/4\rfloor+\lfloor(r+1)/4\rfloor\right).
$$
Vale $C_4=1$, suficiente porque dos ternas sobre cuatro puntos compartirían un par. Para $m=5,6$ se tiene $C_m=3,5$, respectivamente, suficiente por $\gamma_2\le\lfloor m(m-1)/6\rfloor$. Con $m\ge6$ el incremento $C_{m+1}-C_m$ es al menos $m/2-1\ge m/3$, por los cuatro residuos módulo cuatro. Esto prueba la suficiencia en todo tamaño indicado.

## 4. Columnas para rectas mayores

Suponemos $K\ge4$ y $m\ge K^2$. Probaremos que basta $e\ge8mK$. La condición (1) lo implica porque
$$
 e\ge \frac{m(m-1)}{K(K-1)} .
$$

Trabajamos en ambas bandas por separado, mirando las filas en sentido **decreciente** de $r$. Cada una empieza en su mayor ancho y va perdiendo una posición, o ninguna, por el extremo cercano al núcleo. Desde el borde exterior, la posición $i\ge1$ de la banda izquierda dura $m-2i$ filas y la de la derecha dura $m+1-2i$ filas, contando solo duraciones positivas.

Una columna ocupa un tramo de $b$ posiciones consecutivas de la banda, desde la primera fila. La altura útil es la menor de sus $b$ duraciones, la de la posición más cercana al núcleo. Así tenemos un rectángulo de ancho $b$ y esa altura. Dentro de él podemos hacer una operación de tamaño $2\le j\le b$. Se usan desde el borde exterior de la columna las primeras $j$ posiciones. Durante $u\ge1$ filas consecutivas se pone una parte de tamaño $j$. En las $j-2$ filas siguientes se la acorta en una unidad por fila dejando la unidad a la derecha, con las posiciones medidas desde el exterior. La última parte de esa operación mide dos. El resto se completa con unidades.

La ventana vale incluso si la operación siguiente empieza en la fila inmediata. Al acortar, el único corte nuevo tiene un testigo una posición después en la fila anterior de este recorrido. Cuando se termina, la última fila usada tiene saltos de a lo sumo dos dentro de la columna. Por tanto cualquier corte posterior tiene testigo. Esto vale también al perder una posición en el borde de la banda. Los límites entre columnas quedan disponibles mientras existen. Las posiciones fuera de rectángulos se dejan como unidades.

### Asignación

Trabajamos con los tamaños $j=K-1,\ldots,2$ en ese orden, siempre en el mayor que aún se deba pagar. En una columna abierta con altura libre $h\ge j-1$ usamos una operación de ese tamaño con
$$
 u=\min(\text{cantidad pendiente de tamaño } j,\ h-j+2).
$$
La operación empieza en la primera fila libre de la columna. El tamaño $j$ debe caber en el ancho, lo cual se conserva porque los tamaños no aumentan. Si sobra altura suficiente, seguimos en la misma columna con el tamaño que corresponda. Si no, cerramos esa columna. Para abrir una nueva usamos exactamente $j$ posiciones consecutivas, las primeras aún no asignadas de la banda. Pedimos altura útil al menos $j-1$. Si no se puede, pasamos a la otra banda. No volvemos a una banda descartada. En caso de agotarlas antes de terminar, declaramos fallo.

Los descensos no provocan pagos en exceso. Al iniciar una operación de tamaño $j$, cada operación anterior pagó al menos una parte de tamaño $j$. Por tanto, incluida la que empieza, hay a lo sumo $\gamma_j$ operaciones. Cada una necesita una sola parte de cada tamaño menor que $j$ y las anteriores también pagaron solo una de cada tamaño menor. Alcanza por la monotonía de los $\gamma_i$.

### Pérdidas en un supuesto fallo

En ambas bandas juntas hay a lo sumo $m-1$ posiciones en la primera fila. Las anchuras iniciales $b$ de las columnas suman a lo sumo $m-1$. Acotamos el área que todavía está en unidades al fallar.

1. Fuera del rectángulo de una columna las alturas de las posiciones exceden a la menor en $0,2,\ldots,2(b-1)$. Se pierden $b(b-1)$ posiciones sumadas en las filas. En total a lo sumo $mK$.
2. Al cerrar una columna pueden quedar menos de $K$ filas sin usar en su rectángulo. Cuestan en conjunto a lo sumo $mK$.
3. Si cambia el tamaño dentro de una columna, cada posición del ancho que se deja de usar cuesta a lo sumo $m$ filas. La suma de esas disminuciones de ancho no supera $K$ por el orden de los tamaños. El coste es a lo sumo $mK$.
4. En cada operación de tamaño $j$, las unidades sueltas dentro de sus $j$ posiciones durante los acortamientos cuestan $(j-1)(j-2)/2$. Para la primera operación de cada columna el coste total es a lo sumo $mK/2$. Toda operación posterior de esa columna empieza en un tamaño estrictamente menor que el anterior. En efecto, de no agotar el pago de ese tamaño, se habría llenado toda la altura. Cada tamaño puede empezar así dentro de una columna una sola vez en todo el recorrido. El coste adicional es a lo sumo $K^3/2\le mK/2$.
5. Al descartar una banda quedan menos de $2K$ posiciones sin asignar. Si quedaran $2K$ o más, las primeras $j\le K-1$ tendrían altura suficiente porque las duraciones bajan de dos en dos y la última es uno o dos. Así el área residual por banda es a lo sumo $2K(2K+1)$. Entre ambas no supera $10K^2\le(5/2)mK$.

En total se pierden menos de $8mK$ unidades. Pero, al faltar pagos, (2) exigiría más de $e$ unidades sin cubrir. Es imposible. Terminamos la asignación y se aplica §2. Esto prueba el teorema.

## 5. Intentos y límites

Sin separar en dos bandas se podría usar el tablero ordinario de D′ para los centros, pero quedaría sin garantizar el cambio alternado de una unidad de un lado al otro del núcleo. Aquí las dos masas vienen fijadas fila por fila.

Con tres centros sobre una recta la capacidad de parejas de §3 es cero y se necesita una pareja. El argumento no decide esa situación. Para rectas mayores el descarte de áreas de §4 es solo una cota suficiente. Si todos los centros son colineales, la mayor parte requerida mide $m-1$ y no cabe en ninguna banda.

[Revisión independiente](REVISION_CENTROS_DOS_BANDAS.md).
