# Incidencias con dobles en el tablero de un punto

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide sin lazos de rango tres. Los $m$ puntos de su
simplificación tienen pesos iguales a las multiplicidades de las
clases paralelas. Fijemos un punto $p$ de peso cualquiera.
Los rayos son las rectas por $p$ sin ese punto. Llamamos
transversales a las rectas que evitan $p$, incluidas las de dos
puntos. Denotemos por $f_x$ el número de rectas por el punto $x$.

**Teorema ICD1.** Para todo entero fijo $k\ge2$ existe una
constante $C(k)$ con la siguiente propiedad. Supongamos que
todos los puntos fuera de $p$ pesan al menos dos y que cada
transversal tiene masa a lo sumo $k+2$. Si
$$
                  F_2=\sum_{x\ne p,\ a_x=2}(f_x-1)\ge C(k)m ,
$$
entonces el vector $h$ de independientes de $N^*$ es una
O-sucesión pura.

No se exige que muchas transversales de masa máxima contengan
un doble. El argumento admite incluso que casi todas las
transversales sean parejas de dobles. Usamos
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2, abreviado CT,
[Incidencias](INCIDENCIAS_SIN_COTA.md), IS,
[Períodos](PERIODOS_CON_DOBLES.md), PE, y
[Parches](PARCHES_CON_DOBLES.md), PA.

Supongamos que hay una sucesión de contraejemplos con
$F_2/m\to\infty$. Entonces $m\to\infty$. Trabajaremos con
subsucesiones. Sea $e$ la menor cantidad de puntos de trabajo
fuera de un rayo, donde se trabaja con todos los puntos salvo $p$.
Como $F_2\le2em$ contando por separado los puntos del rayo
mayor y los restantes, tenemos $e\to\infty$. Cada punto de
trabajo está en al menos $e/(k+2)$ transversales. Sus pesos
están acotados por $k$.

El tablero de CT tiene franjas consecutivas de ancho igual a
la masa de cada rayo y altura igual a la suma de las masas
posteriores, en el orden que elijamos. Es cerrado hacia abajo y
hacia la izquierda. Su ancho y alto son $O(m)$. Basta realizar
como histograma de edades el vector
$$
 q=\sum_L T_L,\qquad
 T_L=\sum_{i<l}[a_i][a_{i+1}+\cdots+a_l],\qquad
 [a]=1+t+\cdots+t^{a-1},
$$
con $L$ transversal de pesos $a_1,\ldots,a_l$, ordenados como
queramos. Las edades son las distancias mínimas a una marca con
pasos hacia arriba y a la derecha. El área es $H=\sum_j q_j$.
Se tiene $q_1=2q_0$ y $q_{>k}=0$. Por $F_2/m\to\infty$ hay
más que orden lineal de transversales con algún doble, pues
cada una tiene tamaño acotado. Cada rectángulo de la suma tiene
ambos lados al menos dos. Luego $q_j/m\to\infty$ para $j=0,1,2$.
En particular $H/m\to\infty$.

## 2. Dónde hay holgura en las cuentas

Podemos suponer que $q_j/m$ tiende a infinito para $0\le j<d$
y que $q_j=O(m)$ para $j\ge d$, con $3\le d\le k+1$. Basta pasar
a subsucesiones y usar que hay finitos tipos de rectángulos con
soporte un intervalo inicial.

Para $2\le j\le d$ pongamos
$$
                     D_j(v)=(j+1)v_{j-1}-jv_j.
$$
Afirmamos que $D_j(q)/m\to\infty$. Para un rectángulo $[a][c]$
con $a\le c$ la diferencia es no negativa y es positiva
exactamente en $a\le j\le a+c-1$, por sus coeficientes.
Para $j=d$ basta la definición de $d$.

Para $2\le j<d$ apliquemos el argumento de IS, §2.
De ser $D_j(q)=O(m)$, separemos los puntos de peso a lo sumo $j$
de los de peso mayor. Solo $O(m)$ transversales podrían mezclar
las clases, pues ordenando primero un punto ligero, el primer
rectángulo tiene diferencia positiva. Lo mismo vale para toda
transversal con un punto ligero y $(T_L)_j>0$. Por la hipótesis
sobre $F_2$ hay más que orden lineal de pares de la primera clase
en rayos distintos. Por $q_j/m\to\infty$ sucede lo mismo en la
segunda. En cambio solo hay $O(m)$ pares entre clases en rayos
distintos. En la clase de mayor tamaño hay un punto que tiene
$O(1)$ puntos de la otra clase fuera de su rayo, por promedio.
La clase menor tendría solo $O(m)$ pares en rayos distintos.
La contradicción prueba la afirmación.

