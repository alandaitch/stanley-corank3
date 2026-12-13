# Nueve exteriores de peso común con rayos de hasta tres puntos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema asistido por cómputo.** Sea $T$ una recta completa de un matroide simple de rango tres. Los puntos de $T$ tienen pesos enteros positivos arbitrarios. Los $n\le9$ puntos de $Q$ fuera de la recta tienen peso entero positivo común. Si cada recta distinta de $T$ que la corta tiene a lo sumo tres puntos de $Q$, el vector $h$ del dual de la expansión ponderada es una O-sucesión pura. No se pide cota sobre las rectas enteramente exteriores.

## 1. Reducción

Para $n\le8$ usamos [OCHO_EXTERIORES](OCHO_EXTERIORES.md). Tomemos $n=9$. Si no bastan dos cadenas de [RECTA_PERFILES](RECTA_PERFILES.md), hay tres perfiles incomparables dos a dos. Los escribimos como $(t,t+b)$, donde $t$ cuenta las ternas y $b$ los pares de un centro. Como $3t+2b\le9$, la segunda coordenada es a lo sumo cuatro. En la anticadena, ordenada por $t$ creciente, la última segunda coordenada es a lo sumo dos y el último $t$ es al menos dos. Por tanto los perfiles son $(0,4),(1,3),(2,2)$.

Retiramos todos los centros con cero o un rayo no unitario, por tamaño de ese rayo creciente y empezando por los que no tienen ninguno. Quedan los tres centros indicados y quizá otros. Cada rayo no unitario de un centro retirado queda como recta pura, enteramente exterior. Las cuatro parejas disjuntas del primer centro dejan un solo punto libre. Por eso toda recta pura del núcleo mide a lo sumo cinco.

## 2. Cobertura del núcleo

Usamos las [columnas de rayos](COLUMNAS_RAYOS.md) y el [reagrupamiento de las columnas nulas](PIVOTES_NUEVE.md). En la lista de centros quedan las tres firmas obligatorias $1111,2111,2211$. El costo de una firma es la suma de sus entradas. De las 36 unidades correspondientes a los pares exteriores quedan $36-4-5-6=21$. Las repartimos de todas las maneras siguientes.

- Añadimos con repetición centros de tipo $(t,b)$ con $t+b\ge2$ y $3t+2b\le9$. Cada uno cuesta $3t+b$ y aporta una columna de base positiva con $t$ doses y $t+b$ unos.
- El resto se distribuye entre rectas puras de tamaños $s=2,3,4,5$. Cada una cuesta $\binom s2$ y aporta a la reserva de base cero una copia de $1,\ldots,s-1$.

Los datos son un multiconjunto de firmas para las bases positivas y el multiconjunto total de entradas positivas sin base. Estos últimos datos permiten recuperar las cantidades de rectas puras por diferencias de multiplicidades. Incluimos familias que pueden no ser realizables.

**Comprobado.** Las [2.676 tablas](segmentos/columnas_nueve.txt) cubren las 2.676 familias así obtenidas, una vez cada una. Cada fila $r$ suma $r$. En cada prefijo de columnas, la diferencia de suma entre $r$ y $r-1$ es cero o uno. Se conserva cada firma de centro y la reserva total sin base. La primera columna termina en dos en todas las tablas.

Por [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md) y la conservación de las partes positivas, esto da la pila del núcleo para cualesquiera pesos. Los centros con la misma firma pueden asignarse a sus columnas en cualquier orden. La primera parte del primer piso mide al menos $2w$. Aplicamos la [pared lateral](PARED_LATERAL.md) para reinsertar los centros retirados. Esto cubre todos los casos del enunciado. $\square$

## 3. Certificados

Cada línea del archivo contiene una tabla. Cada palabra contiene una columna en el orden $r=1,\ldots,8$. La fila cero es nula. El signo inicial + identifica las columnas de base positiva. Las demás columnas tienen base cero. La verificación no usa los pesos.

El [programa](segmentos/columnas_nueve.py) genera las tablas con un camino de subconjuntos de ocho posiciones, como en [OCHO_EXTERIORES, §2](OCHO_EXTERIORES.md). Al usar una columna sin base descuenta del multiconjunto común solo sus entradas positivas. Ejecutado en modo de verificación, lee los certificados y evita repetir la búsqueda. El [segundo verificador](segmentos/revision_columnas_nueve.py) genera las familias en otro orden y controla directamente la pared lateral. [Registro](segmentos/revision_columnas_nueve.log).

Desde esta carpeta se verifican los archivos con

    python3 segmentos/columnas_nueve.py --verificar segmentos/columnas_nueve.txt
    python3 segmentos/revision_columnas_nueve.py

Sin argumentos el primer programa imprime los certificados. El resultado no se basa en la exhaustividad de la búsqueda de caminos. Basta la exhaustividad de la lista de familias y la verificación de un testigo por familia.

## 4. Intento inicial y revisión

La búsqueda con todas las columnas separadas dejó 48 de las 2.676 familias sin camino. Se reproduce con la opción --original del primer programa. En ese intento cada recta pura conservaba sus entradas en una columna propia. Las firmas $1$ y $21$ también se conservaban separadas. No se necesita ese cálculo negativo para la prueba. En [PIVOTES_NUEVE, §2](PIVOTES_NUEVE.md) se prueba a mano la obstrucción exacta de un caso realizable. La unión por el mismo eje daba además una cota sobre la masa de la recta. El reagrupamiento y el paso a una pared lateral evitan ambos inconvenientes.

La [revisión independiente](REVISION_COLUMNAS_NUEVE.md) comprobó 196.176 diferencias de suma por prefijo y 72.252 desigualdades para la pared. Los conteos se refieren a familias numéricas. No se enumeraron todas las realizaciones geométricas ni muestras de pesos para justificar la cobertura.

## 5. Reconstrucción en pesos concretos

**Comprobado.** El [control por monomios](segmentos/control_ideales_nueve.py) armó dos ideales por tabla. En el primero tomó los centros del núcleo con pesos cíclicos $1,2,3$ y $w=1$. En el segundo tomó $w=2$, convirtió cada recta pura de dos o tres puntos en un rayo de un centro nuevo y agregó dos centros de rayos unitarios. Reinsertó los centros adicionales por la pared lateral. El control verificó divisores, grados máximos e histogramas contra el conteo por incidencias formales.

Pasaron 5.352 ideales con 22.830.602 monomios y 436.907 maximales. El cálculo no requiere realizabilidad y no la establece. Este control complementa la verificación simbólica. Se reproduce con `python3 segmentos/control_ideales_nueve.py`. [Registro](segmentos/control_ideales_nueve.log).
