# Triángulos y familias maximales en planos proyectivos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Clasificación

En un plano proyectivo finito de orden $q\ge2$ use los colores $1,2,3$.
Una familia de coloraciones sobreyectivas distintas es admisible
si ninguna recta lleva los tres colores y toda pareja de coloraciones
es compatible en el sentido de [Fibras de tipos](FIBRAS_DE_TIPOS.md).
Esto último pide que los cambios de color, omitiendo los puntos fijos,
formen un grafo sin ciclo dirigido.
No se supone representabilidad.

**Teorema candidato TPLNX1.**
Toda familia admisible se extiende a una de cardinal $6(q-1)$.
Las familias maximales por inclusión son exactamente las de ese cardinal.
Son
$$
             (q^2+q+1)(q^2+q)q^2\,((q-1)!)^3                      \tag{1}
$$
y se construyen como sigue.

Elija un triángulo de puntos $A_1,A_2,A_3$ con esos nombres.
Para cada $i$, sean $j<k$ los otros dos colores y sea $L_i=A_jA_k$.
Elija un orden de los $q-1$ puntos de $L_i$ distintos de $A_j,A_k$.
Para cada prefijo, incluido el vacío y el total,
coloree $A_j$ y ese prefijo con $j$ y el resto de $L_i$ con $k$.
Incluya las dos extensiones siguientes.

* Dé color $i$ a $A_i$. En cada recta por $A_i$, dé a los demás puntos
  el color que tiene su intersección con $L_i$.
* Dé color $i$ a todos los puntos exteriores a $L_i$.

Tome la unión para los tres índices, sin repeticiones.

En particular el defecto mínimo de [DSUPX1](DEFECTO_SUPERMODULAR.md)
es $q^3-6(q-1)$, pues hay $q^2+q+1$ rectas de tamaño $q+1$.
Es positivo para $q\ge2$, de modo que no existe un tipo universal
en el sentido de [FTUPX2](FIBRAS_DE_TIPOS.md).
Para $q=2$ se recuperan las 168 familias de DSUPX3.
Esta conclusión solo trata las familias fijas de coloraciones.

## 2. Formas posibles y ternas comunes

Por [Colores con puntos borrados](COLORES_CON_PUNTOS_BORRADOS.md), §1,
aplicado sin borrar puntos, cada coloración tiene alguna de estas dos formas.

* **Punto de índice $i$.** El color $i$ está solo en un punto $A$.
  Cada recta por $A$ tiene un color constante fuera de él.
* **Recta de índice $i$.** Todos los puntos exteriores a una recta $L$
  tienen color $i$ y sobre $L$ se usan los otros dos colores.

En efecto, en la segunda alternativa de aquel resultado,
dos clases están en una recta y por eso ocupan toda la recta.
El texto citado atribuye la descripción para planos completos
a Hales y Straus.
Los tamaños, salvo permutación, son
$(1,hq,(q+1-h)q)$ y $(q^2,h,q+1-h)$ respectivamente, con $1\le h\le q$.
Se admiten coloraciones que tengan ambas formas.

Dos coloraciones distintas de la familia nunca tienen los mismos tamaños por color.
Si los tuvieran, las flechas de cambio formarían un grafo no vacío equilibrado
y habría un ciclo dirigido.
Cada forma permite $3q$ tamaños ordenados.
Coinciden en las seis permutaciones de $(1,q,q^2)$.
Así se obtiene la cota superior $6(q-1)$.

Dos coloraciones de las formas indicadas siempre admiten una terna
que lleva los tres colores en ambas.
Usaremos que dos particiones de un conjunto en dos partes no vacías
separan simultáneamente alguna pareja.
Si no, todo par separado por la primera coincidiría en la segunda,
y por transitividad la segunda tendría una sola parte.

* Para dos puntos distintos $A,B$, elija por $A$ una recta
  de color distinto al de $B$ en la primera coloración.
  Elija por $B$ otra de color distinto al de $A$ en la segunda.
  Su intersección completa $A,B$.
  Si los puntos coinciden, use dos rectas separadas simultáneamente
  por las dos particiones de las rectas incidentes.
