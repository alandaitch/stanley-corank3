# Revisión independiente de Ternas de listas y cadenas de rectas para pesos próximos

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [TELX1 y TELX2](TERNAS_Y_LINEAS.md) en dos vueltas.
No encontré objeciones matemáticas pendientes.
Preparé y ejecuté mi programa sin consultar el programa ni el registro del autor.

## Primera vuelta

### Tres listas y las cotas de comparación

Al restar la media común los tres perfiles decrecientemente ordenados
son cóncavos y tienen extremos cero.
La pendiente media del perfil central hasta $q$ es $C/q$
y desde $q$ hasta $n$ es $-C/(n-q)$.
En los dos lados del corte, la concavidad encierra las pendientes que usa la rotación
entre esos dos valores.
Para las otras listas, cuyos valores en $q$ alcanzan $C$,
las cuerdas correspondientes dan las cotas en sentidos opuestos.
En el caso impar, en la posición $q+1$ de la primera parte,
la nueva suma es $-C$ y la cota superior requerida es no negativa.
Esto prueba TELX2 también con empates.

Para la comparación desplazada del §3, resté $2M$ de cada masa.
Cada desviación está entre cero y $2\Delta$ y las dos sumas de desviaciones coinciden.
La mayor pérdida en el prefijo de longitud $j+1$ respecto al de longitud $j$
queda acotada por $2\Delta\min(j,m-j-1)$.
El mayor aumento está acotado por $2\Delta\min(j+1,m-j)$.
Con $m$ par y $M\ge m\Delta$, al restaurar la media de referencia se obtiene
un valor entre $M+\Delta$ y $3M$.
El margen de índices iguales se deduce por ambos extremos del mismo modo.

### Filas locales

Las capas después de la primera tienen tamaño al menos ocho,
porque cada una admite al menos cinco emparejamientos perfectos distintos sin aristas comunes
y su tamaño es múltiplo de cuatro.
Por ello las condiciones de DANX1 sobre las capas anteriores a la entrada en $T$
se deducen de $M\ge m\Delta$.
La entrada en la primera lista decreciente de masas es válida aun si
la preparatoria inicial solo es baja en cada capa por separado.
El prefijo de longitud fija más pesado en todas las capas juntas
alcanza la suma de los correspondientes prefijos de mayor masa por capa.

En (4), la última pareja de $X$ tiene masa mayor que $e$.
Por eso la esquina de primera anchura $L$ no anula la anterior.
Su cancelación en la serie usa el término de grado $D-e$.
Las otras transiciones de esquina dan las masas de las parejas por diferencias.
El término final de grado $L$ corresponde al rayo de masa $a+e$.
Si $a=0$ o $e=0$ se recupera directamente una lista ordinaria.

El paso de $F$ a $G$ usa $0\le F_j-G_j\le b$.
Para $H$ con $h_m\le s$, el aumento $H_{j+1}-G_j-b$ está en $[0,u]$
porque $H_j\le G_j$ y los incrementos de $H$ no superan $h_m$.
Para $h_m>s$ la diferencia $G_j-H_j$ está entre cero y $u$.
En el regreso a $K$ la diferencia $K_{j+1}-H_j$ es cóncava.
Su mínimo se obtiene en un extremo y el criterio de orden de grupos
asegura que ambos extremos alcanzan $h_m$.
La cota superior usa $s+v\ge3M$.
Las esquinas que se continúan uno o dos pasos conservan exactamente sus coordenadas.

### Empalme de bloques

Un punto interno de $T$ ya insertado fuera de la recta activa debe ser individual.
Una recta posterior no puede contener a ese punto y al centro nuevo simultáneamente
porque al abrirse ya compartiría dos puntos con los anteriores.
Las palabras laterales fijas trasladan todas las esquinas locales en las mismas cantidades.
También trasladan los valles, por lo que se conservan las cancelaciones.

Al acabar en una fila $F$ se pone a la izquierda el punto recién agregado,
con la nueva lista exterior creciente.
La diferencia de prefijos compensa como máximo ese peso.
Al acabar de las demás formas, se dejan a la izquierda los puntos de masa $e$
y se usa una nueva lista decreciente.
La última $G$ de una cola es creciente.
La $H$ y las preparatorias admiten la misma comparación, con la salvedad inicial ya verificada.
La posición del posible punto común se puede fijar dentro de su lado sin afectar las inclusiones.
Si se refleja el bloque siguiente, la elección entre preparatoria y $F$ debe invertirse.
Pedí detallar el efecto sobre el orden de las palabras laterales.

## Segunda vuelta

La versión revisada precisa el intercambio e inversión de las palabras laterales
al reflejar la lectura y la conservación de sus posiciones físicas.
También acota a algunos tamaños la comparación de amplitudes con DANX1.
Se mantienen las dos ramas de la última fila de cada terna y las reglas de salida.

## Control independiente

El [programa](revision_ternas_y_lineas/revision.py) requiere Python 3.10 o posterior
con aserciones activas. Véase el [registro](revision_ternas_y_lineas/revision.log).

~~~sh
python3 -B revision_ternas_y_lineas/revision.py
~~~

* Ensayé TELX2 sobre 13 120 ternas de listas, de longitudes de dos a nueve
  y entradas enteras de cero a tres, agrupadas por suma y sin repetir por orden.
* Generé 920 secuencias de las filas de $T$ con una o dos capas.
  Usé rectas aisladas de tres a diecisiete puntos y familias de hasta cinco bloques
  con y sin intersecciones.
  Elegí las masas exteriores por emparejamientos circulares distintos en cada capa.
  En la primera lista baja de $T$ usé listas crecientes por capa, intercaladas.
  Es un caso de la comparación del §4 para la salida de esa fila.
  No reconstruí las inserciones anteriores a $T$.
* Verifiqué por dominación directa las inclusiones entre las filas ensayadas.
  Para cada fila reconstruí el numerador por franjas verticales y lo comparé
  con el dado por las masas de todos sus rayos reales.
  Toda esquina con suma de anchuras inferior a la masa previa tuvo una copia idéntica
  en la fila precedente.
  Hubo 12 328 filas, 4246 continuaciones de esquina y 287 reflexiones.
  Las dos ramas de $H$ aparecieron 1508 y 1113 veces respectivamente.
  Se cubrieron las cuatro clases de salida de bloque.