Para $d\le j<k$ usaremos IS, §3, en su caso de tablero de un
punto. Damos los argumentos para precisar las hipótesis.
Se tiene
$$
             q_{j+1}\le q_j+o(m),\qquad
             q_j=o(m)\ \Longrightarrow\ q_{j+1}\le q_j
             \text{ desde cierto término}.                         \tag{1}
$$
En efecto, si $E$ es el conjunto de puntos de trabajo de peso
al menos $j+2$, la fórmula
$$
       (T_L)_j=(w_L-j-1)_+-\sum_{x\in L}(a_x-j-1)_+
$$
con $w_L$ la masa de $L$ da
$$
 q_j-q_{j+1}=\sum_L(\mathbf1_{w_L\ge j+2}-|L\cap E|).
$$
En cada transversal $(T_L)_j$ es al menos $|L\cap E|$, como se
ve truncando los pesos a $j+1$ y restando $j+1$ de la suma si es
positiva tras la resta. Por ello la suma de incidencias de $E$ es
$O(m)$ y $|E|=o(m)$. Salvo en un rayo con más de la mitad de los
puntos, cada punto está en un número de transversales al menos
proporcional a $m$. Así, salvo $O(1)$ puntos, $E$ está en un solo
rayo, sin excepciones para $q_j=o(m)$. Las contribuciones negativas
en la diferencia están acotadas en valor absoluto por el número
de pares de $E$ en rayos distintos. Esto da (1).

Además, para $j\ge1$ y $q_{j+1}$ de orden menor que $q_j$,
$$
                         q_{j-1}\ge2q_j-O_k(q_{j+1}).                \tag{2}
$$
Cada rectángulo cuyo último índice es $j$ termina en dos y uno.
Solo $O(q_{j+1})$ rectángulos continúan después de $j$.

Si $q_j$ es acotado, desde cierto término ningún punto de trabajo
tiene peso al menos $j+1$. Tal punto daría una unidad o más en
cada transversal por él, y su número tiende a infinito. La cola
desde $j$ es entonces suma de funciones $(w_L-i-1)_+$ del índice
$i\ge j$. Si el primer índice considerado está acotado en valor
de la cuenta, solo intervienen allí una cantidad acotada de
sumandos no nulos.

## 3. Islas con cuentas prescritas desde una edad dada

Llamemos compatible a una marcación del plano sin dos marcas
que difieran en uno de los seis vectores
$\pm(1,0),\pm(0,1),\pm(1,-1)$. Se usa como fondo el patrón
regular de dos por dos, con marcas en ambas coordenadas pares.
Tiene edad máxima dos. Llamamos isla a una modificación compatible
en un cuadrado finito, dejando margen inalterado suficiente para
que tampoco cambien las edades fuera del cuadrado. Se pueden
separar islas por cualquier distancia fija suficiente.

**Pegado.** Para pegar dentro de ese fondo un cuadrado grande de
un patrón compatible de edad máxima $B\ge3$, se quitan las marcas
del fondo en el cuadrado y dos capas adicionales alrededor.
Si una celda queda sin cobertura hasta distancia $B$, se agrega
una marca un paso arriba y uno a la derecha. Vale la justificación
de PA, §4. Solo hay que reparar una banda de ancho acotado cerca
del corte. En efecto en ambos patrones originales cada celda tenía
un camino de longitud a lo sumo $B$. Las marcas nuevas solo alteran
edades a distancia a lo sumo $B$ de ellas. La isla puede ampliarse
para absorber esa banda y rodearse de margen intacto.

Sean $3\le A\le B$ fijos. Consideremos los vectores de las
cuentas de $A$ a $B$ en islas que no superan la edad $B$.
Sea $v$ un vector real de coordenadas positivas no crecientes
en ese intervalo. Cuando $A<B$ pidamos además $v_{B-1}>v_B$.

**Lema de las islas.** Si $t\to\infty$ e $y$ es entero con
$y/t\to v$, para todo término suficientemente avanzado puede
obtenerse $y$ como suma de los vectores de $O(t)$ islas de
lados acotados independientemente del término.

La clausura del cono generado por los vectores de las islas
contiene las proyecciones de todos los histogramas periódicos
compatibles de edad máxima a lo sumo $B$. En efecto copiamos
cuadrados cada vez mayores y dividimos por su área. La banda
modificada da un error proporcional al lado. Las edades del
fondo son menores que $A$. Multiplicar por el área de un período
da la proyección deseada.

