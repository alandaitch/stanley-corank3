# Revisión independiente de orugas con tamaños pares desiguales

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Revisé [Exceso de la clase liviana](ORUGAS_PARES_C.md) y [Exceso de la clase pesada](ORUGAS_PARES_B.md) sin leer programas del autor. Tomé como antecedentes [Orugas pares](ORUGAS_PARES.md) y el transporte con reserva repetida de [Estrellas, §2](ESTRELLAS.md).

## Ronda 1. Casos de saturación y pasos de borde

En exceso liviano la última fila de la base tiene índice menor que $M$ incluso con todas las parejas de letras pesadas en ternas mixtas inferiores. En exceso pesado se usa la excepción de Orugas pares antes de retirar la cola. Con $k<M$ las fórmulas inferiores conservan las sueltas necesarias, en particular el contacto de una $C$ individual con una mixta si la hay.

Conté las reservas y parejas puras de cada fila. En la parte con exceso liviano las filas de tipo $H_j$ par descuentan dos pesadas además de la reserva liviana y la otra suelta liviana. Su uso exige una arista saliente pesada. Esa letra pesada no puede estar en las puras ni en las mixtas del mismo centro. Por paridad quedan al menos dos pesadas fuera de las parejas, lo necesario. Un sucesor con salida pesada nunca tiene índice $M$. Una hoja con índice $M$ puede tener entrada liviana y ningún sucesor. La palabra $Z$ coloca la reserva y una segunda liviana, sin perder una pura exigible. Análogamente con exceso pesado el caso $D_{2n}$ deja dos pesadas, una necesaria para la reserva y la segunda por paridad. Las filas de aislados pares permiten todas las puras del exceso. Una cola con parejas fijas permite abrir cualquier cantidad de ellas después de asignar las de la parte activa.

Verifiqué con exceso liviano que el único paso $R\to D$ negativo se usa entre componentes, sin fusión. Si hay salida pesada desde una fila que acaba de entrar por liviana, se viene de $E$ o $H$ y la última letra abierta es pesada. Si hay salida liviana y el sucesor pasa a pesada, toda la lista de hijos de ese progenitor paga a la izquierda. Con una hoja saturada se permite el cambio de signo de $Z$ al hijo siguiente pues se mantiene el progenitor en contacto por el lado original. En los demás casos el inicio de la lista de hijos tiene exactamente el signo impuesto. Si no hay sucesor el último hijo vuelve a $D$ o $R$. En exceso pesado, $A_jL$ y $D_j$ tienen también el último peso necesario para una llegada por la derecha. Los testigos de cierre de Estrellas se aplican en estos cambios incluso abriendo las puras antiguas.

## Ronda 2. Cálculo por residuos

Para exceso liviano, con $d=4n$, los cortes de $P$ y $D$ coinciden con el patrón común hasta $d-2$. Las dos caídas a $-2,-3$ en $d,d+1$ y el retorno a $-2$ en $d+2$ dan las entradas del patrón $g$. En $E$ de índice menor que $M-1$ la última copia invertida produce $-3,-4,-3,-2$ desde $d-1$. En los pasos ascendentes $e\to g\to f$ la diferencia con el vecino siguiente siempre tiene valor absoluto uno, incluso en la cola. El paso de un extremo al otro no se usa. En el tramo irregular de $H$ impar, los cortes abiertos de residuos $0,1,2,3$ dan $-2,-3,-2,-1$. Para la entrada negativa solo faltan en ese tramo longitudes de residuos 0 y 2, con vecino anterior de valor $-1$ o $-3$. Para la salida positiva basta comparar con los vecinos siguientes de $g$, ya comunes cerca del final. Para $Z$ se dispone de la longitud uno común y de todos los pares de valor $-2$. Los saltos a las otras palabras se limitan a un vecino impar de valor $-1$ o $-3$. Las longitudes de $N$ abiertas tienen exceso $-1$ en las impares. El posible fallo al retroceder desde la longitud $d+2$ hacia $D$ no ocurre porque siempre se dispone del extremo.

En exceso pesado las dos copias de la última pareja $L$ alargan los patrones de las filas no saturadas en 1 y 2. En la nueva familia $D$, la racha inicial de mixtas da exceso cero y el valor posterior depende únicamente de la paridad de la racha. Se recuperan los residuos de $g$ en ambas continuaciones. La comparación de $f$ y $g$ a longitudes iguales y vecinas se mantiene hasta los extremos. Desde $N_jL$ al nuevo $D$ el aumento a igual longitud puede ser de dos unidades en los residuos 1 o 2 y el siguiente valor de $g$ siempre está a distancia uno. El argumento inverso para signo negativo hacia $A_jL$ coincide con el de tamaños iguales. No encontré una excepción con $n=1$.

## Ronda 3. Verificación finita complementaria

Escribí un [programa independiente](rev_orugas_desiguales.py) que compara directamente los pares de cantidades de letras, sin utilizar los patrones. Para $1\le n\le10$ resultaron [26 130 y 16 100 ventanas válidas](rev_orugas_desiguales.log), respectivamente. Este control cubre las palabras activas y los signos, sin pretender sustituir la prueba para todos los tamaños.

Dictamen favorable para los dos enunciados.
