# Cinco rectas sin concurrencias triples, con todos los pesos libres

**Teorema.** Sea $N$ un espacio lineal de rango tres.
Supongamos que tiene cinco rectas no ordinarias.
Ningún punto pertenece a tres de esas rectas.
Se admiten cualesquiera multiplicidades positivas en todos los puntos.
El vector $h$ del dual admite un ideal puro.

La cantidad de puntos en cada recta y fuera de ellas es libre.
Si hay menos de cinco rectas, vale [el resultado para cuatro](../hall/CUATRO_RECTAS.md).

## Elegir las dos rectas residuales

Inicialmente supongamos que cada pareja de rectas distinguidas se encuentra en un punto del suelo.
Sus diez intersecciones son distintas.
Para dos líneas $i,j$, escribamos $w_{ij}$ para el peso de su intersección.

Etiquetemos cinco líneas $A,B,S,T,U$ de modo que
$$w_{AT}\le\min(w_{AB},w_{BS}),\qquad w_{BU}\le\min(w_{AB},w_{AS}).$$
Tal etiquetado siempre existe.
Sólo importa el orden relativo de los diez pesos.
Se pueden romper arbitrariamente sus empates.
Agreguemos las aristas de $K_5$ en orden creciente.
Paremos inmediatamente antes de crear el primer par de aristas disjuntas.
Las aristas anteriores tienen un vértice común o forman un triángulo.
En efecto, dos aristas incidentes determinan un centro y dos hojas.
Una tercera que evita ese centro debe unir ambas hojas.
Ninguna otra arista distinta puede tocar las tres del triángulo.

En el caso de centro común, llamémoslo $T$.
La nueva arista $BU$ evita $T$ y es disjunta de alguna anterior, denotada $AT$.
Sea $S$ el vértice restante.
Las aristas $AB,AS,BS$ evitan $T$ y difieren de $BU$.
Por tanto son posteriores y alcanzan ambas masas requeridas.

En el otro caso, sea $BU$ la menor arista entre el triángulo y su exterior.
Llamemos $B$ a su extremo exterior y $S$ al exterior restante.
Sean $A,T$ los otros dos vértices del triángulo.
Entonces $AB,AS$ son aristas cruzadas y tienen peso al menos $w_{BU}$.
Toda arista cruzada y también $BS$ son posteriores al triángulo previo.
Así $AB,BS$ tienen peso al menos $w_{AT}$, como queríamos.

Como control independiente, cinco_lineas.cpp comprobó las cuatro comparaciones para los 3.628.800 órdenes posibles.

Las tres rectas $S,T,U$ forman los lados de un triángulo.
Sus vértices $X,Y,Z$ son $S\cap U,S\cap T,T\cap U$.
En particular $S=XY$, $T=YZ$, $U=ZX$.
La eliminación de esos vértices deja inicialmente sólo los puntos de $A\cup B$.
Los puntos privados de $S,T,U$ y los genéricos se reintroducirán después.
Escribamos $d=w_{AB}$ y $(a_V,b_V)=(w_{AV},w_{BV})$ por cada lado $V$.
Para la construcción los mismos símbolos designan los puntos cuando aparezcan dentro de grupos.
Denotemos por $X_0,Y_0$ las sumas de los pesos propios de $A,B$, excluido $d$.
El peso del núcleo vale $W=X_0+Y_0+d$.

## Ordenar las paredes

Usamos [la rejilla de dos rectas](../raiz/REJILLA_DOS_RECTAS.md).
Los puntos propios de $A$ se ordenan con $a_S$ primero y $a_T$ último.
Los puntos propios de $B$ se ordenan con $b_S$ primero y $b_U$ último.
Para sumas parciales $x_i,y_j$, sus cajas tienen anchuras
$$(x_i,y_j,W-x_i-y_j).$$
La rejilla realiza el polinomio del núcleo.
Sus coordenadas corresponden, en orden, a los centros $X,Y,Z$.

La pared del centro $Y$ mide los cortes en $X$.
Pongamos primero la pareja del lado $S$ y última la del lado $T$.
Tras la primera pareja coloquemos individualmente todos los puntos propios de $A$, salvo $a_S,a_T$.
Siguen el orden de la rejilla.
Antes del último grupo caben los restantes puntos en cualquier orden.
Para cada $x_i<X_0$ hay un corte $x_i+b_S$.
Para $x_i=X_0$ sirve el último de aquéllos, $X_0-a_T+b_S$.
En efecto, $a_T\le b_S$.
Todos quedan en las ventanas $[x_i,x_i+b_S]$.
Como $y_j\ge b_S$, las cajas proyectadas caben en esa escalera.