Por PE, PCD1, la proyección de $R_B=[2][B]$ es interior en
esa clausura. La proyección de $E_B$ sobre los índices $A$ a
$B$ es sobreyectiva y se puede variar libremente en esos índices
una pequeña cantidad. Si $A<B$, restando de $v$ una cantidad
positiva suficientemente pequeña de esta proyección queda un
vector no negativo no creciente. También se puede hacer para
$A=B$. El resto es combinación no negativa de las proyecciones
de los ciclos $C_i$, $A\le i\le B$, pues estas valen dos hasta
$i$ y cero después. Luego $v$ es interior en la clausura.

Para cada $A\le i\le B$ disponemos de pares de islas con diferencias
$D_i,D'_i$ de PA, §2, proyectadas en el intervalo. Basta pegar un
cuadrado del patrón de diagonales antes del borrado, con el sitio
de la operación muy adentro. Después se borra esa marca o se la
conserva. El pegado no altera la diferencia, ya que estaba en la
zona de edad a lo sumo $B$ del patrón, con margen arbitrariamente
grande. Por (1) y (2) de PA las diferencias entre esas variaciones
dan $e_{i-1}-e_i$, con $e_{A-1}$ proyectado a cero. Por tanto las
variaciones generan el retículo entero de todas las cuentas desde
$A$ hasta $B$.

Como en IS, §4, reservemos una proporción positiva pequeña de
ambas opciones de cada par. Al restarlas de $v$ queda un punto
interior en la clausura. Alrededor de ese punto tomemos un símplex
con él en su interior, contenido en la clausura. Aproximando los
vértices por puntos del cono se mantiene la interioridad. Cada
vértice usa una cantidad finita de islas y así queda una lista
fija. Para $y/t$ sirven la misma reserva y el mismo símplex desde
cierto término, con coeficientes acotados por convexidad.
Multiplicamos por $t$ y redondeamos hacia abajo las cantidades
de islas. El error queda acotado. Se corrige intercambiando las
opciones reservadas, pues cada uno de los finitos errores enteros
posibles se escribe con cantidades acotadas de variaciones de
ambos signos. Esto prueba el lema.

### Islas para una cola acotada

Para cada $l\ge4$ hay una isla con $l+1-j$ celdas de edad $j$
para $4\le j\le l$ y ninguna de edad mayor. Dejemos vacío
el triángulo $x,y\ge0$, $x+y<l$. Marquemos en su hipotenusa
$x+y=l$ las posiciones de abscisa par entre cero y $l$.
Agreguemos las marcas
$$
                  (-1,u),(u,-1),\qquad
             u\text{ impar},\quad 1\le u\le l-2 .
$$
Son compatibles. La suma de las coordenadas en estas últimas
marcas es a lo sumo $l-3$. La edad en el triángulo es $l-x-y$,
pues entre dos posiciones consecutivas de la hipotenusa hay
una marcada y ninguna marca lateral es alcanzable.

Para completar la isla quitamos las marcas del fondo en un cuadrado que
contenga holgadamente estas posiciones y el triángulo. Conservamos
solo las marcas indicadas dentro del cuadrado. Reparamos fuera del
triángulo con umbral tres. La reparación nunca pone una marca
en el triángulo. En efecto un sitio exterior cuyo desplazamiento
$(1,1)$ caiga dentro debe tener una coordenada $-1$ y la otra
entre $-1$ y $l-2$. Ya está cubierto en tres pasos. En el lado
$x=-1$ se llega a una marca lateral o, si se ha pasado la última,
a $(0,l)$. En $y=-1$ se llega a una lateral o a $(l,0)$ si $l$
es par. Para $l$ impar la última lateral está en la posición
$l-2$. La celda $(-1,-1)$ llega a la primera lateral en dos
pasos. Las edades interiores se mantienen y fuera del triángulo
son a lo sumo tres. Esto prueba la cuenta.

## 4. El tratamiento de la cola

Si $q_3$ permanece acotado, desde cierto término todos los
puntos de trabajo son dobles. En efecto un peso al menos tres
fuera de $p$ determina con cualquier otro punto de otro rayo
una transversal de masa al menos cinco. Cada una aporta una
unidad o más a $q_3$ y hay al menos $e/(k+2)$ de ellas.

