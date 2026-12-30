# Tiras con centros de peso cinco

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Trabajamos con una lista de $e$ pesos exteriores positivos,
de mínimo $u$, de máximo $b$ y de suma $K$.
Tomamos los dos mayores $g\le b$ contando sus repeticiones y
un entero $c\ge1$. Cuando $c<b$ ponemos $B=c+b-2$ y
$a=\min(c,u)$.

En un tablero de celdas marcadas las edades miden la distancia
mínima a una marca avanzando arriba o a la derecha.
Para el histograma $q$ contado por edades escribimos
$$
 d_j(q)=(j+1)q_0-q_j,\qquad
 E_{s,B}=\{q\in\mathbb R^{B+1}:d_j(q)=0\quad(0\le j<s)\}.
$$
Una capa ordinaria es de altura $c$, con los anchos de la lista
en el orden fijado, y lleva una marca por ancho en su esquina
superior derecha. Su histograma es $[c]\sum_i[b_i]$, donde
$[m]=1+z+\cdots+z^{m-1}$. Las coordenadas empiezan en uno.

**Lema candidato TCPC1, a mano.**
Si $e\ge4$ y $c<g$, en una pila de capas ordinarias ordenadas
con los cuatro últimos índices de pesos $v,u,g,b$ podemos
realizar cualquier cambio entero fijo de los déficits
$d_a,\ldots,d_{c-1}$ preservando $E_{a,B}$ y con edad máxima
a lo sumo $B$. El índice de peso $v$ se elige libremente entre
los restantes. La pila se toma suficientemente alta y se
pueden dejar tantas capas originales intactas en ambos
extremos como se quiera.

Esto vale para todo $c$. Permite reducir a cambios de suma
cero en $E_{c,B}$ una vez que la separación mínima es $a$.

**Teorema candidato TCPC2, asistido por cómputo.**
Sea $N$ un matroide de rango tres sin lazos. En su simplificación
con las multiplicidades como pesos tomemos una recta $A$ de
centros y llamemos exteriores a los puntos que no están en $A$.
Si cada peso exterior es a lo sumo siete y hay suficientes
centros de peso cinco, el vector $h$ de independientes de $N^*$
es una O-sucesión pura. La cantidad suficiente depende solo
de $K$. Se permiten otros pesos de centros arbitrarios.

## 2. Cómo variar los déficits

Probemos TCPC1. Basta el caso $a=u<c$.
Definimos las rampas $r_i$ en los índices $0,\ldots,c-1$ por
$$
                        (r_i)_j=(j+1-i)_+ .
$$
Para $i\ge c$ son cero.
El déficit de un producto $[i][k]$ es $r_i+r_k-r_{i+k}$
para enteros positivos $i,k$.
Los $r_i$ con $u\le i<c$ son base entera de los vectores
nulos en los índices anteriores a $u$, por triangularidad.

### Contactos

Llamamos triángulo a las predecesoras de una marca a distancia
menor que $c$, incluida ella misma. Usamos el relleno de
[Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), TOCX,
§2, con separación $c$. En un rectángulo de ancho al menos $c$
y altura suficientemente grande da triángulos internos y
disjuntos con edad máxima $2c-1\le B$.

Reemplazaremos un sufijo de columnas en una banda entera de
altura múltiplo de $c$ por piezas con todos los triángulos
internos. Admitimos superposiciones dentro de una pieza.
Sus déficits se suman exactamente al unirlas. En efecto,
ninguna marca de una pieza cubre celdas de otra a distancia
menor que $c$. Las edades mayores pueden acortarse sin
perjudicar la cota.

No cambian las cuentas de edades menores que $c$ fuera del
sufijo modificado. Sus marcas están al menos a $c$ pasos
horizontales desde la izquierda y a $c$ pasos verticales
desde abajo. Desde la banda superior ordinaria ninguna marca
baja con su triángulo hasta las piezas, porque en cada capa
las marcas están en la fila superior. Las celdas de la parte
ordinaria conservan en todo caso la cota $B$ por las esquinas
de sus propios rectángulos.
Por tanto basta sumar los déficits internos y restar los
originales de la porción sustituida.

### Los signos positivos y el primer signo negativo

Para obtener $r_j$, $u\le j<c$, usamos solo la columna de
ancho $b$ del extremo derecho. Ponemos en ella una pieza
de altura $c+j$ con marcas $(b,c),(b,c+j)$.
Da $[b]([c]+[j])$ y sus triángulos son internos.
Encima completamos por el relleno hasta un múltiplo de $c$.
El cambio es exactamente $r_j$.

Para obtener un múltiplo negativo de $r_u$, sustituimos las
últimas tres columnas de anchos $u,g,b$ por un único relleno.
La cantidad restada es el número de capas de la banda.
Con las operaciones positivas obtenemos también $-r_u$.

### Un paso al índice siguiente

