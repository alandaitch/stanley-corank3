# Control constructivo del extremo de carga grande

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

[grande.py](grande.py) implementa el [lema de la primera columna de carga grande](GENERAL.md) de forma separada de [tabla.py](tabla.py). La llamada `construir(p,X,h)` recibe las cargas inferiores, el conjunto de marcas de la primera fila y la marca que debe ocupar la primera columna. Devuelve el orden de las columnas, la tabla en ese orden y los contadores auxiliares. La carga forzada es `q=p[h]`, entre cero y `m−1`. Las demás no superan `K=⌊m/2⌋`.

## Procedimiento

* Para `q≤K`, agrupá h con la menor carga restante y admití más columnas en el primer hueco. Las columnas adicionales van después de h.
* Para `q>K`, aislá el primer hueco. El doble es el primer hueco regular. El programa calcula las desigualdades de Gale antes y después del ajuste de la sección 2 de [GENERAL](GENERAL.md). Solo prosigue si pasan todas después del ajuste.
* En cada hueco se eligen las filas de mayor demanda residual, como en [el control de la tabla original](RESULTADO.md). Para cada marca partida, se reserva primero el uso del hueco bajo y se lo excluye al repartir los usos del alto. Se comprueba la pertenencia al hueco de cada columna asignada y la ausencia de repeticiones dentro de una fila.
* Para suavizar dos filas inferiores consecutivas i e `i+1`, el programa toma sus conteos u,v en cada prefijo y los sustituye simultáneamente por `⌈(u+v)/2⌉,⌊(u+v)/2⌋`. Esto da filas binarias porque la suma aumenta a cada paso en cero, uno o dos. Los totales consecutivos se conservan, y las sumas por columna también. Para un prefijo que contiene H marcas se tiene `2(H−i)−1≤u+v≤2H`. De ahí salen las cotas de ambas filas tras redondear. En cada prefijo se minimiza la suma de cuadrados de las dos entradas y se favorece a la fila más larga en los empates. Cada par conflictivo mejora estrictamente el mismo criterio lexicográfico que en el [lema original](RESULTADO.md). Solo hace falta volver a examinar sus vecinos.

La rutina final de verificación usa únicamente la tabla, el orden y las cargas pedidas. Comprueba la primera marca, la primera fila, el tamaño y carácter binario de todas las filas, sus sumas y las de cada columna, la concentración de los q usos de h en las primeras q filas inferiores y las diferencias de prefijos entre filas consecutivas.

## Resultados

| Conjunto | Tablas |
|---|---:|
| Exhaustivo, `1≤m≤7` | 10.366 |
| Cargas de borde y seudoaleatorias, `8≤m≤64` | 225 |
| Construcciones que requieren reparar, `10≤m≤82` | 16 |
| Total | 10.607 |

El exhaustivo distingue q y toma los dos multiconjuntos de las otras cargas marcadas y de las no marcadas. Omite ceros no marcados, que se insertan en cualquier hueco. Los 225 casos de borde incluyen los valores 0, K, `K+1`, `m−2` y `m−1`, con semilla fija.

Entre las 10.607 tablas hubo 3.057 con `q>K`. Fallaron las desigualdades iniciales de Gale en 17 casos. Se partieron 262 marcas en 30 tablas, con un máximo de 39 en una tabla. El número total de suavizados de pares completos fue de 135.917. No falló ninguna verificación final.

## Familia que obliga a reparar esta distribución

Tomá `m=2K` con K impar y `K≥5`. Sea `l=(K−1)/2`. Además de la marca h poné una marca de carga cero y `m−2` de carga l. Usá `K−1` columnas no marcadas de carga K. Tomá `q=m−1`, o bien `q=m−2` agregando una columna no marcada de carga uno.

Después de juntar las dos menores, los `m−2` huecos regulares tienen inicialmente carga l. Los saltos de K dejan `K−1` altos y `K−1` bajos. La unidad adicional, si existe, se asigna a un bajo. Para `z=K−1`, la suma de los z menores regulares es a lo sumo `zl+1=z²/2+1<z(z+1)/2`. El control exige que esta desigualdad falle antes de reparar y se satisfaga después. La familia muestra la necesidad de corregir esta distribución inicial, sin descartar otras maneras de asignar las columnas.

Se reproduce desde esta carpeta con `python3 -B grande.py`, sin `-O`, mediante la cola en la Mac de trabajo. El programa usa la biblioteca estándar, un proceso y un tope de 100 segundos. El control se limita al lema de tablas.