* Para dos rectas distintas tome la intersección y en cada una
  otro punto de color distinto del de la intersección en su coloración.
  Si las rectas coinciden, use una pareja separada por ambas particiones
  en la recta y un tercer punto exterior.
* Para un punto $A$ exterior a una recta $L$,
  las dos coloraciones dividen $L$ en dos partes.
  Tome una pareja separada por ambas y agregue $A$.
  Si $A\in L$, tome en $L$ un punto de color distinto del de $A$
  en la coloración de recta.
  Complete con un punto de otro rayo por $A$ que dé el tercer color
  en la coloración de punto.

En una pareja compatible toda terna así conserva los colores punto por punto,
pues una permutación no idéntica produciría un ciclo.
En particular cada color tiene clases que se intersectan.

## 3. Incidencias de las formas dentro de la familia

En adelante solo considere coloraciones de una familia admisible no vacía.

Para un índice $i$ hay a lo sumo un punto $A_i$ que aparece en la primera forma.
En toda la familia ese punto tiene color $i$, por la intersección anterior.
También hay a lo sumo una recta $L_i$ de la segunda forma para ese índice.
Si hubiera dos distintas, la terna de las dos rectas del §2
daría colores distintos en el punto de la primera exterior a la segunda.
Dos índices distintos no usan la misma recta,
pues en una terna común el punto exterior conservaría su color.

Cuando existen, $A_i$ y $L_i$ no son incidentes.
Para $i\ne j$, si existen $A_i$ y $L_j$, se tiene $A_i\in L_j$.
Además toda coloración de punto $A_i$ da al resto de $L_j$
el tercer color $k$.
Se deduce de la terna del caso incidente del §2,
pues en la coloración de recta el segundo punto de esa terna
sobre $L_j$ lleva el color $k$.
Si existen $L_i,L_j$, su intersección tiene el tercer color
en todas las coloraciones de ambas rectas.
En particular tres rectas presentes no son concurrentes.

Para un mismo índice $i$, las coloraciones de punto
dan particiones de las rectas por $A_i$.
Los conjuntos que llevan un color dado fuera del punto forman una cadena.
Dos conjuntos incomparables producirían cambios opuestos entre los otros colores.
También las coloraciones de recta forman una cadena de particiones sobre $L_i$.
Si existen punto y recta del índice, identifique las rectas por $A_i$
con sus intersecciones con $L_i$.
Las dos cadenas juntas siguen anidadas por el mismo argumento sobre $L_i$.

## 4. Elección de tres puntos de colores constantes

Para cada color $i$ buscaremos un punto de ese color en todas las coloraciones.
Si está $A_i$, ya sirve.
En otro caso sean $j,k$ los otros colores.

Si están $L_j$ y $L_k$, elija su intersección.
Tiene color $i$ en las coloraciones de esas rectas y está fuera de $L_i$
si esta existe.
En una coloración de punto $A_j$, todo $L_k$ salvo $A_j$ tiene color $i$.
La intersección no es $A_j$, pues $A_j$ no pertenece a $L_j$.
Se razona igual con $A_k$.

Si entre esas dos rectas solo está $L_j$, considere la cadena del índice $j$
sobre $L_j$, incluidas las coloraciones de punto $A_j$ si existen.
Los conjuntos del color $i$ están anidados y son no vacíos.
Tome un punto del menor.
Si está $L_i$, su intersección con $L_j$ siempre tiene color $k$
en las coloraciones de $L_j$.
Por tanto el punto tomado es exterior a $L_i$.
Si está $A_k$, todo $L_j$ salvo $A_k$ tiene color $i$
en sus coloraciones y el punto tomado no es $A_k$.
Esto cubre todas las posibilidades.
Si la única recta es $L_k$ entre las dos, se intercambian los índices.

