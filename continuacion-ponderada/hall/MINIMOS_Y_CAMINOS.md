# Triples con una clase de peso mínimo

Sea un espacio lineal finito de rango tres, con pesos enteros positivos.
Todas sus rectas largas son triples.
Cada triple contiene exactamente un punto de un conjunto distinguido $H$.
Los puntos de $H$ tienen el mismo peso mínimo $b$.
Sobre los restantes formamos el grafo $G$.
Cada triple determina su arista entre los otros dos puntos.
La unicidad de la recta por una pareja garantiza que $G$ es simple.

**Teorema.** El vector $h$ del dual admite un ideal puro en cualquiera de estos casos.

1. Borrar $C$ deja un grafo sin aristas, con $|C|\le |H|$.
2. Borrar $C$ deja un emparejamiento, con $|C|+1\le |H|$.
3. Borrar $C$ deja caminos disjuntos, con $|C|+3\le |H|$.

En todos los casos $C\subseteq V(G)$. Se admiten vértices aislados.
Los demás pesos pueden diferir entre sí.

## Cálculo de pérdidas

Ordenemos los puntos. Sean $w_i$ sus pesos, $n=\sum w_i$ y $P_i=\sum_{k\le i}w_k$.
Usamos índices desde uno y $P_0=0$.
El ideal uniforme tiene cajas de anchos $(P_i,P_j-P_i,n-P_j)$, con $1\le i<j<m$.
Cada ápice tiene grado $n-3$.
Su función graduada es la del dual uniforme ponderado. Véase [la construcción](PRIVADAS.md).
Recordamos el cálculo local utilizado abajo.

Los intervalos $[P_{i-1},P_i)$ y $[n-P_{j+1},n-P_j)$ fijan una celda en $x,z$.
Su altura original en $y$ es $P_j-P_i$.
Después de descartar ápices, su altura es el mayor $P_s-P_r$ retenido con $i\le r<s\le j$.
Un máximo vacío vale cero.
Toda altura perdida $d$ quita una caja con lados $(w_i,d,w_{j+1})$.
Su vértice superior tiene grado $n-3$. Cada celda conservada pierde cero.
Por lo tanto, basta producir una celda por triple con sus tres pesos como lados.
En efecto, la contribución perdida de un triple $a,c,v$ es
$$t^{n-w_a-w_c-w_v}[w_a]_t[w_c]_t[w_v]_t,\qquad [d]_t=1+\cdots+t^{d-1}.$$
La relajación de sus tres clases aporta exactamente ese término. Véase [la identidad](../geometry/RELAJACION.md).
La construcción deja los divisores de los ápices conservados. Su ideal es puro.
La hipótesis de rango tres garantiza un conjunto generador de tres clases independientes.
La relajación deja entonces un polinomio no nulo.

### Cobertura por vértices

Intercale cada $c\in C$ con un mínimo distinto $h_c$ al principio.
Complete luego el orden según el caso.
Para cada arista cubierta seleccione su extremo anterior $c\in C$ y su extremo posterior $v$.
Descarte la celda cuyo intervalo interior va desde la clase siguiente a $c$ hasta la anterior a $v$.
Es la celda $(i,j)=(\operatorname{pos}(c),\operatorname{pos}(v)-1)$.
El intervalo interior comienza con $h_c$, así que siempre existe.
El vecino $(i+1,j)$ se conserva cuando existe. Ningún descarte empieza en $h_c$.
El intervalo vacío tiene altura cero y permite el mismo cálculo.
Por tanto, la pérdida es a lo sumo $b$.
Toda reducción propia cuesta al menos $b$, pues cada clase pesa al menos $b$.
La pérdida exacta es $b$.

### Emparejamiento residual

Coloque un mínimo libre $p$ después del prefijo.
Oriente cada pareja residual como $(u_i,v_i)$.
Coloque las parejas consecutivamente, comenzando por una cuyo $w_{u_i}$ sea máximo.
Luego coloque los restantes puntos.
Para cada pareja descarte la celda de extremos exteriores $p,v_i$.
El vecino que retira la última clase interior $u_i$ está conservado cuando existe.
Ninguna pareja termina en $u_i$.
Cualquier reducción por la izquierda cuesta al menos $w_{u_1}\ge w_{u_i}$.
Cualquier reducción por la derecha cuesta al menos $w_{u_i}$.
La pérdida exacta resulta $w_{u_i}$, incluso cuando sólo hay una clase interior.
Estas celdas quedan en otra fila que las del prefijo.
Los pesos de cada caja perdida son los requeridos.
Esto prueba los primeros dos casos.

### Caminos residuales

Elija un sentido en cada camino. Numere sus vértices desde cero.
El color de una arista es la paridad de su origen.
Si falta un color, ya tenemos un emparejamiento.
Para cada color $k$ elija un origen $g_k$ de peso máximo.
Use tres mínimos libres $h_0,h_1,h_2$.
Después del prefijo coloque
$$h_0,\ g_0,\ h_1,\ g_1,\ h_2.$$
Después coloque los caminos en sus sentidos, omitiendo los dos orígenes ya colocados.
Agregue los restantes puntos.

