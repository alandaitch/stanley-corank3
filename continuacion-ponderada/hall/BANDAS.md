# Marcas obtenidas mediante franjas rectangulares

Fijemos un punto $p$ como centro de contracción.
Los otros puntos se reparten entre los grupos $G_1,\ldots,G_s$ de sus rectas incidentes.
Fijemos ese orden y otro orden dentro de cada grupo.
Sea $a_v$ el peso del punto $v$.
Sea $g_i$ el peso total del grupo $G_i$.

La escalera $E$ tiene una franja horizontal para cada $i<s$.
Su altura vale $g_i$ y su anchura vale $g_{i+1}+\cdots+g_s$.
Fraccionemos esa altura usando los $a_v$, respetando el orden elegido.
Así obtenemos una banda horizontal por punto $v$ fuera del último grupo.
Para cada recta $L$ por $v$ que evita $p$, definamos
$$
b_{v,L}=\sum_{q\in L\cap(G_{i+1}\cup\cdots\cup G_s)} a_q.
$$
Descartemos los valores nulos.
Los restantes suman la anchura de esa banda.
En efecto, $v$ determina una sola recta con cada punto posterior.
Cortemos horizontalmente la banda según esas anchuras, en cualquier orden.
En cada rectángulo marquemos su celda superior derecha.

**Criterio.** Los extremos derechos se miden desde cero, excluyendo la columna siguiente.
Sea $c$ un extremo de la banda superior de dos bandas contiguas.
Supongamos que la banda inferior tiene un extremo $b$ con $c\le b\le c+a$.
Aquí $a$ denota la altura de la banda superior.
Exijamos esto para cada extremo superior de cada par contiguo.
Entonces las marcas realizan el histograma del pegado por $p$.

**Prueba.** Cada celda está dominada por la marca de su propio rectángulo.
Dentro de su banda, ninguna otra marca dominante tiene grado menor.
Toda marca superior de extremo $c$ puede bajarse una banda.
Elegimos una marca inferior de extremo $b$ entre $c$ y $c+a$.
Su coordenada horizontal aumenta a lo sumo $a$.
Su coordenada vertical disminuye exactamente $a$.
Por tanto, la nueva marca tiene grado a lo sumo igual.
Si la marca original dominaba una celda inferior, la nueva también la domina.
Iterando alcanzamos la banda propia de la celda.
Su marca rectangular da por tanto la mínima distancia noreste.
El histograma del rectángulo es $[a_v]_t[b_{v,L}]_t$.
Aquí $[d]_t=1+t+\cdots+t^{d-1}$.

Dos puntos distintos de $L$ pertenecen a grupos distintos, pues $p\notin L$.
Ordenemos los puntos de $L$ según sus grupos.
La escalera de rango dos para $L$ tiene una banda por punto, excepto el último.
Esa banda tiene altura $a_v$ y anchura $b_{v,L}$.
Su rincón superior derecho tiene grado $w_L-2$.
Por tanto, al invertir respecto de ese grado, su histograma vale $[a_v]_t[b_{v,L}]_t$.
Sumar primero sobre $v$ da $t^{w_L-2}H_{N|L}(1/t)$.
Sumar después sobre $L$ da exactamente el histograma del pegado. $\square$

**Dos grupos.** Cuando $s=2$, las rectas exteriores tienen exactamente dos puntos.
Para todas las bandas del primer grupo, ordenemos los bloques según el segundo grupo.
Todas las bandas tendrán idénticos extremos. Se cumple el criterio para pesos arbitrarios.

## Contraejemplo al criterio de bandas

La configuración tiene diez puntos.
El centro es $p=9$. Los otros grupos son $012$, $345$ y $678$.
Cada grupo junto con $p$ forma una recta.
Las nueve transversales son $\{i,3+j,6+((i+j)\bmod 3)\}$ para $0\le i,j<3$.
Este listado cubre cada par exactamente una vez. Así define una matroide de rango tres.
Los pesos respectivos son $6,2,1\mid1,5,2\mid1,2,5\mid1$.

Ningún orden de grupos, puntos y bloques verifica el criterio.
El programa bandas_dp.py realiza una búsqueda exhaustiva para este ejemplo.
Prueba los seis órdenes de grupos.
Su estado retiene los puntos pendientes y los extremos de la banda anterior.
Para cada próximo punto prueba todas las permutaciones distintas de sus anchuras.
Descarta exactamente las que infringen la condición consecutiva.
Llegar sin pendientes al último grupo completaría una solución.
El registro testigo_bandas.log informa 144 estados, sin solución.
El control independiente rev_bandas.py propaga perfiles en las 216 secuencias de puntos.
Ninguna mantiene un perfil válido hasta el final.

El histograma general de este mismo ejemplo sí admite marcas.
Sobre la escalera de composición $(9,8,8)$ bastan 18 marcas.
Sus distancias desde cero hasta once tienen frecuencias
$$
(18,27,27,27,27,24,18,14,11,8,5,2).
$$
testigo_bandas.py obtiene las marcas por eliminación de puntos.
Luego comprueba cada distancia y reconstruye el objetivo directamente desde las rectas.
Las coordenadas exactas aparecen en testigo_bandas.log.

La existencia universal de marcas sigue abierta.

## Necesidad dentro de la construcción de rincones

La condición consecutiva también es necesaria para los bloques y marcas fijados.
Supongamos que un extremo superior $c$ no tiene extremo inferior en $[c,c+a]$.
La banda inferior tiene al menos la anchura de la superior.
Tomemos la celda de abscisa $c-1$ en su última fila.
Su propio extremo $b$ es el primer extremo inferior que satisface $b\ge c$.
Por la violación, $b-c>a$. Esa es su distancia a su propio rincón.
La marca inmediatamente superior de abscisa $c-1$ dista sólo $a$.
Las otras distancias nunca superan las distancias a sus propios rincones.
Por tanto, baja estrictamente la suma de todas las distancias.
El histograma obtenido difiere necesariamente del requerido.

## Fallo en todos los centros de un plano proyectivo

Tomemos $PG(2,3)$ sobre el cuerpo con tres elementos.
Normalicemos sus representantes poniendo un uno en su primera coordenada no nula.
Ordenemos las trece ternas normalizadas lexicográficamente, usando $0<1<2$.
En ese orden, asignemos pesos
$$ (7,7,12,7,10,10,7,6,11,8,12,12,6). $$
Para ninguno de los trece centros existe una construcción de rincones por estas bandas.
Cada centro determina cuatro grupos de tres puntos.
El testigo prueba los 24 órdenes de grupos y todos los órdenes internos y de bloques.
La condición anterior permite descartar exactamente los prefijos inviables.
testigo_todos_centros.log indica cuántos estados se verificaron para cada centro.
La auditoría independiente rev_pg_bandas.py, por propagación de perfiles, también descarta los 312 órdenes de grupos.

Esta matroide ponderada sí admite un ideal puro.
El mismo registro da una pila distinta con sus diez centros y composiciones.
Se verificaron todas las inclusiones entre escaleras sucesivas.
El ideal tiene 159.354 monomios y 27 maximales del mismo grado.
Su numerador hasta el grado maximal coincide completamente con el obtenido por las rectas.