Si no está ninguna de $L_j,L_k$, solo quedan coloraciones de los puntos
$A_j,A_k$ y de la recta $L_i$.
Para cada punto que esté, elija una recta incidente que dé siempre
color $i$ fuera del punto, usando la cadena de ese índice.
Si están ambos puntos, las dos rectas elegidas evitan al otro punto
y se intersectan fuera de $A_jA_k$.
Su intersección sirve, pues $L_i$, si existe, es $A_jA_k$.
Con un solo punto, por ejemplo $A_j$, la recta elegida es distinta de $L_i$
si esta existe. En efecto, por el §3 las coloraciones de ese punto
dan color $k$ en $L_i$ fuera de $A_j$.
Sirve cualquier otro punto de la recta elegida.
Sin puntos, basta elegir fuera de $L_i$.

Llame $A_i$ también a los puntos así elegidos para los índices faltantes.
Los tres puntos son distintos y no colineales, ya que la familia no es vacía.
Toda recta ya presente de índice $i$ es $A_jA_k$.
Sobre cada $A_jA_k$, los conjuntos de color $j$ de la cadena correspondiente
contienen $A_j$ y excluyen $A_k$.
Cualquier cadena así se extiende a la de los prefijos de un orden,
ordenando sucesivamente las diferencias.
La construcción del §1 contiene entonces a la familia original.

## 5. Verificación de las familias construidas

Cada coloración usa tres colores y evita tres colores sobre una recta.
Para el mismo índice, dos coloraciones de punto o dos de recta
dan a lo sumo una dirección de cambio, por la cadena.
Al comparar una de punto con una de recta, en ese orden,
sobre la recta se da a lo sumo una dirección entre los otros colores.
Fuera de ella todos los cambios llegan al índice común.
No hay ciclo.

Entre las coloraciones de los puntos $A_i,A_j$, en ese orden,
los puntos distintos de ambos solo pueden cambiar
de $j$ a $i$, de $j$ a $k$ o de $k$ a $i$.
Entre las de las rectas $L_i,L_j$,
la intersección conserva el color $k$.
Los demás cambios van de $i$ a $j$, de $i$ a $k$ o de $k$ a $j$.
Finalmente, de una coloración de punto $A_i$ a una de recta $L_j$
con $i\ne j$, sobre $L_j$ solo se puede pasar de $k$ a $i$,
y fuera de $L_j$ solo de $k$ a $j$.
Estas direcciones no tienen ciclos.

Se obtienen todos los tamaños ordenados del §2, luego $6(q-1)$ coloraciones.
Una familia vacía también puede extenderse a una de estas familias.
Las clases unitarias recuperan el triángulo con sus nombres.
Para cada índice se recupera la cadena completa de los conjuntos
sobre la recta opuesta, y con ella su orden.
Hay $q^2+q+1$ opciones para el primer punto, $q^2+q$ para el segundo
y $q^2$ para el tercero.
Los tres órdenes son independientes.
Esto prueba (1) y termina la clasificación. $\square$

## 6. Controles

El [programa](triangulos_en_planos.py) usa coordenadas afines y puntos al infinito
para planos sobre cuerpos de orden primo.
En órdenes dos y tres recorre todas las funciones de los puntos en tres colores.
Retiene las sobreyectivas que evitan tres colores en cada recta
y forma el grafo de compatibilidad sin presuponer las dos formas del §2.
Para cada familia maximal recupera el triángulo, reconstruye los tres órdenes
y verifica la igualdad con la familia construida desde esos datos.

El [registro](triangulos_en_planos.log) da 126 vértices y 168 familias
de cardinal seis en orden dos.
En orden tres hay 780 vértices y 11 232 familias de cardinal doce.
No aparecieron familias maximales de otros tamaños.
En órdenes cinco y siete se ensayaron además 40 construcciones por orden.
Los controles no intervienen en la prueba.

~~~sh
python3 -B triangulos_en_planos.py | diff - triangulos_en_planos.log
~~~
