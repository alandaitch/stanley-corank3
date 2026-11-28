# Restaurar clases con secantes exteriores no ordinarias

Usamos anchuras positivas para las cajas de monomios.
Las anchuras $X,Y,Z$ significan exponentes menores que cada coordenada.
Con peso total $N$, cada caja maximal de un certificado puro satisface $X+Y+Z=N$.

## Un centro arbitrario y fondo común

Sea $p$ una clase de peso arbitrario $a$. Los demás puntos tienen peso uno.
Fijemos un certificado puro inicial con $Z≤B$ para todas sus cajas maximales.
Llamemos $W$ al número de puntos actuales diferentes de $p$.

Incorporemos un punto $q$ cuyo rayo por $p$ ya tiene $g$ puntos exteriores.
Las otras rectas por $q$ dividen los $W-g$ puntos restantes en grupos.
Sea $b(q)$ la suma de tamaños de los grupos de tres o más puntos previos.
Basta la desigualdad
$$g+b(q)≤W-B.$$

**Prueba.** Coloquemos primero todos los grupos con uno o dos puntos.
Después, los de tres o más. El grupo del rayo por $p$ va último.
Su peso es $a+g$. Sea $D=W-g-b(q)$ la masa del primer tramo.
Una caja anterior pide un corte interior en $[Z,W+a-X]$.
Su longitud encierra como mínimo dos enteros porque $Y≥1$.
También $Z≤B≤D$.
En el primer tramo nunca faltan dos valores consecutivos.
Su frontera $D$ es interior porque el grupo final tiene masa positiva.
Entonces algún corte interior de ese tramo pertenece a la ventana.
En efecto, si $Z=D$ se usa $D$.
Cuando $Z<D$, basta alguno entre $Z,Z+1$.

El certificado anterior queda contenido en la nueva escalera al proyectar.
Una copia de la escalera debajo y el certificado antiguo trasladado en $y$ realizan la inserción.
Cada nueva caja tiene anchuras $(W+a-c,1,c)$ para algún corte $c$.
El máximo $c$ es $W-g$.
La caja anterior mantiene sus anchuras proyectadas. Queda por tanto $Z≤W-g$.
La identidad ponderada de eliminación y contracción da el polinomio. [Demostración del pegado](../raiz/MARCAS.md)
Si la restricción terminal sólo tiene rango dos, se utiliza su prisma para empezar.

**Iteración.** En el primer paso usamos la cota inicial.
Después de agregar $q$, el siguiente rayo puede tener tamaño $g'$ y coste $b(q')$.
La condición se transforma exactamente en
$$g'+b(q')≤g+1.$$
Todas las cantidades se calculan en la restricción anterior a incorporar ese punto.
Un grupo vacío no requiere espacio.

**Corolario.** Para un centro arbitrario, basta construir el tablero de la unión de las exteriores de tamaño cuatro o mayor.
Esto significa restringir la geometría a esa unión junto con $p$.
Entre los puntos conservados pueden quedar triples adicionales.
El tablero de ese núcleo debe pasar su propio criterio.

En efecto, los puntos retirados sólo intervienen en exteriores de hasta tres.
Al restaurarlos, todos sus costes $b(q)$ son cero.
El tablero inicial da $B=W-r$, con $r$ el mayor tamaño inicial de rayo.
Completemos los rayos por tamaño inicial decreciente, visitando cada uno hasta terminarlo.
En cada transición se cumple $g'≤g+1$.
Si la unión inicial es vacía, usemos dos puntos de rayos distintos.
El certificado inicial es la caja $(a,1,1)$, con $B=1$.
Si la unión es colineal, los rayos de $p$ allí son individuales.
Su prisma admite $B=W-1$ y sirve igualmente.

El [tablero de rayos](../raiz/TABLERO_DE_RAYOS.md) produce inicialmente cajas $(a+X,Y,Z)$.
Las nuevas también tienen esa forma, con los tres parámetros independientes de $a$.
Por la dilatación por regiones de ese informe, cualquier peso común exterior es admisible.

## Un criterio para agregar pesos diferentes

Consideremos ahora grupos ponderados de masa total $W$ fuera de $p$.
La masa insertada será $w$, sin relación exigida con $a$.
Supongamos $Y≥u$ y $Z≤B$ en las cajas iniciales.
La ventana contiene ahora los $u+1$ enteros desde $Z$ hasta $Z+u$.
Ordenemos primero los grupos exteriores de masa hasta $u+1$.
La suma de sus masas debe alcanzar $B$.
Siguen los restantes grupos exteriores y finalmente el rayo de masa $a+g$.
Ningún intervalo interno del primer tramo puede omitir $u+1$ enteros consecutivos.
Así la misma prueba permite apilar $w$ copias de la nueva escalera.
Las cajas nuevas tienen $Y=w$ y las trasladadas aumentan su anchura anterior en $w$.
Por tanto los parámetros actualizados son $u'=w$ y $B'=W-g$.

En particular, para el paso siguiente basta
$$g'+\sum_{M:\,w(M)>w+1}w(M)≤g+w.$$
La suma recorre grupos exteriores de la nueva contracción.
Este criterio permite comprobar un orden entero usando únicamente pesos e incidencias.

## Pesos libres en las rectas que tienen a lo sumo una pareja pesada

Sin centro distinguido, supongamos que cada recta que encuentra clases de peso mayor que uno
contiene hasta tres clases, y que cada una de esas triples contiene alguna clase unitaria.
Las rectas que contienen sólo unidades pueden tener cualquier longitud.
Entonces todas las clases de peso mayor que uno admiten multiplicidades independientes, incluyendo repeticiones.

Primero construimos el ideal del núcleo unitario mediante el teorema del dual simple.
Luego insertamos las demás clases por peso creciente, desempatando arbitrariamente.
Si el núcleo todavía tiene rango inferior a tres, avancemos hasta conseguirlo.
En la primera etapa de rango tres, la clase acaba de elevar el rango de dos a tres.
Tomamos como semilla el prisma de la escalera sobre la recta anterior.
Su eje $y$ tiene exactamente la anchura de esa clase.
Esto incluye un núcleo unitario vacío.
Si el núcleo ya tenía rango tres, inicialmente sus anchuras $Y$ son al menos uno.

Sea $u$ la masa anterior, o uno al salir del núcleo unitario.
Las cajas actuales cumplen $Y≥u$.
Al contraer el siguiente punto, cada grupo individual pesa hasta $u$.
Si el grupo tiene dos clases, al menos una es unitaria.
En efecto, el punto que insertamos es pesado y la recta está limitada a tres clases.
El grupo completo pesa entonces hasta $u+1$.
Ordenemos arbitrariamente dichos grupos.
Para cada caja previa se requiere un corte en $[Z,N-X]$, donde $N$ es la masa anterior.
Esa ventana tiene $Y+1≥u+1$ enteros entre $1$ y $N-1$.
Como los grupos miden hasta $u+1$, siempre contiene un corte propio.
Apilamos usando ese plano y continuamos con la nueva masa mínima en $y$.
Así se obtiene el ideal puro final. $\square$

El [control](restaurar_secantes.py) comparó 160 geometrías con todos sus coeficientes.
Restauró 1.827 triples y contó 1.805.953 monomios. [Registro](restaurar_secantes.log)
Sesenta de los 80 ensayos sin centro distinguido incluyeron masas pesadas repetidas.
El [control independiente](../local/rev_restaurar_secantes.py) reconstruyó otras 70 geometrías.
Comprobó 22.454 proyecciones y 649.960 monomios. [Registro independiente](../local/rev_restaurar_secantes.log)
