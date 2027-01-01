# Revisión del descenso por fracciones

26 de diciembre de 2026. Codex (OpenAI), revisión independiente por IA.

No hay prueba general. Ningún humano revisó este texto.

## 1. Comprobación por capas

La prueba de [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md) puede formularse directamente para coordenadas reales positivas.
Sea $U$ el numerador con signo constante positivo, es decir, en el caso entero la serie de los divisores multiplicada por $(1-t)^3$.
Para sitios de coordenadas reales se usa la misma inclusión y exclusión de cajas, con suma común $n$ y sitios distintos.
Todas las potencias se tratan como símbolos con exponentes reales y soporte finito.

Sea $G$ un subgrupo aditivo de los reales que contiene $n$ y las alturas de todos los sitios en el eje elegido, que llamaremos $z$.
En cada intervalo de alturas consecutivas $[a,b)$, incluido el cero inicial, están activas las proyecciones de los sitios de altura al menos $b$.
Sean $(x_i,y_i)$, con $1\le i\le s$, las proyecciones maximales por comparación coordenada a coordenada, en orden de $x$ creciente.
Los $y$ decrecen estrictamente.
Ponga $x_0=y_{s+1}=0$.
Los rectángulos de anchuras consecutivas y alturas $y_i$ dan a la capa la contribución
$$
 (t^a-t^b)\sum_{i=1}^s(t^{x_{i-1}}-t^{x_i})(1-t^{y_i})
 =
 (t^a-t^b)\left(1+\sum_{i=1}^s t^{x_i+y_i}
                  -\sum_{i=1}^{s+1}t^{x_{i-1}+y_i}\right).
$$
Esta descomposición aditiva sigue de la identidad $1-t^v=(1-t^u)+(t^u-t^v)$ para $0\le u\le v$ en cada eje.
Equivale a inclusión y exclusión al partir todas las cajas por las mismas coordenadas.

Toda esquina cumple $x_i+y_i\in G$, porque es la proyección de un sitio.
Cada hueco $g_i=x_{i-1}+y_i$ aporta los términos $-t^{a+g_i}+t^{b+g_i}$.
Ambos exponentes están en la misma clase módulo $G$.
Fuera de $G$ no hay otras contribuciones.

Por tanto, si hay huecos fuera de $G$, el menor comienzo de esos huecos tiene coeficiente negativo y el mayor final tiene coeficiente positivo.
Ambas conclusiones valen por separado en cada clase distinta de $G$.
Ninguno de estos exponentes es $n$.
Basta conocer que $G$ contiene el soporte de un solo signo de $U$ para excluir todos los huecos fuera de $G$.

En tal caso $x_i-x_{i-1}=(x_i+y_i)-g_i$ pertenece a $G$.
Así todas las esquinas de la capa están en $G^2$.
Todo sitio de altura $b$ aparece como esquina en la capa que termina en $b$.
En efecto, un sitio distinto activo que lo dominara en proyección lo dominaría en tres dimensiones, imposible por la suma común.
La prueba admite coincidencias de alturas y no necesita separarlas por perturbación.

## 2. Conteo por clase y cotas de altura

Conserve la única hipótesis de que $n$ y las alturas están en $G$.
Denote por $u_r$ el coeficiente de exponente $r$ en $U$.
Fije una clase $R$ distinta de $G$ en el cociente por $G$.
Para cada hueco de la clase dibuje el intervalo $[a+g_i,b+g_i)$.
Para cualquier $q$ se tiene
$$
 \sum_{r\in R,\ r\le q}u_r
   =-\#\{\text{intervalos de la clase que contienen }q\}.
$$
En particular el total de coeficientes en la clase es cero y se cumple
$$
 V_R=\sum_{r\in R}r u_r
    =\sum_{\text{huecos de la clase}}(b-a).
$$
Si hay algún hueco, $V_R$ es estrictamente positivo.

Sea $\delta$ la menor diferencia positiva entre alturas consecutivas, incluido el cero.
Liste en orden creciente los exponentes de coeficiente negativo de la clase con sus multiplicidades absolutas como $A_1,\ldots,A_l$.
Liste los positivos como $B_1,\ldots,B_l$.
Entonces $B_i\ge A_i+\delta$ para todo $i$.
En efecto, enlace los finales con los comienzos de intervalos de idéntico exponente mientras sea posible.
Se obtienen caminos de longitud positiva, pues cada intervalo avanza estrictamente.
Los comienzos no emparejados son los $A_i$, los finales son los $B_i$ y cada camino avanza al menos $\delta$.
Los primeros $i$ finales exigen al menos $i$ comienzos menores o iguales que $B_i-\delta$.