En ese caso dividimos los pesos de trabajo por dos y conservamos
el mismo conjunto de rayos. Las transversales quedan con pesos
unitarios y masa acotada. Se puede realizar su suma de histogramas
en el tablero dividido por dos, por la prueba de IS en el tablero
de un punto. Para ver la aplicación directa, se cumplen las
hipótesis usadas en IS desde su fórmula (3). La suma de
incidencias de unitarios dividida por $m$ tiende a infinito.
Los bloques que no son buenos son los rayos. Cada uno deja
fuera al menos $e$ puntos. Los §§2–5 de IS construyen las edades
en ese tablero sin usar ninguna condición adicional sobre $h$.
Dilatamos por dos ambas coordenadas, marcando solo las esquinas
superiores derechas de los bloques de las antiguas marcas.
Cada edad $i$ da el polinomio $t^{2i}[2]^2$. Es la operación
requerida en cada producto del §1 porque $[2a]=[2][a](t^2)$.
Se obtiene la contradicción.

Podemos pues suponer $q_3\to\infty$. Tratemos las cuentas desde
$d$ en presencia de un fondo que en esos índices o bien no
aporta nada o bien aporta $o(q_3)$ en el índice tres cuando
$d=3$, sin aportar en los índices mayores. Si $d=k+1$ no hay
nada que tratar. Necesitaremos $O(m)$ islas de lado acotado.

Como en IS, §4, pasemos a subsucesiones. Los índices de $d$
a $k$ se agrupan al separar al final las cuentas acotadas y
tomar entre las restantes grupos consecutivos de un mismo
orden de magnitud. Para ello normalizamos por la primera cuenta
$t$ del grupo y tomamos hasta el último límite positivo.
La fórmula (1) garantiza límites no crecientes cuando $t$ es
de orden $m$, y monotonía efectiva desde cierto término cuando
$t=o(m)$. Las escalas sucesivas son de orden estrictamente
menor. En cada grupo de dos o más índices el último paso de
los límites es estrictamente decreciente por (2), pues la
cuenta siguiente al grupo es $o(t)$. Las restas eventuales en
edad tres no afectan los límites. Las cuentas acotadas solo
empiezan en edad al menos cuatro.

Comenzamos por las cuentas acotadas. Su fórmula al final del
§2 y los triángulos del §3 las realizan exactamente, con un
número acotado de islas. Después tomamos los grupos en orden
de edades decrecientes. En cada grupo restamos las
contribuciones de los ya tratados, que son $o(t)$ por los
lados acotados y las escalas elegidas. Aplicamos el lema de
las islas. Así se realizan las cuentas desde $d$, sin cambios
en los grupos de edades superiores. El número total de islas
es $O(m)$ y todos los lados quedan acotados.

## 5. Cuando $d\ge4$

Tomemos $b=d-1$. En el tablero de CT hay un fondo de déficit
cero y edades a lo sumo tres, por PA, §6. Podemos insertar las
islas del §4 sin introducir más edades superiores a $b$. En
efecto, para cada isla tomemos en el tablero un cuadrado de
lado fijo suficientemente grande, con margen mayor que
$10(k+2)$ y sin tocar el borde. Copiemos primero un fondo de
dos por dos en el interior con dos capas de separación y
reparemos con umbral tres como en el §3. Luego insertemos la
isla bien dentro. Sus edades se conservan por el margen. Hay
sitio para $O(m)$ de estos cuadrados disjuntos, porque al
cuadricular con lado fijo solo se pierden $O(m)$ celdas en el
borde monótono y $H/m\to\infty$. La compatibilidad y ambas
predecesoras de cada marca se mantienen. El fondo resultante
tiene déficit cero y las cuentas exactas desde $d$.

Tomemos como $V$ la suma de los rectángulos del §1 cuyo último
índice es a lo sumo $b$. Solo se omiten $O(m)$ sumandos, pues
cada omitido aporta al menos uno en el índice $d$.
Por tanto $\|V-q_{\le b}\|_\infty=O(m)$ y
$D_j(V)/m\to\infty$ para $2\le j\le d$.
Fijemos los tipos de rectángulo cuya cantidad dividida por $m$
tiende a infinito, pasando a otra subsucesión para que los demás
aparezcan solo $O(m)$ veces. Para cada $2\le j\le d$ hay alguno
de esos tipos $[a][c]$, $a\le c$, con $a\le j\le a+c-1$.

