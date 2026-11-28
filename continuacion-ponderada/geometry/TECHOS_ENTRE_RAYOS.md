# Franjas continuas a través de los rayos

El centro $p$ tiene cualquier multiplicidad. Los puntos exteriores comparten cualquier multiplicidad positiva.
Trabajamos con cardinalidades exteriores antes de dilatar la pared.
Escribimos $g_i$ para los tamaños ordenados de los rayos.
Sea $b_j$ la cantidad de rectas exteriores de longitud mayor que $j$.
Se necesita un tramo horizontal de cada ancho hasta $|L|-1$, por cada recta $L$.
Cada tramo marca su extremo derecho.
Un corte superior necesita un corte inferior en la misma columna o la siguiente.
Entonces las distancias a marcas son horizontales. [Prueba de las distancias](FRANJAS_POR_MITADES.md)

Fijemos un entero $d$ tal que todas las exteriores tengan longitud a lo sumo $d+1$.
Cortemos la escalera mediante rectas verticales en abscisas múltiplos de $d$.
Desde arriba hacia abajo, el tramo físico $i$ contiene $g_i$ filas.
Cada una tiene ancho $g_1+\cdots+g_{i-1}$.
Podemos elegir los $g_i$ en orden creciente para la construcción siguiente.
Admite otros órdenes cuando alcanzan las alturas indicadas abajo.

## Paso entre dos tramos físicos

En cada fila hay franjas completas de ancho $d$ y hasta una franja parcial.
Consideremos primero una franja que era parcial con ancho $v>0$.
Su ancho nuevo es $u>v$, posiblemente $d$.
Por inducción, su fila anterior terminó con el único tramo de ancho $v$.
Pongamos las $u-v-1$ filas
$$
 (v+1,u-v-1),(v+2,u-v-2),\ldots,(u-1,1).
$$
El corte interno avanza una posición cada vez.
Cuando $u=v+1$ no se utiliza ninguna fila.
Si todavía quedan filas y $u<d$, las completamos con el único tramo $u$.
Si $u=d$, comienza allí un rectángulo completo de ancho $d$.
Cualquier primera fila suya tiene la marca $d$.
Esto cubre los cortes anteriores, que sólo pueden ser $d-1$ y $d$.
También cubre el corte $d-1$ cuando la transición estaba vacía.

Las franjas recién aparecidas pueden comenzar sin requisitos superiores.
Si son parciales, usamos filas con el único tramo de su ancho.
Si son completas, comenzamos directamente sus rectángulos.
Las franjas que ya estaban completas permanecen dentro de los mismos rectángulos.
En una franja antigua, hacen falta $u-v-1<g_i$ filas para la transición.
Esto es automático con $g_i\ge g_{i-1}$, pues $u-v\le g_{i-1}$.
También es automático si $g_i\ge d-1$, independientemente del tamaño anterior.
Cada franja parcial termina así con la fila única requerida para la próxima etapa.

Podemos variar los tramos de las filas parciales posteriores a la transición.
Para un ancho $u$, repetimos el ciclo $(u),(1,u-1),\ldots,(u-1,1)$ con fase libre.
Elegimos la fase que termine en $(u)$.
Al empezar, el corte $u$ cubre toda exigencia fronteriza.
Dentro del ciclo, cada corte se conserva o se desplaza una unidad.

**Criterio.** Llamemos $c_j$ al número de tramos $j$ gastados en los techos.
Si el perfil $b_j-c_j$ admite un mosaico en ancho $d$, existe una pared ponderada.

En efecto, los rectángulos completos pueden concatenarse verticalmente.
El área residual es exactamente la suma de sus áreas, por la identidad de pares.
Restituimos las filas adjudicadas a cada rectángulo.
La demostración anterior verifica todas las transiciones dentro de cada franja.
Su borde derecho siempre está marcado, incluso cuando es el borde físico exterior.
Por tanto ningún paso entre franjas acorta las distancias horizontales.
Las esquinas auténticas de la escalera tienen marcas.
Concluimos por el [criterio de marcas](../raiz/MARCAS.md) y la dilatación exterior. □

## Dos residuos, cualquier cantidad de rayos

**Teorema.** Sea $d\ge3$ con parte impar a lo sumo quince.
Cada rayo puede tener cualquier tamaño congruente a cero o menos uno módulo $d$.
Las exteriores pueden tener cualquier longitud hasta $d+1$.
Ordenemos los rayos del segundo tipo por tamaños $h_1\ge \dots\ge h_m$.
Agrupemos $h_2,\ldots,h_m$ en tandas consecutivas de $d$ términos, la última posiblemente incompleta.
Pedimos
$$
 b_{d-1}\ \ge\ \sum_{\text{tandas }G}(\max G+(|G|-2)^+). \tag{1}
$$
Entonces el vector dual ponderado es puro. Si $m\le1$, la suma vale cero.

