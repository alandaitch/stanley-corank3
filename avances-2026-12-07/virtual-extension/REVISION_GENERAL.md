# Revisión independiente de PELADO y GENERAL

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## Dictamen

La construcción prueba Stanley cuando todos los exteriores salvo a lo sumo dos tienen el mismo peso y están en posición general. La lectura abarca los anfitriones libres, el caso de un solo punto de L en la base, la primera columna con carga grande y las dos paridades de la tabla.

## Clase de la recta y corrección algebraica

En PELADO se retiran solo los anfitriones mixtos de X que carecen de una pareja mixta de Y. En la base cada anfitrión mixto de X que queda aparece también en el soporte de Y. Eso permite reconstruir la fila inicial de X abriendo `w+g_j` como `w,g_j` donde falta su pareja; las demás clases se mantienen. La ficha de Y se incorpora en el anfitrión de XY o al final. Cada corte de la fila de Y tiene uno en la de X con diferencia cero o y. En las filas de Z comparar cortes por carga es legítimo porque las masas de los rayos son las mismas hasta las parejas ordinarias y la clase de L queda al final.

El cómputo por pareja exige conservar separadamente las masas alojadas de `ww`, `xw`, `yw` y `xy`. Una clase de peso g con ficha w reemplaza las dos clases de pesos g y w. La corrección se toma sobre el producto simétrico completo de las clases, con la misma masa total formal. Al retirar un anfitrión real sus parejas quedan en lugares nulos, salvo la cantidad prestada a h, que se recupera abriendo ese lugar en las filas inferiores. Con un solo anfitrión residual puede haber una fila de una clase. Su escalera es vacía, de acuerdo con la suma sobre subconjuntos de rango dos que completan rango tres junto al pivote. Esta formulación permite que baje el rango de alguna restricción y sigue dando cero al terminar sobre L. La base inicial tiene rango tres ya que contiene tres exteriores no colineales.

## Primera columna de carga q

Si `q≤⌊m/2⌋`, juntar h con la menor de las otras marcas conserva la cota sobre el rango de cargas de los huecos. Si `q>⌊m/2⌋`, el primer hueco queda solo para h. Los huecos regulares tienen media entre `(m−1)/2` y `m/2`. Su rango es a lo sumo `⌊m/2⌋`, tanto antes como después del reparto codicioso.

En el ajuste par, escribí K para `m/2`. Un hueco individual alto de carga final `l+K` recibió una columna K cuando su carga era l. La carga mínima nunca decreció, por lo que un salto menor no podía llevarlo a `l+K`. Como las columnas K se reparten primero y `l<K`, la marca de ese hueco tenía inicialmente carga l. Desplazar una unidad al bajo adyacente conserva la posición permitida de la marca. Después del flujo, basta elegir una fila del hueco bajo y `l−1` filas del alto distintas de ella. El alto tiene `l+K−1` usos disponibles. El hueco doble queda sin tocar y, tras los desplazamientos, algún extremo se vuelve único o el rango baja.

Para los cortes de flujo sin el primer hueco, una violación requeriría que el complemento, que incluye q, tenga todas sus cargas al menos `(n−t+1)/2`; eso gasta la suma disponible. En los cortes que incluyen q, un complemento de z huecos regulares violaría la cota solo con m par y rango K, con `2l=z` y `2M=m+z`. En ese caso z y `m−2−z` son pares positivos. Las dos medias exigirían al menos dos extremos de cada tipo. El ajuste lo impide. Como las marcas partidas ocupan solo huecos adyacentes y no se duplican en una fila, valen las cotas de prefijos para el suavizado. En la tabla entrelazada, la primera columna no crece hacia abajo y la ocupación empieza arriba.

## Aperturas y pegado

La elección de h de máxima carga entre los mixtos asegura `q−b≤P` y `q≤m−1`. Por lo menos P parejas ordinarias quedan sin anfitrión al retirar Z, así que alcanza para financiar las aperturas. Abrir la primera clase en `w,g` conserva los cortes existentes y agrega w. La fila anterior empieza con w o con `w+g≤2w`. Ese corte es propio siempre que el nuevo pida testigo, porque la masa anterior excede en w la actual. Tras la apertura se conserva la clase extrema de peso al menos w en las primeras q filas ordinarias.

En la pared más interna de Z, los únicos índices de `x+y+jw` sin corte idéntico son `2,4,…,2P`. El exceso w cabe en la clase extrema de esas filas porque `2P≤q`. En los demás índices alcanza el exceso cero y en X e Y se usa el exceso w. El total exterior es un corte propio de la pared gracias a h. Las demás paredes contienen a la interna por anidamiento de cortes. La comparación es de ideales en las dos coordenadas de la proyección y permite aplicar W1.

## Control de ideales

[control_general.py](control_general.py) realiza la tabla desde las definiciones con Z3. Verifica filas, cuotas por columna, prefijos, primera marca y posición de su ficha. Después abre las clases, construye las losas como conjuntos de monomios y verifica su contención y el pegado por proyección. Comprueba clausura, pureza y cuenta por grado frente al cómputo de Tutte sobre las incidencias originales. Usa el cómputo independiente de [control_indep.py](control_indep.py).

El control recorrió 78 casos realizables del ensayo con `2≤m≤8`, un anfitrión en Z y uno o dos puntos de L en la base. Hubo 150.582 monomios, con cinco ideales contrastados por subconjuntos explícitos de clones y 73 por soportes. En 39 casos quedó un solo punto de L, en 14 se tuvo `q>⌊m/2⌋`, en cuatro de esos m fue par y en total se hicieron 44 aperturas. El control comprueba la existencia de las tablas en estos casos. La validación del argumento de ajuste par se hizo por lectura en la sección anterior.

Para reproducir desde esta carpeta, ejecutá `python3 -B control_general.py --tope 105` mediante la cola. El registro está en [control_general.log](control_general.log).
