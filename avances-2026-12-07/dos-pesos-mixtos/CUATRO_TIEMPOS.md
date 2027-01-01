# Cuatro cambios por centro con pares y ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Los puntos de una recta completa $T$ tienen pesos enteros positivos arbitrarios. Los $n$ puntos exteriores tienen un mismo peso entero positivo $w$. Suponemos que cada recta distinta de $T$ contiene a lo sumo tres exteriores. Para cada centro de $T$ sea $t$ la cantidad de rayos con tres exteriores y $s$ la cantidad de rayos con al menos dos. Contamos
$$
 p=\#\{\text{centros con }t\ge1,\ s\ge2\}.
$$

**Teorema.** Si $n\ge48p$, el vector $h$ del dual de la expansión es una O-sucesión pura.

No se acota por separado la cantidad de centros binarios, que solo tienen pares y grupos unitarios. Tampoco la de centros cuyo único grupo no unitario es una terna. Para los otros, $s$ puede ser proporcional a $n$ y los perfiles pueden coincidir con cualquier multiplicidad compatible con la hipótesis. Las ternas que evitan $T$ no exigen más tiempos. La prueba es a mano.

## 2. Preparación

Si todos los perfiles caben en dos cadenas por el orden coordenada a coordenada, basta [RECTA_PERFILES](RECTA_PERFILES.md). En otro caso $p\ge2$. En efecto, los perfiles binarios forman una cadena y el perfil $(1,1)$ es comparable con todo perfil contado en $p$.

Conservamos los $p$ centros y retiramos los demás. Queda una recta de al menos dos centros. Los rayos no unitarios de los retirados pasan a ser pares y ternas de exteriores sin centro. Escribimos $t_i,s_i$ para los datos de cada centro conservado. Se tiene
$$
 t_i\le s_i,\qquad 2s_i+t_i\le n,\qquad t_i+s_i\le2n/3 .
$$
La última cota se obtiene de las dos primeras. Por [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), el centro $i$ necesita en su columna $t_i$ doses y $s_i$ unos. Lleva además su peso propio en todas las filas.

Construiremos primero una tabla de filas $r=0,\ldots,n-1$ con suma $r$ y condición (P). Esto es, en cada paso de $r-1$ a $r$, el incremento de cada prefijo de columnas será cero o uno. En las columnas libres permitiremos por ahora solo unos y ceros. Después se fusionarán unidades libres dentro de cada fila.

## 3. Reservar los cambios

Llamamos tiempo al índice $r$ del paso de $r-1$ a $r$, entre uno y $n-1$. Dejamos libres los tiempos $1,2,3$. Para cada centro $i$ elegimos cuatro tiempos
$$
 x_i,\quad x_i+1,\quad x_i+1+t_i,\quad x_i+s_i+t_i
 \tag{1}
$$
sin coincidencias entre centros y sin usar los tres tiempos reservados. Los cuatro de un centro son distintos porque $t_i\ge1$ y $s_i\ge2$.

En efecto, hay $n-1-s_i-t_i\ge n/3-1$ valores posibles para $x_i$ antes de excluir coincidencias. Para el centro número $i$ hay $3+4(i-1)$ tiempos prohibidos. Cada uno excluye a lo sumo cuatro valores de $x_i$. Como
$$
 4(3+4(i-1))=16i-4<n/3-1 ,
$$
se pueden escoger los tiempos uno por vez.

La columna del centro empieza en cero. En sus cuatro tiempos pasa sucesivamente a $1,2,1,0$. Son exactamente $t_i$ doses y $1+(s_i-1)=s_i$ unos. Para cada una de sus dos bajadas agregamos dos columnas auxiliares de base cero, una de cada lado del centro. Sus entradas son cero antes de esa bajada y uno desde ella hasta el final. Ordenamos las columnas de cada centro y sus auxiliares en un solo bloque. Los bloques van en cualquier orden.

En cada tiempo que no pertenece a ningún centro ponemos una columna libre que pasa de cero a uno en ese tiempo y conserva el uno. La del tiempo uno va al comienzo de toda la tabla. Las de tiempos dos y tres van al final, juntas. Las demás pueden ir entre los bloques.

En un paso que corresponde a un aumento cambia una sola columna en $+1$. En una bajada de centro, los cambios no nulos en el orden de columnas son
$$
 +1,\ -1,\ +1.
$$
En ambos casos el incremento total es uno y todos los incrementos de prefijo son cero o uno. Tenemos la tabla pedida.

## 4. Recuperar todas las ternas sin centro