Para una arista $u\to v$ sin extremos elegidos, descarte la celda de extremos $h_k,v$.
Aquí $k$ es el color de la arista.
La clase inmediatamente anterior a $v$ es $u$.
La celda acortada por la derecha se conserva.
De existir una arista entrante en $u$, tiene color contrario.
Las filas $h_0,h_1$ sólo descartan las celdas de este tipo.
Una reducción izquierda cuesta al menos $w_{g_k}\ge w_u$.
Así la pérdida exacta es $w_u$.

Una arista incidente en $g_0$ o $g_1$ tiene su extremo anterior entre ellos.
Sea ese extremo $g_k$ y sea $v$ el otro.
Descarte la celda de extremos $g_k,v$. La primera clase interior es $h_{k+1}$.
Cuando $k=1$, su fila vecina $h_2$ está íntegra.
Cuando $k=0$, debemos controlar la celda vecina de extremos $h_1,v$.
Esa celda sólo podría descartarse por una arista residual de color uno entrante en $v$.
Si $v$ sucedía a $g_0$, su única arista entrante ya incidía en $g_0$.
Si $v$ precedía a $g_0$, un origen dos posiciones antes tiene paridad cero.
Si $v=g_1$, ninguna arista sin extremos elegidos puede terminar allí.
El vecino queda conservado en todos los casos, o bien representa el intervalo vacío.
La pérdida exacta es $b$.

Cada arista selecciona una celda distinta.
Para comprobarlo, las filas del prefijo están reservadas a sus propios vértices.
En $g_0,g_1$, los extremos posteriores de las aristas asignadas son distintos.
En $h_0,h_1$, cada vértice tiene a lo sumo una arista entrante.
Aplicar el cálculo de pérdidas concluye la prueba.

## Tres colores

Supongamos ahora que hay tres grupos homogéneos de tamaños $n_A,n_b,n_D$.
Sus pesos son $A,b,D$ con $b\le\min(A,D)$.
Cada recta larga contiene exactamente un representante de cada grupo.
Sea $T$ la cantidad de esos triples.
Entonces $T\le\min(n_A,n_b)n_D$, contando parejas con el último grupo.
Intercale $k=\min(n_A,n_b)$ representantes de los primeros dos grupos como $A,b$.
Coloque los sobrantes de ambos grupos después. Termine con todo el grupo $D$.
Las $kn_D$ celdas de extremos exteriores $A,D$ de esas filas comienzan internamente con $b$.
Elija $T$ de ellas. En cada fila vecina, que empieza en $b$, conservamos todas las celdas.
La pérdida exacta es $b$, por el mismo argumento del prefijo.
Cada triple tiene el mismo producto graduado, independientemente de su incidencia.
La identidad de relajación prueba el enunciado.

## Un sistema racional

Tres clases mínimas pueden aportar un resultado nuevo respecto de la cobertura simple.
Tome las coordenadas homogéneas de rev_minimo_triple.log, en el orden escrito.
La enumeración de todos los determinantes muestra nueve triples.
El grafo residual consiste en tres caminos internamente disjuntos entre dos puntos.
Cada camino tiene tres aristas. Existe un emparejamiento de tamaño cuatro.
Explícitamente, sirven $(3,5),(4,6),(7,8),(9,10)$.
Por tanto toda cobertura tiene tamaño mínimo cuatro o mayor.
Al quitar los vértices 3 y 4 quedan tres aristas disjuntas. Sirve el segundo caso.

rev_minimo_triple.py verifica el ejemplo, las columnas y el polinomio graduado.
caminos_minimos.py comprueba caminos y pesos variados.
Las pruebas generales anteriores son independientes de esos muestreos.

### Clases exteriores con pesos variados

Separemos los puntos en tres grupos $X,H,Y$.
Toda recta larga debe tomar un punto de cada grupo.
Conservemos el peso mínimo común $b$ en $H$.
En $X,Y$ permitimos pesos arbitrarios.

Para los pesos presentes $a$ de $X$ y $d$ de $Y$, sea $T_{ad}$ su número de triples.
Sea $n_d$ el número de puntos de $Y$ de peso $d$. Pongamos
$$r_a=\max_d\lceil T_{ad}/n_d\rceil.$$
Si $\sum_a r_a\le|H|$, el dual tiene una realización pura.
También podemos intercambiar los papeles de $X$ e $Y$.

En efecto, cada pareja real de $X,Y$ determina como máximo un triple.
Por consiguiente $r_a$ no supera la cantidad disponible de puntos de peso $a$.
Empareje $r_a$ puntos de cada peso $a$ con sendos mínimos, como antes.
Coloque luego el resto de $X,H$ y finalmente todo $Y$.
Para los extremos de pesos $a,d$ existen $r_an_d\ge T_{ad}$ celdas independientes en su elección.
Elija $T_{ad}$ de ellas. Cada fila siguiente empieza en el mínimo reservado.
La pérdida exacta vuelve a ser $[a]_t[b]_t[d]_t$ con su traslado de grado correspondiente.
Las selecciones para pesos distintos usan celdas diferentes.

Si $X$ es homogéneo, la condición siempre vale con pesos arbitrarios en $Y$.
Cada punto $y$ participa en hasta $|H|$ triples. Basta contar las parejas $(h,y)$.
Equivalentemente, pueden seleccionarse exactamente $\deg(y)$ celdas en cada columna de $y$.
