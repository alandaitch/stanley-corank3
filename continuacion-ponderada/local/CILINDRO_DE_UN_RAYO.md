# Separar un rayo completo en una pared rectangular

Un punto $p$ tiene peso positivo $a$. Sus $W$ puntos exteriores tienen peso uno.
Fijemos un rayo $A$ de $p$ con $r$ puntos exteriores.
El resto $B$ contiene $k=W-r$ puntos. Por rango tres, $k>0$.
Las rectas compartidas $L$ evitan $p$ y cortan $A,B$.
Escribamos $t_L=|L\cap B|$. Cada compartida contiene exactamente un punto de $A$.
Las compartidas ordinarias tienen $t_L=1$.

Ordenemos los grupos inducidos por $p$ en $B$. Su escalera $E$ usa coordenadas $(y,z)$.
Cada suma parcial propia $c$ aporta un rectángulo de anchuras $(k-c,c)$.
Suponemos que $E$ admite marcas con el histograma exterior de la restricción a $B$.
Si existe un único grupo, la escalera es vacía y no requiere marcas.
En el rectángulo $R=[0,r)\times[0,k)$ usamos coordenadas $(x,z)$.

**Teorema.** Supongamos que $R$ admite marcas con histograma
$$\sum_{(x,z)\in R}t^{d(x,z)}=\sum_{L\text{ compartida}}[t_L]_t,$$
donde $d$ es la distancia noreste a una marca y $[j]_t=1+\cdots+t^{j-1}$.
Exigimos la marca en el rincón superior derecho.
Entonces el dual admite un certificado puro para $a\ge\max_L(t_L-1)$.
También acepta todo $a\ge1$ si el borde derecho entero de $R$ está marcado.

**Prueba.** Prolonguemos $E$ infinitamente en $x$ y $R$ infinitamente en $y$.
La intersección de ambos cilindros es exactamente $[0,r)\times E$.
La unión $C$ cumple
$$
(1-t)H_C=H_E+[r]_t[k]_t-(1-t)[r]_tH_E
=t^rH_E+[r]_t[k]_t.
$$
Esto es el polinomio dual de la contracción de $p$ sobre todos los rayos.
En efecto, ordenando primero $A$, aparecen $r$ filas de ancho $k$.
Las filas restantes forman la escalera $E$, desplazada en altura $r$.

Sea $T_l(t)=\sum_{j\ge0}(l-1-j)^+t^j$, incluyendo $T_1=0$.
Cada recta compartida cumple $T_{t_L+1}-T_{t_L}=[t_L]_t$.
Las rectas exteriores que evitan $A$ conservan su contribución.
Por tanto las distancias en las dos secciones, sumadas, dan exactamente el histograma requerido.

Cada marca de suma coordenada $s$ produce una caja longitudinal de ancho $a+W-2-s$.
Sus otros lados son las coordenadas de la marca más uno.
Los tres anchos suman $a+W$ y son positivos.
Una fibra cuya distancia es $d$ pierde su cola desde el grado $a+W-2-d$.
Esto sigue tomando la marca dominante de menor suma coordenada.
En el cilindro de $E$ todas las cajas longitudinales alcanzan $x<a+r$.
En efecto, $E$ tiene grado hasta $k-2$.
Por eso este recorte conserva toda la intersección.

En el cilindro de $R$, la primera coordenada longitudinal eliminada en $(x,z)$ es
$$a+W-2-x-z-d(x,z).$$
Dentro de la intersección se tiene $x\le r-1$ y $y+z\le k-2$.
Si $d(x,z)\le a$, el recorte comienza después de esa región.
Esto vale bajo la primera cota del teorema.
Si el borde derecho está marcado, entonces $d(x,z)\le r-1-x$.
También en ese caso la intersección permanece entera, para todo $a\ge1$.
Por consiguiente podemos restar las colas de ambos cilindros independientemente.
El [criterio de las colas](../raiz/ANCLA.md) y el histograma ya probado dan el polinomio buscado.
Todas las cajas tienen el mismo grado maximal. □

## Un punto nuevo sobre un rayo propio

Cuando $r=1$, las rectas por su único punto exterior particionan $B$.
Sus tamaños suman $k$. Dividamos la columna de $R$ en segmentos con esas longitudes.
Marcando el extremo superior de cada segmento obtenemos exactamente $\sum_L[t_L]_t$.
La conclusión vale para $a\ge\max_L(t_L-1)$.