La suma de una copia de cada tipo así fijado es interior en
$E_b$ al cono de sus histogramas y los patrones de PE para
edades máximas de dos a $b$. Para verlo, empecemos con un tipo
que cubra $j=2$, necesariamente $[2][u]$. Por PCD1 de PE es
interior en el espacio $E_u$ de índices hasta $u$.
Si $u<b$, tomemos un tipo que cubra $j=u+2$.
Tiene $a\le u+2$ y último índice $v=a+c-2\ge u+1$.
Podemos reservar de la suma anterior un múltiplo positivo de
$[2][u]$ por interioridad, tomando el resto en el cono.
Por PA, §5, la suma de ese rectángulo y el nuevo tipo es
interior en $E_v$. Se pueden usar coeficientes positivos
desiguales, tomando la parte común y dejando el sobrante en el
cono. Se repite hasta llegar a $b$. Los tipos no usados se
agregan sin perder la interioridad.

En consecuencia $V$ permite reservar un múltiplo de $[2][b]$
cuyo coeficiente dividido por $m$ tiende a infinito. En efecto
basta restar una pequeña cantidad fija a la suma interior y
multiplicar por el menor de los recuentos de esos tipos.
El resto está en el cono de una lista fija de patrones. En PDC1
de PA tenemos $M=O(m)$. Podemos pues realizar todas las cuentas
de $q$. Esta contradicción termina el caso $d\ge4$.

## 6. Rectángulos de edad máxima dos

En el caso $d=3$ necesitamos regiones grandes de fondo regular
de dos por dos. Además debemos controlar los treses que consume
el borde.

**Bloques.** Se puede marcar cualquier rectángulo con ambos lados
al menos cinco con edad máxima dos, marcas compatibles y ambas
predecesoras de cada marca en el rectángulo. Se admiten también
rectángulos de lados pares y cuadrados de tres por tres.

Los lados pares se cubren con bloques de dos por dos marcando
la esquina superior derecha. En tres por tres se marca además
de la esquina el centro. Cualquier partición en rectángulos de
los tipos resueltos funciona. Las marcas de piezas distintas
distan al menos dos en algún eje y al juntar las piezas no
aumentan las edades.

Todo entero de al menos cinco se parte en sumandos entre cinco
y nueve. Los lados seis permiten el otro lado arbitrario desde
dos, pues se parte en doses y treses y se usan cuadrados.
Para el resto basta la tabla siguiente junto con las dos clases
iniciales. En cada fila del dibujo se dan las abscisas de las
marcas desde cero, leyendo las filas de arriba abajo. Las barras
separan filas y el guion indica fila vacía.

| Ancho | Alto | Dibujo |
|---|---|---|
| 5 | 5 | 14/3/2/14/- |
| 5 | 7 | 14/3/1/4/2/14/- |
| 5 | 8 | 14/3/2/14/3/2/14/- |
| 5 | 9 | 14/3/2/14/3/1/4/13/- |
| 7 | 7 | 136/5/14/36/2/146/- |
| 7 | 8 | 136/5/14/36/15/4/136/- |
| 7 | 9 | 136/5/13/6/25/14/6/135/- |
| 8 | 9 | 147/36/2/147/36/1/47/136/- |

Se verifica fila a fila. Ninguna fila tiene dos posiciones
consecutivas ni la posición cero. Para cada posición $x$ marcada
la fila superior evita $x$ y $x-1$. Para comprobar cobertura,
cada marca de la fila tapa su posición y las dos anteriores.
Las de la fila superior tapan su posición y la anterior y las
de dos filas más arriba solo su posición. En cada fila de la
tabla se cubren todas las posiciones.

**Cambio unitario.** En una región regular de dos por dos,
reemplazar un cuadrado alineado de seis por seis por cuatro
bloques de tres por tres baja de nueve a ocho el número de
marcas. En uno de ocho por ocho, pasar de dieciséis marcas a
diecisiete se consigue con el dibujo
$$
              147/36/25/147/36/25/147/- .
$$
Cumple las mismas reglas de las filas. Ambos cambios mantienen
las edades a lo sumo dos y el déficit cero. Solo importa la
variación de las marcas, porque a esas edades las otras cuentas
quedan determinadas por la de marcas, el área y el déficit.

## 7. El caso $d=3$

Aquí $q_3\to\infty$ y $q_3=O(m)$. Todos los rectángulos del §1
salvo $O(m)$ son de dos por dos. Por ello
$q_0=H/4+O(m)$. Sea $r_o$ la cantidad de rayos de masa impar.
Cada uno contiene al menos un punto de peso mayor que dos.
Cada tal punto está en al menos $e/(k+2)$ transversales y todas
ellas aportan al menos una unidad en edad tres. Cada transversal
se cuenta a lo sumo $k+2$ veces. Así
$$
                         r_o\le (k+2)^2 q_3/e .