Primero ubicamos todos los rayos divisibles. Después ubicamos los $h_i$ en el orden elegido.
Como $h_i\ge d-1$, la construcción anterior tiene suficientes filas.
Elegimos el único tramo parcial, sin rotaciones.
La primera lista no paga techos; el primer $h_1$ tampoco.
En una tanda, el paso $t$, con $1\le t\le d$, deja una franja parcial de ancho $d-t$.
Si $t=d$, su ancho es cero.
Cada anchura global aumenta al menos $d-1$.
Por eso, desde $t=2$, la antigua franja parcial siempre llega al ancho completo $d$.
Sus filas de transición usan pares de tramos complementarios respecto de $d$.
En el paso $t$, aparecen exactamente $1,\ldots,t-2$ y sus respectivos complementos.

Sea $p$ el largo de la tanda, con alturas $v_1\ge\cdots\ge v_p$.
Para $1\le j<d$, su cargo exacto es
$$
 c_j^{(G)}
 =(p-1-j)^+ +(p-1-(d-j))^+
 +\mathbf1_{1\le d-j\le p}\,v_{d-j}. \tag{2}
$$
También vale $c_d^{(G)}=0$.
La notación del último término significa cero cuando el índice queda fuera de la tanda.
Las dos primeras sumas cuentan las transiciones.
El último término cuenta las filas de ancho parcial $j$.
En particular $c_{d-1}^{(G)}=v_1+(p-2)^+$.

Para $j\ge\lceil d/2\rceil$ el cargo (2) es no decreciente.
En efecto, la suma simétrica de dos funciones convexas crece desde el medio.
El último término también crece, por el orden de las alturas.
En la mitad izquierda, $c_{d-j}^{(G)}-c_j^{(G)}$ es no negativo y no creciente.
La parte simétrica cancela.
Para verlo en el resto, prolonguemos los $v_t$ con ceros después de $p$.
La diferencia es $v_j-v_{d-j}$, con una sucesión no creciente.
Acumulamos ambas afirmaciones por tandas.

Al plegar el ancho $d$, primero se pagan las filas $d$.
Después se empareja cada longitud $d-j$ con una longitud $j$, para $j<d/2$.
Por (1), todas las demandas en la mitad derecha son no negativas.
Además decrecen en el índice, asegurando continuidad de los cortes del prefijo.
Para $j<d/2$, el resto tiene frecuencia
$$
 (b_j-b_{d-j})+(c_{d-j}-c_j).
$$
Es no negativa y no creciente, incluso si $d$ es impar.
Cuando $d$ es par, el punto medio conserva su propia frecuencia no negativa.
Para este punto, la convexidad simétrica también alcanza el índice $d/2$.
Por tanto el perfil residual satisface las hipótesis del reparto impar o de la bisección.
En los anchos pares se biseca y el ancho medio acepta una última demanda arbitraria.
En los anchos impares se reparte este perfil monótono entre las dos columnas.
Para la parte impar hasta quince se aplica el [reparto demostrado](../hall/FRANJAS_IMPARES_HASTA_QUINCE.md).
El control independiente usa
[átomos de suma cero](rev_impares_atomos.cpp) y [parches](rev_impares_atomos.py).
Esto completa el mosaico. □

**Diseños transversales perforados.** Consideremos $TD(q+1,q)$ con $q\ge4$ y parte impar hasta quince.
Su centro distingue los $q+1$ rayos de tamaño $q$.
Cada exterior tiene $q+1$ puntos, uno por rayo.
Podemos suprimir hasta un punto arbitrario de cada rayo.
Las supresiones pueden pertenecer a las mismas exteriores.
El centro conservado y el fondo admiten multiplicidades positivas independientes.

En efecto, antes de suprimir hay $q^2$ exteriores.
Cada punto suprimido pertenecía a $q$ de ellas.
Si se suprimieron $m\le q+1$ puntos, hasta $mq/2$ exteriores perdieron dos o más.
Quedan al menos $q^2-mq/2\ge q(q-1)/2$ rectas de longitud $q$ o $q+1$.
Sólo hay una tanda de hasta $q$ términos.
El presupuesto (1) pide hasta $(q-1)+(q-2)=2q-3$ de esas rectas.
La desigualdad $q(q-1)/2>2q-3$ vale para $q\ge4$. □

**Controles.** El [programa](techos_de_franjas.py) verifica distancias físicas en toda la escalera.
En 300 modificaciones de $PG(2,q)$, con $q=4,8,16$, comprobó 227 mosaicos.
Cuarenta y ocho impiden todos los órdenes de la [bisección por rayos](FRANJAS_DE_ANCHOS_VARIABLES.md).
La [segunda prueba](sonda_quitar_un_punto.py) cambia las coordenadas efectivas de cada punto suprimido.
Ver [primer registro](techos_de_franjas.log) y [perforaciones](sonda_quitar_un_punto.log).
El [control independiente](../hall/residuos_cortos.py) reconstruye los cargos y comprueba las paredes.
Incluye 64 diseños transversales y 95 perfiles adicionales. [Registro](../hall/residuos_cortos.log)

El mismo programa verificó 32 geometrías con tamaños diferentes dentro de cada residuo.
En diez correspondieron varias tandas. El control recorrió 3.919.113 sitios.
