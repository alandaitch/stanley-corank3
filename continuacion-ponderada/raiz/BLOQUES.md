# Pegar geometrías sobre bloques disjuntos

Ordenemos todos los puntos de una simplificación ponderada de rango tres.
Cada punto $i$ tiene peso $w_i$.
Particionemos el orden en bloques consecutivos $G$.
Supongamos que cada recta con al menos tres puntos queda dentro de un bloque.
Sea $W_G$ el peso del bloque y $W$ el peso total.

Para cada bloque de rango tres, tomemos un certificado puro $I_G$.
Sea $E_G=\bigcup_l [0,l)\times[0,W_G-l)$, usando los cortes internos del orden de sus puntos.
Exigimos que sus proyecciones en los planos $xy$ e $yz$ estén en $E_G$.
Podemos elegir el orden y orientar el certificado independientemente en cada bloque.
Para bloques de rango menor usamos el conjunto vacío.

**Teorema.** Bajo estas hipótesis el dual completo tiene un certificado puro.
En particular, basta que cada bloque sea internamente de peso común.
Bloques diferentes pueden usar pesos comunes distintos y geometrías arbitrarias.
Para pesos uno y dos, basta conocer la conjetura dentro de cada bloque de rango tres.

**Modelo uniforme.** Pongamos $P_i=w_1+\cdots+w_i$, con $P_0=0$.
Tomemos cajas de lados $(P_i,P_j-P_i,W-P_j)$ para $1\le i<j<m$.
Su unión realiza el uniforme de rango tres sobre las clases ponderadas.
En efecto, fijemos la celda horizontal dada por
$$P_{s-1}\le x<P_s,\qquad W-P_t\le z<W-P_{t-1}.$$
Para admitir $(x,y,z)$, los cortes deben satisfacer $i\ge s$ y $j\le t-1$.
La mayor longitud posible en $y$ es $P_{t-1}-P_s$ para $s<t$.
Sólo hay columna cuando entre $s$ y $t$ existe algún punto.
El polinomio de esa celda es
$$y^{P_{s-1}+W-P_t}[w_s]_y[w_t]_y[P_{t-1}-P_s]_y.$$
Agrupando los generadores del uniforme por sus clases extremas obtenemos la misma expresión.
Cada extremo debe tocarse, y alguna clase intermedia también.
Los tres factores vienen de sumar los subconjuntos no vacíos en esos conjuntos disjuntos.
Las clases exteriores al intervalo explican la traslación inicial.

**Sustitución.** Para cada $G$, sean $A$ y $B$ los pesos estrictamente anteriores y posteriores.
En el dominio $x\ge A,\ z\ge B$, el modelo uniforme es el uniforme del bloque trasladado por $(A,0,B)$.
Esto resulta de la fórmula por clases extremas.
Dos dominios distintos no se intersectan en grados hasta $W-3$.
En efecto, el inicio del bloque posterior y el final del anterior ya exigen grado $W$.
Reemplacemos cada dominio por $I_G+(A,0,B)$.
Suprimimos el dominio si el bloque no genera rango tres.

Las celdas originales exteriores conservan sus divisores fuera de los dominios.
En efecto, cada dominio está cerrado al aumentar coordenadas.
Las celdas insertadas también conservan sus divisores internos.
Al cruzar $x=A$ hacia $A-1$, la pared en $yz$ debe caber en $E_G$.
Con un corte local $l$ que domina esa pared, usamos el par de cortes globales $(A,A+l)$.
Aquí escribimos los pesos acumulados de los cortes.
Ese par cubre al divisor cruzado. Su primera coordenada máxima es $A-1$.
Cuando $A=0$ no hay tal cruce.
Al cruzar $z=B$ usamos el corte local correspondiente y el corte de salida del bloque.
Su par de cortes es $(A+l,A+W_G)$, utilizando la pared en $xy$.
Ningún divisor cruzado cae en otro dominio porque sólo disminuimos coordenadas.
Queda probado el cierre por divisores.

Una celda original exterior tiene clases extremas en bloques diferentes.
El par de cortes $i=s,j=t-1$ la domina con una esquina exterior.
En efecto, ambos cortes son internos al mismo bloque exactamente cuando ambas clases extremas pertenecen allí.
Así conserva un maximal de grado $W-3$.
Todo maximal insertado alcanza ese grado por $A+B=W-W_G$.
La unión es pura.

Para comprobar el polinomio, partamos de los generadores del uniforme global.
Un generador perdido tiene al menos tres clases distintas sobre una recta del espacio original.
Por hipótesis pertenece a un bloque único.
Las pérdidas dentro de $G$ son exactamente los generadores uniformes locales que no generan ese bloque en rango tres.
En la serie normalizada del dual, el factor de traslación es $y^{W-W_G}$.
La sustitución realiza exactamente esa resta, incluso en bloques de rango menor. $\square$

**Caso homogéneo por bloques.** Para pesos comunes $b$ en un bloque, dilatamos el certificado del dual simple.
Ambas proyecciones unitarias caben en el triángulo de grado $|G|-3$.
La escalera unitaria de todos los puntos contiene incluso el triángulo de grado $|G|-2$.
Al dilatar, obtenemos las dos inclusiones requeridas.

**Caso binario.** Si cada peso es uno o dos, $E_G$ contiene todo el triángulo de grado $W_G-3$.
En efecto, el intervalo de cortes para cada celda tiene al menos dos enteros.
Entre cortes sucesivos sólo puede faltar un entero.
Entonces ambas inclusiones son automáticas para cualquier certificado local.

**Control.** bloques.py ensaya las sustituciones en bloques homogéneos y verifica el ideal completo.