$$
Tomemos enteros $L\to\infty$ tan despacio que
$L^2/e\to0$ y $Lm/H\to0$.

**Agrupación de rayos.** Los rayos de masa al menos $L$ quedan
en principio separados. Ordenemos los rayos de masa menor que
$L$ agrupándolos consecutivamente hasta llegar a masa por lo
menos $L$ cada vez. Cada grupo tiene masa menor que $2L$.
Un resto de masa menor que $L$ se incorpora al último grupo
pequeño, que queda de masa menor que $3L$. Si no hubo ninguno,
se une el resto a un solo rayo grande. Siempre hay algún grupo
para esta operación desde cierto término, pues la masa total es
al menos $2(m-1)$ y $L=o(m)$ por $H=O(m^2)$.

Por cada par de grupos diferentes, el tablero tiene un rectángulo
completo de lados iguales a sus masas. En cada lado par se reserva
toda la longitud y en cada impar toda salvo cinco posiciones al
final. El producto de las longitudes reservadas se llena con el
fondo regular de dos por dos. El resto se parte en rectángulos de
lados al menos cinco, válidos por el §6. En total la fracción
perdida en estos recortes es a lo sumo $10/L$.

Las partes internas de los grupos tienen área total $O(Lm)$.
En efecto los grupos formados con rayos pequeños tienen masa
$O(L)$ cada uno. Un eventual grupo con un rayo grande tiene
menos de $L$ de masa adicional. Dentro de cada grupo consideremos
los rectángulos correspondientes a pares de rayos.

* Los de lados pares se cubren sin treses. En un grupo de rayos
  pequeños con alguna masa impar usemos bloques de lados dos y
  tres como en PA, §6. Se gastan a lo sumo $9L^2$ treses por
  grupo, para un total $O(L^2 r_o)=o(q_3)$.
* En el eventual grupo mixto se hace lo mismo entre rayos pequeños,
  con el mismo tipo de cota. Para cada rectángulo entre un rayo
  pequeño y el grande, dividamos el lado menor en doses y treses.
  Frente a un dos dividamos el otro lado en doses y a lo sumo
  un tres. Frente a un tres dividámoslo en treses y a lo sumo
  dos doses. Así hay $O(L)$ bloques no cuadrados por todos los
  rayos pequeños de ese grupo. Los cuadrados de lado dos o tres
  no gastan treses y los no cuadrados gastan a lo sumo uno cada
  uno. Si no hay masas impares usamos solo cuadrados de dos por
  dos. Si hay alguna, $O(L)=o(q_3)$ por la cota sobre $r_o$.

Este fondo tiene déficit cero, edad máxima a lo sumo tres y
$o(q_3)$ celdas de edad tres. El área ocupada por los grandes
rectángulos regulares de dos por dos es $H-o(H)$. Sus dos
dimensiones tienden uniformemente a infinito. Se dispone pues
de una cantidad proporcional a $H$ de cuadrados alineados de
cualquier lado par fijo, con márgenes también fijos. Basta
cuadricular cada rectángulo y omitir bloques parciales y de borde.

Usemos las islas del §4 con márgenes fijos amplios en esos
rectángulos regulares. Al separar los soportes, las marcas y
las edades cerca de sus límites no varían. Realizamos las cuentas
exactas desde tres con $O(m)$ islas. Como cada isla ocupa área
acotada y el fondo era regular salvo en $o(H)$ celdas, la cuenta
de marcas difiere de la pedida en $o(H)$. Con los dos cambios
unitarios del §6 en cuadrados regulares aún disponibles se
corrige esa diferencia. Los cambios se hacen lejos de las islas
y del resto del tablero, en zonas con edad máxima dos. Sus
márgenes garantizan que no acortan ningún camino desde celdas
de mayor edad. El área y el déficit fijan entonces las cuentas
de uno y dos.

Esto da la última contradicción y prueba ICD1.

## 8. Alcance y comprobaciones

La constante no es explícita. El argumento no resuelve por sí
solo el caso de pocos dobles ni admite unitarios fuera de $p$.
El [control auxiliar](control_incidencias_con_dobles.py) y el
[registro](incidencias_con_dobles.log) comprueban las piezas y
las construcciones finitas de triángulos y rectángulos. La prueba utiliza los dibujos
exhibidos y no depende de una búsqueda exhaustiva.