Para el numerador matroidal esto compara en cada clase no nula de pesos las masas de rectas y las copias de los pesos de puntos, estas últimas con multiplicidad $f_p-1$.
Se eliminan las coincidencias antes de ordenar las listas.
Los exponentes del numerador son los complementos en $n$.
Por tanto en la clase de pesos opuesta a $R$ las masas residuales de rectas y los pesos residuales de puntos son equinumerosos.
Ambas listas en orden creciente satisfacen que cada masa de recta supera al peso de punto correspondiente en al menos $\delta$.

Hay otra cota conjunta.
Sea $V$ la suma de los $V_R$ sobre las clases no nulas con soporte.
En cada capa mire la lista de clases de las abscisas, prolongada por cero al principio y al final.
Un hueco está fuera de $G$ exactamente cuando cambia la clase entre sus abscisas consecutivas, pues $g_i\equiv x_{i-1}-x_i$ y el último hueco vale $x_s$.
Si la lista visita $c>0$ clases no nulas distintas, necesita al menos $c+1$ cambios.
Esa capa aporta al menos $(c+1)(b-a)$ a $V$.
En particular si hay alguna coordenada fuera de $G$ entonces $V\ge2\delta$.
Si $V=2\delta$, solo una capa presenta un cambio de clase.
Su espesor es $\delta$ y las abscisas de clase no nula forman un único bloque de la misma clase.

## 3. Consecuencias para duraciones

Si en un eje todas las duraciones de una cámara pertenecen a $G$, también pertenecen a $G$ las coordenadas de ese eje.
Basta aplicar las cadenas hasta cero de [Isometría de las masas](ISOMETRIA_MASAS.md), §3, con las duraciones de la cámara incluso en su clausura.
Si $G$ contiene $n$ y el soporte de cualquiera de los dos signos del numerador, el §1 recupera todas las coordenadas y por diferencia todas las duraciones.
En particular una anomalía de integridad requiere al menos una duración no entera en cada eje.
En ese contexto dos duraciones no enteras en total son imposibles.

La conclusión no permite omitir el control de un eje.
En el ejemplo de [Descenso cíclico](DESCENSO_CICLICO.md), §5, el numerador solo usa exponentes pares.
Los siete sitios de suma doce presentan coordenadas impares en los tres ejes.

## 4. Balance en la geometría

La parte de incidencia admite una comprobación en cualquier grupo abeliano.
Dé a los puntos etiquetas cuya suma sea cero.
La etiqueta de una recta es la suma de las de sus puntos.
Para cada etiqueta no nula se pide que haya tantas rectas de esa etiqueta como copias de puntos de ella, tomando $f_p-1$ copias de $p$.
En el caso de las alturas, lea las etiquetas en el cociente por $G$.
El balance resulta del §2 porque el numerador usa los exponentes complementarios en $n$.

Sea $S$ el conjunto de puntos con etiqueta no nula, y sea $s=|S|$.
Al restar del número de incidencias de $S$ el número de rectas de etiqueta no nula se obtiene
$$
 s=\sum_{L:L\cap S\ne\varnothing}(|L\cap S|-1)
  +\#\{L:L\cap S\ne\varnothing,\ \text{etiqueta de }L=0\}.
$$
Si $S$ tiene rango tres, el primer sumando es al menos $2s-3$.
Una base da tres y cada punto adicional aumenta esa suma en la cantidad de rectas suyas que ya tenían algún punto, al menos dos porque la base no es colineal.
Se necesita $s=3$.
Al eliminar las rectas con un solo punto en $S$ se obtiene que las etiquetas de esos tres puntos forman el mismo multiconjunto que sus opuestas.
En efecto, los tres pares tienen por etiquetas las opuestas de los puntos complementarios.
Si aparecen dos puntos con etiquetas opuestas, la tercera sería cero.
Por consiguiente las tres etiquetas son de orden dos y distintas.
Forman con el cero un grupo de cuatro elementos de exponente dos, posibilidad excluida para un grupo sin torsión o para etiquetas contenidas en un subgrupo cíclico.
En particular las imágenes de pesos enteros están en el subgrupo generado por la imagen del uno.

Si $S$ está contenido en una recta $L$ y no es vacío, su tamaño es al menos dos porque las etiquetas suman cero.
La recta $L$ es de etiqueta cero y por cada $p\in S$ las otras $f_p-1$ rectas suyas llevan su etiqueta, lo que da el balance.
En el caso de los pesos, ponga $W$ igual a la masa exterior a $L$.
Cada clase no nula $R$ de exponentes satisface
$$
                V_R=W\,\#\{p\in S:-a_p\in R\}.
