# Prolongar una recta exterior máxima con puntos privados

Fijemos un centro distinguido y demos peso uno a los otros puntos.
Usamos los [certificados por cadenas](../raiz/TABLERO_DE_RAYOS.md) del tablero de rayos.
Sea $L$ una exterior de longitud máxima $K$.

**Proposición.** Supongamos que D″ termina en el espacio inicial.
Prolonguemos $L$ con cualquier cantidad de puntos.
Cada punto nuevo inicia un rayo o extiende uno menor al segundo mayor.
El rayo extendido debe evitar previamente $L$.
Cada otra recta exterior nueva es ordinaria.
Entonces el espacio extendido admite un certificado por cadenas para cualquier peso central.

**Prueba.** Escribimos $r$ para el mayor rayo, $W$ para la masa exterior y $k=W-r$.
Cada inserción mantiene los dos tamaños mayores y aumenta $k$ en uno.
Al iniciar un rayo, todos los huecos quedan intactos.
Al extender un rayo menor de tamaño $g$, sumamos uno a $z_1,\ldots,z_g$.
Todos esos huecos anteriores son positivos porque $g<r_2$.
Sea $F(s)$ la cantidad de filas que miden al menos $s$.
El tablero nuevo cumple $F'(s)=F(s)+1$ para $1\le s\le k$, salvo ciertas excepciones.
Éstas ocurren en $s=z_u+1$ para algún hueco desplazado.
Allí $F'(s)=F(s)=F(s-1)$, por faltar la antigua fila $z_u$.
Además $F'(k+1)=r$.

Cada cadena ocupa una fila por etiqueta, duplicando la ocupación de su primera etiqueta.
La existencia de filas equivale a las desigualdades acumuladas para todos los umbrales.
En efecto, emparejemos las solicitudes decrecientes con las filas más largas disponibles.

Primero supongamos $K\ge3$. Las demandas son positivas en los niveles $1,\ldots,J=K-2$.
La primera cadena de D″ alcanza todos esos niveles, incluso si presenta salidas.
Sumamos uno a sus etiquetas y agregamos la etiqueta final uno.
Conservamos todas las otras cadenas.
La suma de cada nivel anterior aumenta uno. El nuevo nivel $J+1$ recibe uno.
Éstas son exactamente las demandas del nuevo espacio.
El orden estricto se conserva, salvo repeticiones permitidas del nuevo máximo.

Para $1\le s\le k$, el aumento de ocupación proviene del antiguo valor $s-1$.
En $s=1$ proviene solamente de la etiqueta agregada.
En un umbral excepcional, todas las antiguas etiquetas $s-1$ ya ocupaban filas suficientes.
También su duplicación estaba cubierta. Por tanto ese umbral admite cualquier incremento solicitado.
En adelante consideramos únicamente los demás umbrales.
Cada etiqueta antigua menor que $k$ era distinta dentro de esa cadena.
Por tanto el aumento nunca excede uno, salvo al cruzar la antigua primera etiqueta.
En $s=k+1$, sólo llegan antiguas etiquetas $k$, contando doble cuando corresponde.
Su ocupación anterior era como máximo $r$. El tablero nuevo admite todas ellas.

Sea $m$ la antigua primera etiqueta. Si $m=k$, ya controlamos todos los umbrales.
Si la primera ronda terminó todo, el umbral $m+1\le k$ estaba vacío.
El tablero viejo tenía allí al menos una fila, y el nuevo dispone de dos.
Si quedaron demandas, la primera etiqueta fue la oferta regular.
Por [la fórmula de apertura](RAYOS_CON_CONCURRENCIAS_DOBLES.md), $m=k$ salvo cuando $r=1$.
Con $r=1$ resulta $m=k-1$. La ronda utilizó la única fila de tamaño $k$.
Las rondas posteriores sólo pudieron usar valores menores que $k$.
Luego el umbral $m+1=k$ estaba vacío y el tablero nuevo contiene dos filas suficientes.
La cadena aumenta, manteniendo exactamente la situación usada en cada caso.
Por consiguiente podemos repetir la operación indefinidamente.

Si $K=2$, inicialmente todas las cadenas están vacías.
Tras la primera inserción basta una cadena unitaria $[1]$.
El nuevo tablero tiene dos filas o más, pues hay tres rayos incidentes con la triple.
En adelante aplicamos el argumento para una única cadena. $\square$

**Reducción por puntos exteriores a $L$.** Sea $U=W-K\ge1$.
Designemos dos rayos mayores y preservemos sus puntos.
Eliminemos puntos privados de $L$ en cualquier otro rayo mientras $|L|>2$.
Al reinsertarlos, inician un rayo o encuentran tamaño inferior al segundo mayor.
Cada punto retirado sólo participaba de $L$ como exterior larga.
Al reinsertarlo se cumple la proposición anterior, pues $L$ conserva longitud máxima.
Podemos detenernos cuando la siguiente eliminación haría perder esa maximalidad.
Si hay empate, otra exterior máxima contiene hasta un punto de $L$.
Entonces $K\le U+1$, y $W\le2U+1$.
Si no quedan candidatos, hasta dos puntos de $L$ ocupan los rayos designados.
Cada otro punto conservado en $L$ participa en otra exterior larga.
Tal exterior demanda una pareja distinta de los $U$ puntos externos.
Así $K\le 2+\binom U2$.
En consecuencia basta probar D″ hasta
$$W\le \max(2U+1,U+2+\binom U2).$$
Esta reducción es finita para cualquier $U$ fijado.
Para $U\le6$ queda dentro de la [enumeración hasta veinticuatro puntos](rev_tablero_22a24.log).
Si $U=0$, el centro es un coloop y basta el producto con la escalera de $L$.

El [control por incidencias](prolongar_maxima.py) reconstruye los polinomios de todas las prolongaciones.
Su [registro](prolongar_maxima.log) informa los tamaños probados.

**Control finito para $U\le10$.** El [segundo programa](casi_colineal.cpp) recorre inclusivamente
$25\le W\le\max(2U+1,2U+\binom U2,U+2)$, recinto todavía mayor.
Enumera los incrementos parciales de rayos respecto de tamaños unitarios.
Su suma vale $W-s\le U$, donde $s\ge K$ cuenta los rayos.
Elige una exterior principal y recorre todas las otras multiplicidades largas.
Cada recta secundaria consume $\binom{\ell-1}2$ parejas diferentes entre los $U$ restantes.
Al final están determinadas las rectas ordinarias mediante la igualdad global de parejas.
Se ejecuta D″ en todos los inventarios admisibles según las sombras necesarias.
El [registro](casi_colineal.log) contiene los cinco recuentos.

La [enumeración independiente](../geometry/rev_diez_fuera.cpp) partió de particiones marcadas de $U$.
Controló 44.060.139 tableros, incluyendo 1.899.997 con tercera ronda. [Registro](../geometry/rev_diez_fuera.log)

El [verificador independiente](../geometry/rev_diez_fuera.cpp) construyó 44.060.139 tableros.
[Registro para hasta diez puntos fuera de la recta](../geometry/rev_diez_fuera.log)