En cada fila escribimos la parte del centro $i$ con su peso propio más $w$ veces su entrada. Cada uno de una columna libre, incluidas las auxiliares, da una parte de tamaño $w$, llamada unidad. Omitimos las columnas libres con cero. La masa de la fila es la suma de los pesos propios más $rw$.

**Ventana.** Entre dos filas consecutivas, cada corte propio $l$ de la de menor masa tiene en la mayor un corte en $l$ o $l+w$. Lo da (P) en el mismo prefijo. Podemos fusionar parejas disjuntas de unidades consecutivas en cada fila, con independencia entre filas. En efecto, si el testigo usado era el corte interno de una pareja, se conservan los dos extremos de esa pareja. Si el testigo era $l$ sirve $l+w$. Si era $l+w$ sirve $l$. Ambos índices son propios en la fila mayor porque $l$ era propio en la menor. Las fusiones en la fila menor solo suprimen pedidos. El argumento sirve también con pesos propios no divisibles por $w$, pues el testigo original estaba en uno de los dos extremos de la ventana.

**Capacidad.** La cantidad de unidades antes de fusionar es
$$
 F=\binom n2-\sum_{i=1}^p(2t_i+s_i)\ \ge\ \binom n2-pn.
$$
Si en el núcleo hay $V$ ternas sin centro, se tiene $3V\le F$ por el conteo de pares exteriores. Cada fila tiene a lo sumo $p+1$ tramos de unidades entre las partes positivas de los centros y a sus lados. Emparejando dentro de los tramos se obtienen al menos
$$
 \frac{F-n(p+1)}2\ \ge\ F/3\ \ge\ V
$$
parejas disjuntas. La desigualdad central se sigue de $F\ge3n(p+1)$, pues $n\ge48p$ y $p\ge2$.

Si se retiró algún perfil $(1,1)$, entonces $V\ge1$. En la fila $n-1$ empezamos a emparejar desde la derecha en su último tramo. Las columnas de tiempos dos y tres dan allí las dos últimas unidades. Reservamos esa pareja. Esto no reduce la capacidad. Elegimos exactamente $V$ parejas, incluyendo la reservada si corresponde.

Cada terna sin centro queda representada por una parte de tamaño $2w$ y una de tamaño $w$. En efecto, se han usado $V$ doses y quedan $F-2V$ unos, uno por terna y uno por cada par suelto. Las multiplicidades de las partes de los centros no cambiaron. Por el balance global de COLUMNAS_RAYOS, §2, esto da la serie del núcleo. La ventana da el ideal puro, apilando desde la fila $n-1$ hasta la cero. Todas las filas tienen al menos dos partes por los centros.

## 5. Reinserción y límites

En todas las filas positivas la primera parte mide al menos $w$ por la columna del tiempo uno. Si se retiró algún perfil $(1,1)$ la última parte de la fila $n-1$ mide $2w$.

Primero reinsertamos los binarios en orden no creciente de número de pares. Para el primero ponemos sus pares al comienzo de la composición de la contracción. Cada bloque de tamaño dos empieza tras a lo sumo $n-2$ posiciones. La primera parte de la fila correspondiente mide al menos $w$. Esto es lo que pide [PARED_LATERAL, §2](PARED_LATERAL.md). Después solo se refinan pares en unidades y aumenta la masa final.

En el eje opuesto reinsertamos los perfiles $(1,1)$ con la terna primero. La condición es la última parte de tamaño $2w$ en la fila $n-1$. Si ya hubo reinserciones del otro lado usamos el argumento de [VIAJE_HUECOS, §3](VIAJE_HUECOS.md). La masa agregada al final de la contracción amplía la altura disponible en la cantidad trasladada. Las piezas agregadas del primer lado quedan dentro del alcance $nw$ en el eje de los pisos. Así se reponen ambas listas. Esto prueba el teorema. $\square$

**Variante.** En lugar de $n\ge48p$ bastan $n\ge4$, la existencia de los cuádruples disjuntos de (1) fuera de $1,2,3$ y $F\ge3n(p+1)$, siempre que no haya bastado ya la reducción a dos cadenas.

**Obstrucción.** Dejar solo las columnas de unos en las bajadas no serviría para el balance si hay ternas sin centro. El argumento de §4 recupera sus doses sin pedir un tiempo para cada terna. Si hay muchas columnas de centros con ternas y $s\ge2$, exigir cuatro tiempos privados por columna puede ser imposible. En particular faltan tiempos si $4p>n-4$. No se deduce una solución para todo $p$.

[Revisión independiente](REVISION_CUATRO_TIEMPOS.md).