En particular, supongamos que las secantes de ese punto nuevo contienen hasta ocho exteriores totales.
Entonces sirve cualquier $a\ge6$.
Los pesos menores también sirven por los teoremas previos de pesos [cuatro](../geometry/UNA_CLASE_CUADRUPLE.md)
y [cinco](../geometry/UNA_CLASE_QUINTUPLE.md), junto con los pesos menores.
No hay restricción sobre las longitudes de las demás rectas del núcleo certificado.

## Un rayo con muchos pares ordinarios

Ordenemos en forma decreciente $t_1,\ldots,t_m$ todos los tamaños $t_L\ge2$.
El resto de las rectas compartidas tiene $t_L=1$.
Basta exigir
$$r\ge t_1+t_{1+k}+t_{1+2k}+\cdots,$$
omitiendo índices superiores a $m$. Entonces valen todos los pesos del centro.

**Prueba.** Dividamos estos tamaños en tandas sucesivas de hasta $k$.
Para cada tanda reservemos una franja vertical con ancho igual a su máximo.
En sus $k$ filas coloquemos los tamaños solicitados, rellenando con tamaños uno.
Ordenemos esos tamaños en orden creciente hacia arriba.
Una fila de tamaño $s$ marca toda posición anterior a sus últimas $s$ celdas.
También marca la última celda. Así aporta una cadena de longitud $s$ y varios ceros.

Cada celda encuentra su marca horizontal a la distancia prescrita.
Subir no acorta esa distancia porque las marcas superiores ya están debajo.
Salir a otra franja tampoco la acorta porque el borde derecho está marcado.
Marquemos completamente el eventual espacio restante.
Obtuvimos exactamente las cadenas no unitarias solicitadas.
El total de pares $rk=\sum_Lt_L$ determina los ceros restantes.
Esto construye las marcas del segundo caso del teorema. □

Si $m>0$, alcanza que haya $(k-1)t_1$ compartidas ordinarias.
En efecto, la suma de diferencias entre máximo y cada elemento está acotada por
$(k-1)t_1$ al agregar ceros en la última tanda.
Esto se obtiene telescopando las diferencias entre máximos de tandas consecutivas.
Por tanto alcanza tener $(k-1)t_1$ compartidas ordinarias, y siempre puede usarse la condición exacta.

## Devolver sólo parte del rayo

Se pueden retirar $m$ puntos del rayo, con $1\le m\le r$.
Quedan $r-m$ puntos de ese rayo y los $k$ puntos exteriores a él.
Pidamos una pared marcada de este núcleo que sitúe último el rayo residual.
Cuando quedó vacío, ningún orden adicional es necesario.

La pared $E$ del núcleo queda en alturas $z<k$.
En efecto, el último corte llega a $k$ cuando subsiste el rayo residual.
El rectángulo nuevo tiene dimensiones $m\times k$.
El solape de los cilindros ahora es $[0,m)\times E$.
Su numerador vuelve a dar $t^m H_E+[m]_t[k]_t$.
Esta fórmula también surge aumentando la última parte de la escalera inicial.
Se añade un rectángulo de anchura $m$ delante de la escalera previa.

Toda exterior cuyo tamaño cambia contiene exactamente uno de los puntos restituidos.
Su incremento de distancias es $[t_L]_t$, como antes.
Las cajas longitudinales del núcleo llegan al menos hasta ancho $a+m$.
Además, su sección tiene grado hasta $W-m-2$.
Por tanto los solapes tienen grado hasta $W-3$, igual que antes.
La misma prueba permite reinstalar los $m$ puntos con el rectángulo señalado.
Se conservan los dos criterios anteriores, reemplazando el ancho rectangular $r$ por $m$.

Para $m=1$ se puede entonces devolver un punto a **cualquier** rayo.
Si ese rayo existía, la pared previa debe admitirlo en la última posición.
Las secantes por el punto restituido pueden tener longitud libre cuando $a\ge\max(t_L-1)$.

El [control computacional](cilindro_de_un_rayo.py) cuenta el polinomio del ideal real.
Se puede reproducir con Python estándar. [Registro](cilindro_de_un_rayo.log)
El [segundo control](../hall/rev_cilindro_un_rayo.py) comprobó otros doscientos espacios. [Registro](../hall/rev_cilindro_un_rayo.log)

## Dos puntos sobre el rayo y secantes locales acotadas

Podemos devolver simultáneamente dos puntos del mismo rayo, según la versión parcial anterior.
El núcleo previo debe admitir su escalera marcada, con las condiciones de orientación anteriores.
Supongamos que toda secante nueva contiene a lo sumo cinco puntos ajenos al rayo.
Entonces el dual satisface la conjetura para **todo** peso central positivo.
Las rectas del núcleo previo conservan sus longitudes arbitrarias.

