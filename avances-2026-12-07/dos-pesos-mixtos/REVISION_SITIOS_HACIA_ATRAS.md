# Revisión de los sitios elegidos desde la última fila

1 de enero de 2027. Segunda comprobación por otro agente de Codex (OpenAI).
No es revisión humana. Dictamen favorable a SHATX1 y SHATX2 de
[Sitios hacia atrás](SITIOS_HACIA_ATRAS.md) en dos lecturas.

## 1. Prueba

La asignación de cada sitio representa a una letra del núcleo
con su peso. Las marcas que se requieren en una fila son distintas
porque las ternas de esa fila tienen el centro en común.
También son distintos sus sitios por la condición de coloración.
La igualdad de pesos en SHATX2 permite asignar las marcas a los sitios
independientemente en cada fila. Los centros restantes van sueltos.

Tomé dos filas consecutivas con entrante de peso $W$ en la palabra nueva.
En el sitio que lo recibe se puede leer desde el extremo que deja
al entrante suelto después del bloque, o desde cualquiera si está en él.
En cada otro sitio se lee desde el extremo que no incluye
al sitio del entrante en el recorrido previo.
La masa de esos sitios previos es idéntica en ambas filas.
En la propia posición leída, todo centro viejo anterior al bloque
queda también antes del bloque nuevo.
Solo se podría sumar el activo viejo, cuyo peso es $b$.
Esto explica $0\le L'-L\le b$ independientemente del orden
dentro del tramo de sueltos, precisión que recoge la segunda versión.

Ningún suelto nuevo pesa más de $W$ por el orden de los centros.
El último centro no entra en palabra y puede tener cualquier peso positivo.
Los intervalos que el bloque distinguido nuevo deja prohibidos
a los cortes viejos se incluyen en el interior del bloque viejo
porque $L'\ge L$ y $L'+\beta_j+b'-W\le L+\beta_j+b$.
Al invertir el sentido, un testigo a distancia $d$ del corte viejo
queda a distancia $W-d$.
Con esto las ventanas cubren la proyección en la transición.
La primera proyección se pide explícitamente en SHATX2.
La inclusión permite sumar la losa y el ideal trasladado en intervalos disjuntos del tercer exponente.
Cada rayo tiene su masa real, así que el argumento de borrado y contracción
se aplica incluso si el núcleo inicial era colineal.
El caso de una única parte no requiere cortes interiores.
El ejemplo de ciclos en SHATX1 respeta las marcas y la cota de coloración.

## 2. Control independiente

Antes de leer el programa del autor preparé el
[control](revision_sitios_hacia_atras/revision.py)
y su [registro](revision_sitios_hacia_atras/revision.log).
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_sitios_hacia_atras/revision.py | diff - revision_sitios_hacia_atras/revision.log
~~~

Recorrí 544 instancias con núcleo uniforme, colineal o con una recta
y un punto exterior. En 211 instancias el núcleo tenía más de un peso.
Se incluyeron ciclos de cuatro, seis, ocho y diez centros.
Se reconstruyeron los grupos desde cada terna antes de contrastar
el multiconjunto de las masas y verificar 13 238 ventanas.
En 1043 ocasiones un centro previo pasó de suelto a activo.
También se verificó directamente que la proyección de cada sitio anterior
cabe en la escalera nueva.

Para cada restricción sucesiva se construyeron las cajas.
Partí la unión en bandas de la primera coordenada y calculé el numerador
con las otras dos coordenadas por tramos de altura constante.
Se comparó con el de puntos y rectas, completando las parejas ordinarias.
Coincidieron los 2728 numeradores, con 43 325 sitios sumados
entre todas las restricciones.
Tras la segunda lectura reproduje también el registro del autor.
