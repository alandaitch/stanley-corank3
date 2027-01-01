# Hasta ocho exteriores de peso común y rayos de hasta tres puntos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema asistido por cómputo.** Sea $N$ simple de rango tres y $T$ una recta completa. Cada punto de $T$ tiene un peso entero positivo propio. Los $n\le8$ puntos de $Q=N\setminus T$ tienen peso entero positivo común $w$. Si toda recta distinta de $T$ que la corta tiene a lo sumo tres puntos de $Q$, el vector $h$ del dual de la expansión ponderada es una O-sucesión pura. Las rectas enteramente exteriores pueden tener cualquier tamaño.

## 1. El único tipo de anticadena

Con hasta siete exteriores vale [RECTA_PERFILES](RECTA_PERFILES.md). Para ocho, si no alcanzan las dos cadenas de esa nota, tres centros tienen perfiles incomparables dos a dos. En efecto, ordenamos por primera coordenada y en empates por segunda coordenada creciente. Si no hubiera una subsucesión de tres segundas coordenadas estrictamente decrecientes, las longitudes uno y dos de las subsecuencias decrecientes terminadas en cada punto darían las dos cadenas.

Sea $t$ la cantidad de rayos de tres puntos y $b$ la de rayos de dos en un centro. Como $3t+2b\le8$, las primeras coordenadas de la anticadena solo pueden ser $0,1,2$. Las segundas están entre dos y cuatro. Los perfiles son entonces $(0,4),(1,3),(2,2)$. El primero da un emparejamiento perfecto de $Q$. Una recta enteramente exterior toma a lo sumo un punto de cada pareja, así que tiene tamaño a lo sumo cuatro.

## 2. Las tablas

Aplicamos [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md). Llamamos firma de una columna a sus entradas positivas en orden decreciente, escritas como una palabra. El centro de parámetros $(t,b)$ da $t$ doses y $t+b$ unos. Se admite el mismo multiconjunto de firmas para cualquier elección de pesos. La firma vacía se puede omitir del cálculo y reinsertar con todos sus incrementos nulos.

Las firmas posibles son
$$
 1,\ 11,\ 111,\ 1111,\ 21,\ 211,\ 2111,\ 2211,\ 22111,\ 321.
$$
La última corresponde a una recta enteramente exterior de tamaño cuatro. Las de tamaños dos y tres repiten firmas de centros. No se pierde información sobre la serie porque cada columna conserva la base que le corresponde en la geometría dada.

Las tres firmas obligatorias $1111,2111,2211$ cuestan en total $4+5+6=15$. La suma de las entradas es $28$. Completamos las trece unidades restantes con todas las combinaciones con repetición de las diez firmas indicadas.

**Comprobado.** Hay 220 multiconjuntos. Los [219 testigos](segmentos/columnas_ocho.txt) contienen una tabla para cada uno salvo el de la §3. Una línea es una tabla. Cada palabra da una columna de arriba abajo en el orden $r=1,\ldots,7$. La fila $r=0$ siempre vale cero.

El [verificador](segmentos/columnas_ocho.py) regenera la lista de multiconjuntos por suma y controla cada testigo directamente. Exige cobertura sin duplicados, sumas de fila $r$, firmas y diferencias de prefijos en $\{0,1\}$. Para verificar basta ejecutar desde esta carpeta

    python3 segmentos/columnas_ocho.py --verificar segmentos/columnas_ocho.txt

Para regenerar las tablas se ejecuta el mismo programa sin argumentos. Los vértices del grafo de búsqueda son los $2^7$ estados de COLUMNAS_RAYOS, §3. De $S$ a $U$ se puede usar la columna de entradas $|U\cap[1,r]|-|S\cap[1,r]|$ si son no negativas. Se busca un camino del conjunto vacío al completo que use una vez cada columna dada. La verificación de las tablas no necesita confiar en esta búsqueda.

## 3. El caso que queda

Las firmas adicionales son $21,21,21,21,1$. En $Q$ habría siete ternas y siete pares. En efecto, cada dos en una columna corresponde a una terna, pues no hay firma $321$. Las siete ternas usan 21 aristas disjuntas en el grafo completo de ocho vértices.

Quitamos esas aristas y también el emparejamiento perfecto del primer centro. Cada vértice perdió un número par de aristas por las ternas y una por el emparejamiento. Quedan tres aristas con todos los grados pares. Forman un triángulo. El centro de perfil $(1,3)$ necesita dos de esas tres aristas disjuntas, imposible.

Por lo tanto toda geometría que requiere este argumento admite una de las 219 tablas. La condición (P) ya prueba cierre, pureza y serie para pesos arbitrarios. $\square$

## 4. Revisiones y caminos descartados

La [revisión independiente](REVISION_OCHO.md) rehízo las 219 tablas con otro algoritmo. También descartó por filas los 1.680 órdenes del multiconjunto imposible. Comprobó doce ideales completos y el lema de tramos binarios. En nueve exteriores ya hay una geometría que impide tanto (P) con las columnas originales como las dos listas de RECTA_PERFILES. El ejemplo se detalla en la §5 de la revisión.

Antes de las tablas se intentaron tres brazos para una única recta. Con tres centros livianos [no alcanza recortar una sola caja](UNA_CAJA.md) aunque cambien las tres composiciones. Un [pegado de tres pivotes](OMISIONES_OCHO.md) sí cubre tres centros de la anticadena con dos pesos acotados. Si se reemplazan esos dos pesos por masas agregadas de $3w/2$, la unidad $(0,3,1)$ pierde el apoyo. La [revisión de ambos intentos](REVISION_OCHO_Y_CAJA.md) precisa las hipótesis. Ninguna de esas dos notas se usa en la prueba del teorema.