Para $u\le p\le2u-2$ con $p+1<c$ usamos en ancho $c+p$ y
alto $2c+1$ las cuatro marcas
$$
       P=(c,c+p),\quad Q=(c+1,c),\quad
       O=(c+p,c+1),\quad T=(c+p,2c+1).
$$
Aquí $p\ge2$. Sus triángulos son internos y el déficit es
$$
                             3r_p-r_{p+1}.                         \tag{1}
$$
Para verlo procesamos las marcas en orden de suma de coordenadas
$Q,P,O,T$. Cada marca pierde en la cuenta de edad $j<c$ el
número de sus predecesoras a distancia $j$ que alcanzan una
marca anterior. Esa otra marca daría una distancia menor.
La primera no pierde nada. Para $P$ se pierden las que bajan
al menos $p$ pasos desde $P$, por la posición de $Q$.
Para $O$ se pierden las que se desplazan a la izquierda
al menos $p$ pasos, por $P$, y las que van a la izquierda
al menos $p-1$ y abajo al menos uno, por $Q$.
La intersección exige desplazamientos de al menos $p$ y
uno respectivamente. Finalmente $T$ no pierde nada, pues
para llegar bajo $P$ y a su izquierda se necesitan al menos
$p+(c+1-p)$ pasos y las demás están al menos $c$ filas
más abajo. Esto prueba (1).

La edad máxima es a lo sumo $2c-1$. En el rectángulo de $Q$
de ancho $c+1$ y altura $c$ se usa $Q$. En las $c$ primeras
columnas por encima de ese rectángulo y hasta $c+p$ sirve $P$.
Para abscisas mayores que $c+1$ y alturas hasta $c+1$ sirve $O$.
También sirve en $(c+1,c+1)$. El resto llega a $T$.
En efecto las celdas restantes o bien están a altura mayor
que $c+p$, o bien tienen abscisa mayor que $c$ y altura mayor
que $c+1$. En el primer caso las distancias son a lo sumo
$(c+p-1)+(c-p)$ y en el segundo a lo sumo $(p-1)+(c-1)$.

Ponemos la pieza en el extremo derecho del sufijo $v,u,g,b$.
El ancho restante en ese sufijo es
$$
                      v+u+g+b-c-p\ge c ,
$$
pues $v\ge u$ y $p\le2u-2$. Completamos a la izquierda
y encima por rellenos hasta una altura suficientemente grande
que sea múltiplo de $c$.
Al restar el original se pierden copias de $r_v+r_u$.
Se compensan con operaciones positivas, omitiendo los términos
nulos. Así obtenemos (1) como cambio.
Con tres copias de $-r_p$ se obtiene $-r_{p+1}$.

### Índices mayores

Por inducción tenemos ahora $-r_j$ hasta $\min(2u-1,c-1)$.
Para $2u\le j<c$ usamos la pieza del §2 de
[Déficit de pesos menores](DEFICIT_DE_PESOS_MENORES.md), DPM,
en ancho $c+u$ y alto $c+j-u$. Los cortes son $c,u$ y
$c,j-u$, con las cuatro esquinas superiores derechas marcadas.
Los triángulos son internos y la edad máxima es a lo sumo
$2c-2$. El déficit es
$$
                     2r_u+2r_{j-u}-r_j .
$$
La colocación y la compensación son las mismas que antes,
pues el ancho sobrante es $v+g+b-c\ge c$.
Usamos $-r_u$ y $-r_{j-u}$ para obtener $-r_j$.

Todos estos cambios se concatenan en bandas disjuntas,
dejando entre ellas más de $B$ capas ordinarias si se desea.
Preservan $E_{u,B}$ por la forma de las rampas y las
cuentas de contactos. Queda probado TCPC1. $\square$

## 3. Los tres pares terminales para peso cinco