$$
En efecto, en las rectas por $p$ distintas de $L$, las masas al quitar $p$ suman $W$ por la partición de los puntos exteriores.
Las cancelaciones de igual exponente no alteran esta cuenta.
En consecuencia las capas que tienen alguna esquina de abscisa fuera de $G$ suman espesor a lo sumo $sW/2$ por el §2.

## 5. Rango y caso de igualdad

Sea $m$ la cantidad de puntos de una geometría simple de rango tres, $K$ la mayor cantidad de puntos de una recta, $d$ la cantidad de alturas distintas y $h$ la cantidad de sitios.
Use la descomposición de [Secciones impuras](SECCIONES_IMPURAS.md), §4, sin suponer la unicidad de la representación de $n$.
Aquí se recorren los caminos de la nota en el sentido opuesto, de menor a mayor masa.
Las matrices $U,V$ de este apartado corresponden a $A,C$ de la nota.
En las igualdades de símbolos de masas, enlace las fuentes $B$ y las $f_p-1$ copias de $a_p$ con los destinos $w_L$ y las duraciones.
Para cada hueco de una fila $j$ se puede subir de su masa a esa masa aumentada en $b_j$.
Los pasos avanzan estrictamente, de modo que al emparejar símbolos iguales se obtienen caminos entre fuentes y destinos incluso cuando el camino no usa pasos.
Ninguno visita más de $h+1$ pasos de una misma fila, pues esa fila tiene a lo sumo $h$ esquinas.

De ahí se obtiene el sistema $Ua=V(B,b_1,\ldots,b_d)^\top$ de la nota con la fila de la suma incluida.
Las entradas de $U$ tienen módulo a lo sumo uno y las de $V$ a lo sumo $h+1$.
En efecto, trasladar una duración al otro lado resta a lo sumo una unidad en cada posición.
En el cociente del espacio racional de puntos por las filas de $U$, cada camino identifica las clases de sus extremos, tomando como clase cero la de $B$ y la de las duraciones.
La fila de la suma hace cero la suma de las clases de puntos.
Se aplica el §4 en un espacio sin torsión.
Si hay puntos de clase no nula, las filas de $U$ generan al menos todos los vectores de puntos de clase cero y el de la suma total, lo cual da rango al menos $m-K+1$.
Si no los hay, el rango es $m$.

Suponga $d\le m-K$ y que los pesos no satisfacen ninguna relación entera no trivial de coeficientes de módulo a lo sumo $m!(h+1)^m$.
Cada dependencia de filas de $V$ se conserva en las filas correspondientes de $U$.
En efecto, elija una base de $l$ filas en $V$ y $l$ columnas sobre las cuales forman una matriz invertible.
Cada fila restante produce una dependencia con esas filas, de coeficientes enteros acotados por $l!(h+1)^l$ por cofactores.
Al aplicarla a $U$ se obtiene una fila entera de norma máxima a lo sumo $(l+1)!(h+1)^l$ que se anula en $a$.
Aquí $l\le d+1\le m-1$.
Por tanto esa fila es cero.
Las dependencias construidas generan todas.
Resulta $m-K+1\le\operatorname{rango}U\le\operatorname{rango}V\le d+1$.
Esto fuerza la igualdad $d=m-K$.

En esa igualdad se identifica el espacio de filas de $U$ con las formas en $B,b_1,\ldots,b_d$.
El conjunto de puntos de clase no nula es exactamente una recta $L$ de tamaño $K$, y en el cociente su única relación independiente es la suma cero.
Así las clases individuales en $L$ son distintas incluso para $K=2$.
Cada recta por un único $p\in L$ y puntos exteriores recibe una copia de $a_p$.
La masa que queda en ella al quitar $p$ es una combinación entera no negativa de los espesores.
Al fijar $p$ y sumar, la masa exterior $W$ no depende de $B$ como forma.
Por tanto $w_L=n-W$ tiene coeficiente uno en $B$.

Sea $H$ el conjunto de puntos exteriores cuyas formas tienen coeficiente de $B$ no nulo.
El número de fuentes de ese tipo, contando $B$, es $1+\sum_{x\in H}(f_x-1)$.
Cada destino de ese tipo es $L$ o una recta disjunta de $L$ que toca $H$.
Hay a lo sumo $1+\sum_{x\in H}(f_x-K)$, porque por cada exterior pasan $K$ rectas distintas que tocan $L$.
Los caminos conservan el coeficiente de $B$, luego $H$ es vacío.
Así $B$ termina en $L$.
El mismo conteo, sin sumar uno a ningún lado, prueba que todas las formas exteriores tienen coeficientes enteros en los espesores.
Se toma para $H$ el conjunto de formas que no son enteras y se observa que todos los destinos de rayos, las duraciones y $L$ son enteros.

