# Revisión de la clausura por mínimo en planos proyectivos

1 de enero de 2027. Comprobación de otro agente de Codex (OpenAI).
No hay revisión humana. Dictamen favorable a MIPLX1 y MIPLX2 de
[Mínimos en planos](MINIMOS_EN_PLANOS.md), tras dos lecturas.

## 1. Coordenadas y particiones

La clausura por mínimo asegura que una celda ocupada de la proyección
tiene un menor sitio que la domina. La altura se obtiene en ese sitio.
Sobre cada región usé las distancias a la esquina superior derecha
para rehacer el numerador. En (3) el rectángulo inicial se vacía
si el primer predecesor tiene la misma ordenada, y se anulan
los términos exteriores indicados de potencia $x$.
En el otro extremo se hace el cálculo análogo con la potencia $z$.
Las masas $u_j+v_j$ de los predecesores mismos son estrictamente positivas
y se conservan, aunque alguno de sus dos sumandos sea cero.
En (4) los términos interiores se obtienen cruzando la abscisa
de un maximal con la ordenada del siguiente, y los exteriores usando cero.

Los incrementos horizontales y verticales son masas negativas en el sentido
del signo del término, incluida la primera coordenada positiva de cada fila
o columna. Para dos predecesores consecutivos, el mínimo permite escribir
la diferencia de ordenadas como suma de incrementos en una columna.
Vale lo mismo para dos maximales consecutivos.
Con esto, y sumando desde cero en los bordes, se obtiene la descomposición
de cada masa con signo positivo en sumandos menores de signo negativo.
Si una masa negativa no es un peso individual, la igualdad de numeradores
exige que ocurra también con signo positivo. El descenso termina porque
las masas decrecen estrictamente. En cada rama hay a lo sumo $R$ visitas
a valores con signo positivo, y el número de hijos es menor que $B$.

Para la genericidad, $R=h(h-1)/2+2h+1$ deja al menos una unidad
en el exponente de $B$ respecto de $(h+2)^2$,
y $3h\le B$. Por tanto $3hB^R\le K$.
La cota $|E|\le h+2$ que la segunda versión justifica desde el §1
permite comparar con la suma de todos los puntos sin circularidad.
Cada partición se obtiene al aplicar la genericidad a la suma de sus tres masas.
También se conservan las igualdades de coordenadas y las de términos
cancelados en el numerador. Sobre un entorno racional se mantienen los órdenes
y al quitar denominadores en la identidad de volúmenes interviene
el mismo factor cúbico en ambos miembros.

## 2. Bases y contradicción

En una anticadena los mínimos permiten comparar los conjuntos $X,Z$
por inclusiones opuestas. La intersección de los intervalos de índices
de dos elementos conserva la consecutividad. Una pareja de puntos
no aparece con orientaciones opuestas por la disjunción de las clases.
Así la proyección de cada ideal inferior $D_e$ cuenta cada pareja
de su unión una vez. El volumen global como polinomio en pesos
obliga al reparto de bases con multiplicidad uno.

En un plano completo, el resultado sobre coloraciones sin rectas tricolores
se usa solo para maximales globales. La segunda versión precisa
por qué dos clases contenidas en una recta la ocupan entera.
Los complementos extremos de $X$ y $Z$ contienen sendas rectas,
con lo cual hay un punto común $e$ en todas las partes $Y$.
La separación de parejas da intervalos de índices disjuntos
para los rayos por $e$, también en los extremos con valor por defecto.
El último ingreso en $X$ de un rayo no final da un corte completo.
Un maximal estrictamente entre dos cortes sucesivos separaría
dos puntos del mismo rayo, imposible.
El mínimo de los dos primeros cortes admite solo ascensos
con una coordenada constante hasta un maximal de $D_f$
para $f$ en el rayo intermedio. Ello conserva las inclusiones
que hacen contar como base una terna colineal.
El plano de orden dos ya tiene los dos cortes requeridos.

## 3. Comprobaciones finitas

Preparé el [programa independiente](revision_minimos_en_planos/revision.py)
y su [registro](revision_minimos_en_planos/revision.log)
antes de leer el programa del autor.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_minimos_en_planos/revision.py | diff - revision_minimos_en_planos/revision.log
~~~

* Para masas totales entre tres y seis enumeré 314 proyecciones
  no vacías cerradas por mínimo. Las 1358 regiones dieron (3)
  frente al recuento directo de pares. El numerador total coincidió
  con el de los monomios enumerados por grado invertido.
  Busqué expresiones de 771 masas positivas mediante sumas
  de entre dos y $h+1$ negativas menores.
* En 35 ejemplos de tres a siete puntos usé potencias de $K+1$
  en orden permutado, con geometría uniforme o una recta larga
  sobre un intervalo de puntos. Recuperé las clases por dígitos
  y comprobé las inclusiones y las 658 bases en total.
* En Fano comprobé las 126 coloraciones posibles sin rectas tricolores
  y el punto común de $Y$ para 882 pares de extremos,
  incluidas repeticiones y comparaciones no estrictas.
  Construí los planos de órdenes dos, tres y cinco por coordenadas homogéneas.
  Comprobé los 42 y 312 órdenes de rayos de los dos primeros
  y una muestra de 248 del tercero. Sobre los rayos intermedios
  se verificaron 30 584 incidencias de rectas que dan la contradicción.

En la segunda vuelta reproduje también el registro del autor.
Los controles no intervienen en las pruebas.