Análogamente, la pared del centro $X$ mide los cortes en $Y$.
Pongamos primero la pareja del lado $S$ y última la del lado $U$.
Después del comienzo coloquemos los puntos propios de $B$ salvo $b_S,b_U$.
Toda ventana $[y_j,y_j+a_S]$ queda alcanzada, usando $b_U\le a_S$.
Así cabe la proyección sobre $YZ$.

En la pared del centro $Z$ medimos los cortes en $X$.
Pongamos primero la pareja del lado $U$ y última la del lado $T$.
Para la proyección horizontal basta un corte en $[X_0,X_0+d]$.
Incluyamos en su prefijo ambos puntos del grupo $U$ y todos los restantes de $A$ salvo $a_T$.
Esto da la suma $X_0-a_T+b_U$.
Si resulta menor que $X_0$, incluyamos también el punto $d$.
Como $|a_T-b_U|\le d$, el corte requerido siempre existe.
Es propio porque la pareja de $T$ queda al final.

Cada pared empieza y termina con los grupos correctos de los lados.
Por tanto se cumplen exactamente los pesos extremos requeridos por [el pegado cúbico](../raiz/PAREDES_PONDERADAS.md).
Las tres proyecciones del núcleo verificadas realizan un ideal puro para los vértices y $A\cup B$.

## Agregar las clases restantes

Escribamos los índices de centros en orden cíclico.
Por cada $i$, llamemos $j$ al siguiente y $r$ al tercero.
Asignemos el eje $i$ para extender el lado $ij$.
Sean $a_i,a_j,a_r$ las masas de los tres centros.
Denotemos por $g_{ij}$ la masa de núcleo ya situada sobre ese lado.

Orientemos la pared $E_i$ para medir prefijos en $r$.
Su último grupo es el de $ij$, de peso $g_{ij}$.
En la contracción por un nuevo punto principal del lado $ij$, ordenemos así las partes.
Coloquemos primero $r$.
Tras él, refinemos en individuales los grupos de $E_i$ excepto el último.
Coloquemos último el lado $ij$ completo, incluyendo ambos centros.
Llamemos $F_i$ a la nueva escalera.
Su primer corte vale $a_r$, y el último vale $a_r+W-g_{ij}$.

Comprobemos la proyección del ideal cúbico en las coordenadas $r,j$.
Si la coordenada $r$ es baja, el primer corte cubre toda la altura restante.
Si $j$ es baja, la máxima anchura en $r$ es $a_r+W-g_{ij}$.
En efecto, esa cota vale en $E_j$ por el grupo extremo.
Vale también en el intervalo correspondiente a la contracción por $i,j$.
Así sirve el último corte de $F_i$.
Si ambas coordenadas son altas, la proyección cabe en $E_i$ trasladada.
Esto usa la inclusión ya probada del núcleo y la definición del cubo.
Cada antiguo corte $c$ de $E_i$ reaparece como $a_r+c$ en $F_i$.
Su anchura en $j$ cubre la traslación $a_j$ y agrega $a_i$ de margen.
Concluimos que las tres inclusiones necesarias para extender los lados son simultáneas.

El [lema de extensiones principales](../raiz/EXTENDER_TRES_RECTAS.md) agrega todos sus puntos privados.
Cada uno carece de otra incidencia no ordinaria entre los puntos previos.
Para los genéricos refinamos una de las tres paredes en grupos individuales.
Entonces la misma proyección sigue incluida, y podemos apilar su peso.
Los siguientes genéricos se agregan utilizando esa misma pared refinada y ampliada.

Si faltaba alguna intersección, agreguemos provisionalmente un punto formal en esa pareja de rectas.
Completamos las demás parejas por rectas ordinarias.
Como no hay concurrencias triples originales, no aparecen conflictos de parejas.
La construcción precedente sirve para los pesos verdaderos multiplicados por $t$ y los formales de peso uno.
Después de tomar una subsucesión, las elecciones finitas de órdenes, grupos y cortes permanecen fijas.
Todas las anchuras son entonces funciones lineales enteras de los pesos, con coeficientes independientes de $t$.
Al dividirlas por $t$ y tomar límite obtenemos las mismas cajas con pesos formales cero.
Descartemos las cajas con algún lado nulo.
Las demás conservan el grado común de sus esquinas.
La especialización del numerador ponderado, demostrada en EXTENDER_TRES_RECTAS.md, da el polinomio correcto.
El soporte verdadero sigue teniendo rango tres. $\square$

**Controles.** cinco_lineas_real.py genera cinco rectas racionales sin concurrencia triple.
Descarta cruces incidentales mediante determinantes exactos.
Construye las paredes, el cubo y las extensiones finales.
En 30 incidencias verificó todos los coeficientes y la pureza de 281.405 monomios.
