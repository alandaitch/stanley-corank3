# Revisión de Dos listas para cinco, seis o siete emparejamientos perfectos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión por otra instancia del modelo. No es revisión humana.

## 1. Dictamen

Las dos lecturas y el control independiente son favorables a FODX1 y FODX2 de
[Factores de ocho](FACTORES_DE_OCHO.md).
Se mantiene el carácter de pruebas candidatas asistidas por cómputo.
El control cubre la parte discreta nueva.
No repite la enumeración de [Giro con rectas largas](GIRO_LARGAS.md).
Para centros colineales o para Fano esa enumeración anterior no hace falta.

## 2. Primera lectura y control separado

Antes de ver el programa y el registro del autor revisé la primera versión y escribí el
[control alternativo](revision_factores_de_ocho/revision_factores.cpp).
Cada punto está identificado por su posición de peso no creciente.
Para dos cortes consecutivos de igual cardinalidad $m$, ordene los índices antiguos como
$a_1<\cdots<a_m$ y los nuevos como $b_1<\cdots<b_m$.
El criterio discreto equivale a
$$
 b_1\le a_1\le b_2\le a_2\le\cdots\le b_m\le a_m .
$$
En efecto $b_i\le a_i$ asegura que el corte nuevo nunca lleva menos índices en ningún segmento inicial.
Por otra parte $a_i\le b_{i+1}$ impide que lleve dos más.
Cada infracción se detecta en el segmento que termina en el menor de los dos índices comparados.
El segmento completo siempre da diferencia cero.
Esto justifica el control por intercalación de los tres cortes.
La suma por partes da la fórmula (1) del artículo.
Fijar la posición del bloque que contiene al índice extremo elegido anula exactamente la contribución correspondiente en los tres avances.

Para construir los 105 emparejamientos recorrí las permutaciones de las ocho cifras.
Conservé las que tienen cada pareja creciente y las primeras cifras de las parejas en orden creciente.
Un bit por pareja distingue las aristas utilizadas al reunir los emparejamientos.
Entre las filas de dos emparejamientos sin aristas comunes se obtienen 198 230 transiciones dirigidas en la variante sin posiciones fijas.

En cada familia de cinco a siete centros, el programa fija un terminal y parte de los 24 órdenes de su emparejamiento.
Añade al comienzo una fila cada vez.
Para cada subconjunto que contiene al terminal y cada centro inicial conserva el conjunto de órdenes posibles de esa primera fila.
La transición toma todos los predecesores por intercalación y, si corresponde, por posición fija.
Así, por inducción en el tamaño, conserva exactamente los órdenes que pueden comenzar una lista hasta el terminal indicado.
No hace falta llegar al conjunto completo porque la otra lista es no vacía.

En cada subconjunto se registran los terminales desde los que se llegó a alguna primera fila admisible para cero y para uno, por separado.
Al cruzar subconjuntos complementarios se recogen todos los pares de terminales alcanzables.
Se utiliza memoria nueva para cada familia.
Véase el [registro independiente](revision_factores_de_ocho/revision_factores.log).

| Centros | Familias | Cero ausencias | Una ausencia | Dos ausencias | Máximo de ausencias incidentes a un centro |
|---|---:|---:|---:|---:|---:|
| 5 | 137 592 | 137 531 | 61 | 0 | 1 |
| 6 | 43 680 | 43 452 | 224 | 4 | 2 |
| 7 | 6 240 | 6 004 | 220 | 16 | 2 |

En cinco y seis centros pasan las dos variantes de posición fija.
En siete fallan exactamente las siguientes familias.

| Posición fija | Familia de índices |
|---|---|
| 0 | 1, 15, 32, 53, 74, 82, 103 |
| 0 | 13, 22, 44, 55, 66, 75, 93 |
| 0 | 14, 17, 36, 59, 62, 81, 104 |
| 7 | 10, 29, 31, 50, 66, 85, 104 |

Para reproducir el control desde el directorio de la nota, ejecute

~~~sh
cd revision_factores_de_ocho
clang++ -std=c++17 -Wall -O3 revision_factores.cpp -o revision_factores
./revision_factores | diff - revision_factores.log
~~~

## 3. Segunda lectura

Leí la versión revisada, el programa en Python y su registro tras concluir mi control.
Los recuentos coinciden y la cuantificación sobre el segundo terminal quedó explícita.
El código original recorre las listas desde la primera fila y combina sus finales.
Al partir una familia de tamaño par en mitades iguales, enumerar cada posible primera mitad cubre también las dos asignaciones de las condiciones iniciales.

Con cualquier primer terminal prefijado, la tabla deja a lo sumo dos compañeros imposibles.
Basta elegir entre tres candidatos distintos.
En cinco centros incluso basta elegir entre dos.
En las variantes con posición fija, los conjuntos de fallos son disjuntos, como pide FODX2.

La reversión interna de la segunda lista toma complementos e invierte el signo sin modificar las cotas.
Los puntos cero y uno tienen peso máximo y segundo máximo.
Por ello se cumple el supuesto de extremos del §2 de
[Cuatro centros](CUATRO_SIN_COMPONENTES.md), también en caso de empate.
El traslado para recuperar la geometría de los centros es el del §2 de
[Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md).
La proyección suficiente por una última losa de peso máximo se obtiene como en
[Dos cuartetos](DOS_CUARTETOS_BINARIOS.md), §§3 y 7.
En particular la aplicación a un sistema de Steiner con un plano de Fano usa los 28 pares exteriores exactamente una vez.
No exige otras condiciones en la factorización.