Para TCPC2 con $e\le5$ basta
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Supongamos $e\ge6$. Por
[Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG1,
podemos suponer que $g>5$. Ordenamos las columnas con el
sufijo de TCPC1. Los dos anchos últimos $(g,b)$ son
$(6,6),(6,7)$ o $(7,7)$. La edad máxima permitida es $B=b+3$.

Probaremos que en el interior de una pila suficientemente alta
podemos hacer cualquier cambio entero fijo de suma cero en
$E_{a,B}$, con la cota de edad indicada y dejando tantas capas
ordinarias intactas como se quiera en los extremos.
Primero hacemos los ajustes de TCPC1 para dar los déficits
del cambio. El cambio restante tiene suma cero y está en
$E_{5,B}$. Trabajaremos para él solamente en las últimas dos
columnas.

Usamos el [certificado](piezas_tiras_con_centros_de_peso_cinco.txt)
y su [verificador](control_tiras_con_centros_de_peso_cinco.py).
Una línea del certificado contiene $g,b$ y una máscara hexadecimal
por cada fila de la banda que se modifica, de abajo arriba.
El bit de valor uno está a la izquierda. El ancho es $g+b$
y la altura $H$ es múltiplo de cinco.

Inmediatamente encima de la banda hay una capa ordinaria.
Su fila inferior tiene edades $4$ más la distancia horizontal
al borde derecho de cada intervalo. Desde esas edades se
calcula la banda de arriba abajo y de derecha a izquierda.
En ausencia de marca la edad es uno más la menor de las
edades de la derecha y de arriba, omitiendo el término inexistente.
Se comprueba que la fila inferior de la banda recupera las
mismas edades que la fila inicial de encima, que no hay
marcas en las primeras cuatro abscisas y que ninguna edad
supera $B$. Por tanto la parte inferior no cambia por
recurrencia. La parte ordinaria de la izquierda en la banda
tampoco cambia pues desde su borde derecho se llega a una
marca propia en a lo sumo cuatro pasos y el cruce hacia las
marcas cambiadas requiere al menos cinco. Se pueden concatenar
las bandas dejando capas ordinarias entre ellas.

Al histograma de la banda se resta $(H/5)[5]([g]+[b])$.
Se comprueba que el cambio tiene suma cero y pertenece a
$E_{5,B}$. En cada par se conservan las coordenadas libres
$0,5,\ldots,B-1$, de dimensión $d=B-4$.
El máximo común divisor de los determinantes máximos es uno.
Al completar cualquier elección de $d-1$ vectores con otro,
los determinantes o bien son todos nulos o bien toman ambos
signos. Por el método de
[Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md), §2,
el grupo es el retículo entero y el cono es todo el espacio.
Esto también da todo el retículo como monoide de cambios, pues
el opuesto de cada generador se expresa como suma racional
no negativa de generadores. Al eliminar los denominadores
y añadir copias del propio generador se obtiene su opuesto.

Queda probado el ajuste para las dos últimas columnas.
La pila restante se completa con capas ordinarias y
TOCX3 da la conclusión de TCPC2. $\square$

## 4. Hasta diez caídas

**Corolario candidato TCPC3, asistido por cómputo.**
Sea $h$ el vector de independencia de un matroide de corrango
tres tras quitar sus colazos. Sea $m$ el número de puntos de
la simplificación del dual. Si $h$ tiene a lo sumo diez caídas
estrictas y $m$ es suficientemente grande, entonces $h$ es
una O-sucesión pura. Los pesos son arbitrarios.

Supongamos que hay contraejemplos con $m$ tendiendo a infinito.
Tomemos $A$ una recta de máxima cardinalidad en la simplificación
del dual. Por [Exteriores y caídas](EXTERIORES_Y_CAIDAS.md),
EXCF1, su cantidad de exteriores $e$ es acotada.
Podemos suponer $e$ fija y al menos seis por el caso de hasta
cinco exteriores.

Recortemos por arriba todos los pesos a doce, escribiendo
$n'$ y $w'_L$ para la masa total y la de la recta $L$ tras
el recorte. Por el §2 de EXCF con $s=12$ se tiene
$$
                       \sum_L(w'_L-12)_+\le n'-12 .
$$
Al descontar $A$ queda a lo sumo $12e$. Un exterior de peso
recortado máximo determina una recta distinta con cada centro.
Por tanto para todos los centros salvo a lo sumo $12e$,
su peso recortado más ese máximo no supera doce.
Como hay centros que cumplen la cota y todos los pesos son
positivos, el máximo exterior recortado es a lo sumo once.
Es por tanto el máximo verdadero $b$, y los centros que
cumplen tienen peso verdadero a lo sumo $12-b$.

Por subsucesión fijamos la lista exterior y un peso $c\le12-b$
cuya multiplicidad de centros tiende a infinito. Si $c\ge b$
se aplica TEG1. Para $c=1,2,3$ se aplican respectivamente
[Pulsos](PULSOS_EN_LA_TIRA.md), PET1,
[Centros de peso dos](CENTROS_DE_PESO_DOS.md), CPDO1, y
[Centros de peso tres](CENTROS_DE_PESO_TRES.md), CPTRE1.
Para $c=4$ aplicamos
[Mínimos de uno a tres](MINIMOS_DE_UNO_A_TRES.md), MUTR1,
o [Cilindros](CILINDROS_DE_ANCHO_CORTO.md), CACR3, según
$u<4$ o $u\ge4$. Con $5\le c<b$ solo resta $c=5$ con
$b\le7$, cubierto por TCPC2. Esto contradice la existencia
de la sucesión y prueba TCPC3. $\square$

## 5. Reproducción

La búsqueda se realizó por retornos de filas como en TOCX,
§3. El certificado reducido tiene 22 bandas de un total de
10 050 celdas. El control verifica la tabla y los determinantes
en enteros. Incluye también 253 ejemplos de la pieza del §2
para la fórmula (1). Esos ejemplos no intervienen en la prueba.
Se reproduce el [registro](tiras_con_centros_de_peso_cinco.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_tiras_con_centros_de_peso_cinco.py | diff - tiras_con_centros_de_peso_cinco.log
~~~
