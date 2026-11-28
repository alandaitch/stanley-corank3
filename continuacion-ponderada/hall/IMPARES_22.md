# Rectas mixtas equilibradas sin restricción de paridad

Todos los puntos tienen peso $A$ o $b$, con $A\ge b>0$.
Las rectas mixtas admiten triples y cuádruples con dos puntos de cada peso.
Las rectas monocromáticas pesadas tienen hasta cuatro puntos.
Las monocromáticas livianas admiten cualquier tamaño.

**Teorema.** El dual ponderado satisface la conjetura de Stanley.

Usamos los parámetros, el lema de pérdidas y la relajación de CUADRUPLES_22.md.
Allí queda probado todo salvo $h=2g+1$, $l=2q+1$, $S=gq+e$ con $e>0$.
Recordemos que $S$ cuenta cuádruples mixtos.
$T_1,T_2$ cuentan triples con uno y dos pesados respectivamente.
Las desigualdades de incidencia dan

$$T_1+2e\le q,\qquad T_2+2e\le g.$$

En particular $g,q\ge2$, $S\ge2g+1=h$.

## Una cara pesada completa

Cada cuádruple mixto determina una recta ordinaria distinta al restringir a los pesados.
Luego esa restricción tiene rango tres.
Si tiene $u$ triples y $v$ cuádruples, la cuenta de pares da

$$3u+6v\le\binom h2-h=(2g+1)(g-1).$$

Tomemos su simplex de grado $D=h-3=2g-2$.
Debemos quitar $v$ sitios de grado $D-1$ y $u+3v$ del grado $D$.
Escogemos $v$ centros de grado $D-1$ con $z$ impar y $x$ par.
Hay $g(g-1)/2$ posibilidades, suficientes por la cota anterior.
Borramos los centros y sus tres sucesores inmediatos. Esos triples son disjuntos.
En grado $D$ hay $g(g-1)$ posiciones con $z$ impar.
De ellas se usaron exactamente $2v$. Quedan suficientes para otras $u$ bajas.
Elegimos cualquiera de esas posiciones restantes.

Cada sitio superviviente de grado $D-1$ y $z$ impar conserva su sucesor vertical.
Si $z$ es par, alguno de sus dos sucesores horizontales sobrevive.
Perder ambos exigiría dos centros con abscisas consecutivas, imposibles por la paridad.
El mismo argumento vale sobre los planos coordenados.
Todo sitio de grado $D-2$ tiene un sucesor con $z$ par, que sobrevive.
Se obtiene así un certificado puro con toda la cara $z=0$ intacta.
Tras dilatar por $A$, esto conserva todos los ápices internos $(i,h-2)$.
La restricción liviana usa el certificado usual de DOS_PESOS_MIXTAS.md.

## Dos columnas iniciales

En el tablero mixto numeramos las columnas mediante $j=h-1,\ldots,h+l-2$.
Entre las primeras $2g$ filas elegimos $g-e$ filas de guardia.
Todas tienen índice impar y $2g-1$ debe ser guardia.
Esto es posible porque $2e\le g$.
En cada fila restante borramos las posiciones $j=h-1,h$.
En cada guardia conservamos $h-1$ y borramos $h$.

Para revisar exactamente las alturas usamos la recurrencia de intervalos retenidos:

$$H_{ij}=0\text{ si }(i,j)\text{ queda},\qquad H_{ij}=\min(w_{i+1}+H_{i+1,j},w_j+H_{i,j-1})\text{ si se borra}.$$

En la diagonal vacía ponemos $H_{ii}=0$.
La fórmula resulta clasificando cada subintervalo propio por un extremo que abandona.
En las filas sin guardia, la celda $j=h-1$ tiene altura $A$.
Ambos desplazamientos iniciales cuestan $A$, y sobre su izquierda conserva el ápice pesado completo.
La celda $j=h$ en cada guardia tiene altura $b$, por su vecino izquierdo retenido.
En cada fila sin guardia, $j=h$ tiene altura $A+b$.
Hacia la izquierda paga $b+A$; hacia abajo, la celda siguiente cuesta al menos $b$.
Esto sigue por inducción ascendente desde la última guardia.

Estas columnas aportaron $g+e$ alturas de cada tipo $A,A+b$, y $g-e$ alturas $b$.

## Columnas restantes

Quedan $2q-1$ columnas. Cada pareja estándar $(i,i+1)$, con $i$ par, toma $q-1$ bloques dobles.
En cada bloque conservamos solamente la celda inferior izquierda.
Las otras tres alturas son $A$ arriba izquierda, $A+b$ arriba derecha, $b$ abajo derecha.
En efecto, en la primera fila llegamos desde una pérdida anterior de altura $A+b$.
Esto vale inicialmente porque ninguna fila par fue guardia.
El paso vertical hasta la guardia cuesta $A$, realizando la primera altura.
Para la celda superior derecha, ambas rutas cuestan $A+b$.
La inferior derecha tiene guardia a su izquierda, por lo cual paga $b$.
La última columna de cada pareja admite opcionalmente un borrado superior de altura $A$.
Su guardia inferior permanece; el vecino izquierdo superior tenía altura $A+b$.
Usamos $T_2$ de estas plazas, posibles porque $T_2\le g$.

Todos los bloques dieron $g(q-1)$ alturas de cada tipo $A,b,A+b$.
Faltan $T_1+2e$ alturas $b$, y la última fila admite exactamente $q$ plazas alternadas.
Elegimos posiciones $j=h,h+2,\ldots$ con su vecino izquierdo retenido o elemental.
Su altura es $b$. Ninguna de estas decisiones compromete las pruebas de las filas anteriores.

En total hay $S$ alturas $A+b$, $S+T_2$ alturas $A$, y $S+T_1$ alturas $b$.
Son precisamente las pérdidas de relajación probadas en CUADRUPLES_22.md.
Los ápices retenidos construyen el ideal puro requerido.

`impares_22.py` verifica las alturas y los polinomios en diseños cíclicos genuinos.
Usa primos $p=5,13,17,29$ y $r^2=-1$ en $\mathbf F_p$.
Para cada órbita no nula por $\{1,r,-1,-r\}$ toma un representante $s$.
Los bloques son $H_i,H_{i+(1+r)s},L_{i+s},L_{i+rs}$.
Sus diferencias cruzadas son precisamente $\pm s,\pm rs$.
Ningún par monocromático se repite, por las diferencias $(1+r)s,(r-1)s$.
Se completan con rectas ordinarias y se ensayan también sustituciones por triples.
El registro cuenta 45 ponderaciones y 239.034.639 monomios por sus coeficientes.