En cada punto nuevo, las secantes particionan los $k$ puntos ajenos al rayo.
Obtenemos dos particiones de $k$ con partes de tamaño hasta cinco.
Demostraremos que sus partes combinadas siempre se marcan en dos columnas y $k$ filas.

**Descomposición.** Llamemos primitiva a una igualdad entre dos sumas de partes positivas
cuando ninguna subsuma propia no vacía coincide.
Cualquier igualdad se descompone en primitivas, separando subsumas iguales hasta terminar.
Dadas placas para esos trozos, podemos concatenarlas verticalmente.
En efecto, en cada tramo derecho su primera casilla tiene distancia cero.
La primera distancia izquierda vale cero al marcar, o uno al omitir esa marca.
Ambos valores son independientes del tramo anterior.
Después, la distancia izquierda se obtiene sumando uno al menor vecino superior o derecho.
Se repite la recurrencia para todas las filas restantes.

Sean $M,N$ los máximos en ambos lados de una igualdad primitiva.
Intercalemos partes positivas del primer lado con negativas del segundo.
Comenzamos con saldo cero. Con saldo no positivo tomamos una parte positiva disponible.
Con saldo positivo tomamos una parte negativa disponible.
Mientras queden términos, el signo necesario existe porque la suma restante cancela el saldo.
Cada saldo previo a un sumando positivo pertenece a $[1-N,0]$.
Dos saldos previos iguales producirían una subsuma nula propia.
Por tanto el primer lado tiene hasta $N$ partes y la suma común cumple $k\le MN$.
Análogamente, el segundo lado tiene hasta $M$ partes.

**Enumeración finita.** Para $M,N\le5$, alcanza enumerar las particiones de $k\le25$.
La prueba de primitivad compara las máscaras binarias de subsumas propias de ambos lados.
Por máximo global $1,2,3,4,5$, hay respectivamente $1,2,5,11,33$ posibilidades,
identificando el intercambio de los dos lados.

Para cada longitud $s$ permitida, enumeramos las $2^s$ máscaras de marcas izquierdas.
La derecha recorre las distancias $0,1,\ldots,s-1$.
Con $d$ anterior arbitrario no negativo, la izquierda actualiza
$$d\leftarrow0\text{ si hay marca},\qquad d\leftarrow1+\min(d,i)\text{ de otro modo}.$$
Aquí $i$ es la distancia derecha de la fila.
Las frecuencias $h_j$ de distancias dan $h_{j-1}-h_j$ tramos de longitud $j$.
Para $j\ge2$ esta diferencia es no negativa.
Para las 62 máscaras con $s\le5$, el código comprueba cada diferencia directamente.
Registramos las contribuciones no unitarias de cada tramo.
La cantidad unitaria total queda determinada por el área fija $2k$.
Una programación dinámica concatena tramos y exige exactamente el perfil pedido.
Las 52 identidades primitivas obtienen placa.
Cada igualdad compuesta queda certificada por concatenación.
El [cálculo principal](identidades_de_dos_columnas.py) y
la [auditoría independiente](../hall/rev_identidades_placa.py) coinciden. [Registro](identidades_de_dos_columnas.log)

El teorema del cilindro alcanza $a\ge4$.
Los pesos restantes están cubiertos por los casos generales de peso dos y tres.

**Límite genuino en seis.** Formemos una grilla racional con seis filas y nueve columnas.
Conservemos las casillas cuyos índices de fila y columna difieren módulo tres.
Cada fila conserva seis puntos y cada columna cuatro.
Tomemos también las direcciones horizontal, vertical y otra dirección en el infinito.
Las primeras dos se devuelven al rayo de la tercera.
El rectángulo tiene dos columnas y 36 filas, con demanda $6[6]+9[4]$.

Cada tramo derecho no unitario debe medir cuatro o seis.
Esto se deduce de la [descomposición por tramos](../hall/RECTANGULO_DE_DOS_COLUMNAS.md).
Un tramo de tamaño $s$ aloja cadenas izquierdas no unitarias cuya suma es hasta $s+1$.
Ningún tramo aloja dos cadenas izquierdas largas, ya que $4+4>6+1$.
Cada cadena izquierda de tamaño seis requiere un tramo derecho de tamaño seis.
Por tanto se necesitan ocho tramos largos a derecha, incluidos al menos tres de seis.
En total ocupan como mínimo $5\cdot4+3\cdot6=38$ filas. Solamente hay 36.
Esto impide el marcado rectangular específico en esta geometría auténtica.