Fije una columna de la matriz de las formas exteriores en los espesores.
Sea $q$ su suma.
Como $B$ termina en $L$ y $w_L=B+\sum_j b_j-W$, se tiene $q\le1$.
Si la entrada mínima es $-u<0$ en $x$, quite $x$ de cada recta por él.
En las $K$ rectas que tocan $L$ la suma exterior que queda es al menos $u$ por la expresión de cada rayo.
En las demás es al menos cero, pues su masa se obtiene de una fuente exterior sumando espesores y antes de quitar $x$ el coeficiente es al menos $-u$.
Al sumar queda $q+u\ge Ku$.
Como $u$ es entero positivo, esto contradice $q\le1$ si $K\ge3$.
Para $K=2$ cada rayo exterior es unitario y la no negatividad es inmediata.
La matriz es cuadrada invertible por la independencia de los vectores de puntos exteriores.
Cada columna es entera no negativa, no nula y de suma a lo sumo uno.
La matriz es por tanto de permutación y $B=w_L$.

Esta conclusión permite leer cada camino como una igualdad de vectores en los puntos.
El extremo final es indicador de una recta o de puntos exteriores correspondientes a una duración.
Los sumandos previos no son negativos, de modo que cada prefijo es un indicador y ningún punto se incorpora dos veces en un camino.
Así se obtiene la identidad de subconjuntos requerida en los §§5 y 6 de Secciones impuras sin invocar la unicidad de todas las representaciones de $n$.

Para recuperar los huecos se cuenta primero la incidencia de un punto anterior junto al nuevo.
Los términos de las filas futuras se compensan porque sus puntos de inserción son otros.
La suma ponderada sobre los anteriores agota los huecos por la identidad de la fila.
La positividad descarta tanto una aparición futura como una copia adicional ajena a las edades.
Luego los conteos de cada subconjunto no vacío de anteriores con el punto nuevo recuperan por inversión los rayos y las edades positivas.
La misma fórmula de capas da la recíproca para datos reales.

## 6. Control independiente

El [programa](revision_descenso_por_fracciones/prueba.py) y su [registro](revision_descenso_por_fracciones/prueba.log) usan Python 3.12 con las aserciones activadas.
El cálculo del numerador enumera los divisores por grado y toma la tercera diferencia.
El segundo cálculo construye las esquinas de las capas sin usar los coeficientes del primero.

- Para las sumas de tres a siete se recorrieron las 33 861 familias no vacías de sitios enteros positivos distintos.
- Para las sumas de ocho a trece se recorrieron las 5838 parejas de sitios distintos.
- Se probaron todos los ejes.
  En cada eje se comparó el máximo común divisor del total y de todas las coordenadas con el obtenido mediante las alturas, el total y los exponentes de cada signo por separado.
- Para cada divisor común de las alturas y el total mayor que uno se verificaron las identidades de clases y las cotas del §2.
  En ambos recorridos juntos se probaron 1995 elecciones de módulo, de las que 1794 tuvieron alguna clase no nula activa.
- Se comprobó aparte el ejemplo de siete sitios.
- Se generaron las 37 geometrías rotuladas de rango tres sobre tres a cinco puntos mediante particiones de las parejas.
  Se probaron 31 492 asignaciones de residuos de suma cero en módulos de dos a cinco.
  Con algún residuo no nulo, 10 450 cumplieron el balance total y 5110 lo cumplieron en cada clase.
  Estas últimas coincidieron exactamente con los soportes colineales.
  Se comprobó además la fórmula de $V_R$ en esas asignaciones.
- Para tres a seis puntos se probaron 864 elecciones de geometría y recta máxima.
  En las 101 240 columnas de coeficientes exteriores entre $-2$ y $2$ se pidieron suma a lo sumo uno, sumas de rayos no negativas y suma en cada recta exterior al menos igual al mínimo de la columna.
  Las 3314 columnas admitidas fueron las 864 columnas nulas y las 2450 unitarias.

Los controles son finitos.
La prueba por capas no depende de ellos.

## 7. Segunda lectura

Comprobé la formulación final de los §§1 a 7 de la nota después del control independiente.
Revisé la exclusión del caso de tres elementos de orden dos para pesos enteros, la aplicación al cociente racional, las cotas de cofactores y la igualdad de los rangos.
También revisé las cuentas por coeficientes que fuerzan la permutación de los pesos exteriores y la identificación de los huecos en cada fila.
Reproduje tanto el registro de mi programa como el del [programa del autor](control_descenso_por_fracciones.py).
Este último recorre 74 046 comprobaciones de divisibilidad por signo y eje y 1866 elecciones de eje en 622 ejemplos ponderados.
En 782 elecciones se alcanza la cota de alturas.
No quedaron objeciones.
