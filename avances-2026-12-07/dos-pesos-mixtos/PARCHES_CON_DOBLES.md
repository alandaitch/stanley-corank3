# Parches con dobles

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado con borde

Usamos un tablero finito no vacío en el cuadrante entero no negativo,
cerrado hacia abajo y hacia la izquierda. Sea $G$ una cota para el
ancho y el alto. Se marcan algunas celdas. Se avanza un paso hacia
arriba o hacia la derecha. La edad es la distancia mínima a una
marca alcanzable. Exigimos edades finitas y llamamos $p$ a su
histograma, empezando en cero. Para cualquier histograma $v$ ponemos
$$
        \delta(v)=2v_0-v_1,\qquad v_{>b}=\sum_{j>b}v_j,\qquad
        v_{\le b}=(v_0,\ldots,v_b).
$$
El primer número mide el déficit en las dos predecesoras de cada
marca. Siempre es no negativo. Usaremos
[Períodos](PERIODOS_CON_DOBLES.md) y la notación $E_b$, $[a]$ de
esa nota. Escribimos $R_b=[2][b]$.

**Teorema PDC1.** Fijemos $b\ge3$ y una lista finita de patrones
periódicos compatibles de edad a lo sumo $b$. Hay una constante
$C$ que solo depende de estos datos y permite la siguiente
construcción.

Se da una marcación de fondo con histograma $p$. Se pide otro
histograma $z$ de enteros no negativos de la misma área, tal que
$$
 \delta(z)\ge\delta(p),\qquad z_{b+1}\ge p_{b+1},\qquad
 z_j=p_j\quad(j>b+1).
$$
Se da también un vector real $V$ que es suma de un múltiplo
$\lambda R_b$ y una combinación no negativa de los histogramas
de la lista. Pongamos
$$
    M=G+\delta(z)+z_{>b}+\|z_{\le b}-V\|_\infty .
$$
Si $\lambda\ge CM$, se puede marcar el mismo tablero con
histograma $z$.

En particular se permiten defectos y edades altas localizados en
el borde o en el interior. No se requiere ninguna cota para la
mayor edad del fondo. En el §5 reemplazamos la condición sobre
$R_b$ por dos condiciones sobre rectángulos. El §6 da la aplicación
a transversales.

## 2. Cambios enteros sin alterar el área ni el déficit

Sean $e_j$ los vectores unitarios. Mostraremos que todas las
variaciones enteras de área cero en $E_b$ se obtienen con cambios
locales de ambos signos en una lista fija de patrones periódicos.

En el plano marquemos todas las diagonales $x-y=c$ para ciertos
valores enteros de $c$. Los saltos entre valores consecutivos
repiten una lista cíclica de enteros entre tres y $2b-1$.
Las marcas son compatibles y la edad es la distancia al valor
marcado más próximo. Para $2\le i\le b$ usemos primero saltos
constantes $2i-1$. El borrado de una sola marca cambia el
histograma en
$$
                   D_i=-e_0-2e_1-e_2+4e_i .                        \tag{1}
$$
En efecto, en las semirrectas axiales a distancia anterior $d$ entre
cero e $i-1$ la nueva edad es $\min(d+2,2i-1-d)$. Los desplazamientos
con ambas coordenadas positivas no usan esa marca en un camino más
corto, pues encuentran otra antes en la misma diagonal. Contamos el
origen una vez y las distancias positivas dos veces. Para $i=2$
resulta $D_2=-e_0-2e_1+3e_2$.

Para $3\le i\le b$ alternemos saltos $2i-2$ y $2i-1$.
En el lado del salto par la distancia $i-1$ ya estaba empatada.
Al borrar la marca ese último sitio mantiene la edad $i-1$.
Para $d\le i-2$ se sigue llegando en $d+2$ pasos o menos y la
fórmula $\min(d+2,2i-2-d)$ coincide con la del salto impar.
El otro lado no cambia respecto del cálculo de (1). La variación
es por tanto
$$
                     D'_i=D_i+e_{i-1}-e_i .                        \tag{2}
$$
Solo cambian celdas de edad final a lo sumo $i$.

En cada tipo de patrón podemos repetir la opción de borrar en
una subretícula de período suficientemente grande en los ejes.
Elegimos lados múltiplos de los períodos del patrón y mayores que
$10(b+2)$. Los discos de radio $2(b+2)$ alrededor de las opciones
no se tocan. En cada disco de influencia se ve como máximo una
opción y sobreviven todos los caminos de longitud a lo sumo $b$
usados para el cambio local. Para disponer de ambos signos
doblamos un período y realizamos inicialmente solo una de cada
dos opciones, alternando en la primera dirección. Usar la otra o
deshacer la realizada permite cualquiera de los dos signos.
Quedan patrones periódicos compatibles de edad a lo sumo $b$.

Sea $v$ una variación entera de área cero en $E_b$. Con $D_2$ y
su opuesto se anulan las coordenadas cero y uno. A continuación
se usan $D'_i-D_i=e_{i-1}-e_i$ con cualquier signo, desde $i=b$
hasta $i=3$. La coordenada dos queda nula por el área total.
Así basta a lo sumo $K_b\|v\|_\infty$ cambios elementales para
una constante $K_b$. Por ejemplo se puede tomar $10(b+1)^2$,
pues cada paso de la segunda parte mueve la suma de una cola
de a lo sumo $b$ coordenadas originales.

## 3. Dos operaciones adicionales

En cada caso se parte de una retícula rectangular de marcas y se
dejan opciones periódicas bien separadas, como en el §2, todas
sin usar al comienzo.

* **Aumentar el déficit en uno.** Para marcas en $2\mathbb Z
  \times3\mathbb Z$ se agrega la marca $(0,1)$ por encima de la
  del origen. Esa posición tenía edad dos. Ninguna de las dos
  predecesoras estaba a edad uno. Una ya era marca y la otra pasa
  a edad uno. La cuenta de edad uno aumenta en uno, al igual que la de
  marcas. El déficit aumenta en uno.
* **Aumentar en uno la cuenta de edad $b+1$.** Para marcas en
  $2\mathbb Z\times(b-1)\mathbb Z$ se borra la del origen.
  Exactamente las celdas del rectángulo
  $\{-1,0\}\times\{2-b,\ldots,0\}$ la tenían por destino más
  próximo. Sus edades aumentan en dos al pasar al siguiente
  múltiplo horizontal o vertical, pues $\min(2,b-1)=2$.
  La mayor edad inicial en ese rectángulo era $b-1$ y se daba
  en una sola celda. La compatibilidad se conserva.

Cada operación cambia un número acotado en función de $b$ de
celdas. No introduce edades mayores que $b+1$.

## 4. Paso al tablero

**Reserva.** Trabajamos con histogramas de área uno cuando
hablamos de proporciones. Por PCD1, $R_b/(2b)$ es interior en
la sección de área uno en $E_b$ de una envolvente convexa finita.
Ampliemos esa lista con los patrones de los §§2–3 y los del
enunciado. Hay una expresión de $R_b/(2b)$ como combinación
convexa con una proporción positiva fija para cada patrón de
los §§2–3. Basta restar proporciones positivas suficientemente
pequeñas de todos ellos y volver a normalizar. El resto sigue
en la envolvente por interioridad.

Sea $H$ el área del tablero. La masa total $\sum_{j=0}^b V_j$
difiere de $H$ en a lo sumo $(b+2)M$. Además es al menos
$2b\lambda$. Tomando $C$ suficientemente grande, la razón de
$H$ a esa masa está entre $1/2$ y dos. Multipliquemos $V$ por
la razón. El cambio de cada cuenta es a lo sumo $(b+2)M$.
Repartamos el área $H$ según la combinación normalizada así
obtenida, desarrollando la parte correspondiente a $R_b$ como
se acaba de indicar. Cada patrón reservado dispone de un área
al menos $c\lambda$ para cierto $c>0$ fijo.

**Cortes y sitios protegidos.** Asignemos los patrones a franjas
verticales consecutivas, incluyendo los de área asignada cero
si hace falta. Cortemos en la primera frontera de columna en que
el área acumulada alcance la suma asignada hasta esa franja.
Cada error de área es a lo sumo $2G$.

En el fondo, cada marca emite dos incidencias hacia sus
predecesoras inmediatas. Contemos como malas las que salen del
tablero, las que terminan en una marca y todas las que llegan
por duplicado a una celda sin marca. Hay a lo sumo $2\delta(p)$
incidencias malas. En efecto cada incidencia de los dos primeros
tipos cuesta una unidad de déficit y cada pareja del último tipo
cuesta otra unidad. Protejamos todas las marcas que las emiten
y sus predecesoras en el tablero. Protejamos además todas las
celdas de edad mayor que $b$ en el fondo. Son en total $O(M)$
celdas, con constante absoluta.

Sea $S$ la unión de esos sitios, las celdas del borde del tablero
y las de ambos lados de los cortes de franja. Tomamos como borde
las celdas con algún vecino axial fuera del tablero. Entonces
$|S|=O(M)$, pues en cada fila y cada columna hay a lo sumo dos
extremos y el número de patrones es fijo. En lo que sigue usamos
distancia de la norma del máximo en el plano. Cada vecindad de
radio fijo de $S$ tiene $O(M)$ celdas. Las constantes pueden
depender de los patrones y de $b$, pero son independientes de
$C$, del tablero y del objetivo.

**Pegado.** Tomemos $L=10(b+2)$. A distancia a lo sumo $L$ de
$S$ conservamos las marcas del fondo. A distancia mayor que
$L+2$ copiamos el patrón de la franja correspondiente. Dejamos
sin marcas las posiciones intermedias. Los únicos conflictos
de compatibilidad están en el fondo protegido, sin cambios.
Ninguna marca nueva pierde una predecesora en el borde.

Si una celda de edad inicial a lo sumo $b$ ha quedado sin marca
alcanzable a distancia a lo sumo $b$, está a distancia mayor
que $L-b$ de $S$ y a lo sumo $L+2+b$. En efecto, más adentro
del fondo conserva un camino inicial y más adentro de la copia
tiene un camino del patrón. Para cada tal celda todavía sin
cubrir, añadamos una marca un paso arriba y uno a la derecha.
La posición y sus seis vecinas prohibidas son alcanzables desde
la celda en a lo sumo tres pasos. Por $b\ge3$ ninguna está
marcada. La nueva marca tiene ambas predecesoras en el tablero.
Esta operación no estropea ninguna cobertura.

Se conserva exactamente $\delta(p)$, ya que todas las incidencias
malas conservan sus entornos y ninguna se crea. También se
conservan las edades iniciales mayores que $b$. Para verificar
esto último, sus celdas siguen sin marca. Toda sucesora inmediata
que inicialmente tenía edad a lo sumo $b$ conserva su edad,
por la protección en radio mayor que $b+1$. En las demás
sucesoras se aplica inducción desde las diagonales superiores,
usando la regla de uno más el mínimo de las edades disponibles.
Esto también conserva la finitud de las edades.

**Corrección.** A distancia mayor que $L+3+3(b+2)$ de $S$ las
edades coinciden con las periódicas. Partamos el plano de cada
patrón en bloques de sus períodos rectangulares, agrandados si
hace falta para incluir las dos opciones del §2. Descartemos los
bloques que tocan la zona excluida o que salen del tablero o de
la franja. Se pierden $O(M)$ celdas dentro del tablero, pues los
bloques tienen diámetros fijos. Los bloques enteros dan las
proporciones previstas. En las cuentas hasta $b$ el error respecto
de $z$ es por tanto $O(M)$. Además quedan en cada patrón reservado
al menos $c'\lambda-O(M)$ opciones de cada signo requerido para
su operación, para cierto $c'>0$ fijo. Sus zonas de influencia
no se tocan, tampoco entre franjas.

Apliquemos primero las dos operaciones del §3 cuantas veces pidan
las diferencias $\delta(z)-\delta(p)$ y $z_{b+1}-p_{b+1}$.
Se necesitan a lo sumo $M$ operaciones y el error en las cuentas
hasta $b$ sigue siendo $O(M)$. Ahora el error tiene área cero,
es entero y pertenece a $E_b$. Por el §2 se corrige con $O(M)$
cambios. Basta elegir desde el principio $C$ de modo que las
reservas $c'\lambda-O(M)$ cubran todas estas cotas. Los argumentos
que dan las constantes usaron solo la lista fija y $b$. Esto
prueba PDC1.

## 5. Dos tipos de rectángulos

**Corolario PDC2.** Tomemos los datos de PDC1 con $V$ una
combinación no negativa de rectángulos $[a][c]$ con
$2\le a\le c$ y $a+c\le b+2$. Supongamos que entre ellos hay
dos tipos
$$
       [2][d],\quad [a][c],\qquad a+c=b+2,\qquad a\le d+2 .         \tag{3}
$$
Si cada uno tiene coeficiente al menos $C_b M$, basta para
obtener el histograma pedido. Si coinciden se exige una sola
vez esa cota.

Cada rectángulo es el histograma de una retícula rectangular
compatible. Tomemos todos esos patrones y las listas de PCD1
para las edades máximas de dos a $b$, rellenando con ceros.
La suma de los dos tipos de (3) es interior al cono en $E_b$.
En efecto, sea $w$ no positivo en ese cono y nulo en la suma.
Es nulo en ambos tipos. Normalicemos $w_1=0$. Por PCD1 para
$d$ tenemos $w_0=\cdots=w_d=0$. Si $d=b$ terminamos.
Los ciclos $C_i$ de Períodos dan
$P_i=\sum_{j=0}^i w_j\le0$.

Sean $v_j$ los coeficientes de $[a][c]$, con $v_{b+1}=0$.
Son crecientes hasta $a-1$, constantes hasta $c-1$ y
estrictamente decrecientes desde $c-1$ hasta $b+1$. En
$$
                  0=w\cdot v=\sum_{i=0}^b P_i(v_i-v_{i+1})
$$
cada crecimiento multiplica una suma nula pues $a-2\le d$.
Los demás términos son no positivos. Por tanto $P_i=0$ para
$c-1\le i\le b$. Esto incluye $b-1$ y $b$ porque $a\ge2$.
En consecuencia $w$ es nulo en $C_{b-1},C_b$ y en $R_b$.
Por PCD1 para $b$ es nulo en todo $E_b$.

Por interioridad se puede restar de la suma un múltiplo
positivo fijo de $R_b$ sin salir del cono. Si los tipos
coinciden se usa la mitad de la suma. Hay finitas posibilidades
para (3). PDC1 prueba el corolario con una constante que depende
solo de $b$.

**Alcance de (3).** La condición $a\le d+2$ es exacta para que la
suma de esos dos tipos sea interior en el cono indicado. En efecto
para cualquier patrón se tiene
$$
                       \frac{q_j}{j+1}\ge\frac{q_{j+1}}{j+2}.        \tag{4}
$$
Asignemos cada celda a su primera marca alcanzable, eligiendo
entre las de menor distancia la de menor abscisa. Para cada marca
el conjunto de los desplazamientos no negativos desde las celdas
asignadas hasta ella es cerrado hacia abajo en ambas coordenadas.
Si en un camino mínimo hubiera una marca preferida desde una
celda intermedia, se la habría preferido también desde la inicial.
La regla conmuta con las traslaciones y se puede sumar sobre las
marcas de un período, contando todos sus desplazamientos en el
plano.

Para un solo conjunto cerrado hacia abajo, elijamos un
desplazamiento uniforme entre los $j+2$ de suma $j+1$ del
cuadrante. Restemos uno de una coordenada elegida con probabilidad
proporcional a su valor. Cada desplazamiento de suma $j$ tiene
probabilidad $1/(j+1)$ de resultar, al sumar los aportes de sus
dos sucesores. La pertenencia al conjunto antes de la resta
implica la pertenencia después. Esto da (4) al sumar.

Si $a>d+2$, en (4) con $j=d+1$ el primer rectángulo tiene
ceros en ambos lados y el segundo da igualdad en su tramo inicial.
En cambio $C_b$ da desigualdad estricta. La suma está en una cara
propia. Esta observación solo limita el argumento por interioridad.

## 6. Aplicación a un punto de la geometría

Sea $N$ un matroide sin lazos de rango tres. En su simplificación
cada punto tiene como peso el tamaño de su clase paralela.
Fijemos un punto $p$ y llamemos transversales a las rectas que
evitan $p$. Los rayos son las rectas por $p$ sin ese punto.
Contamos también las rectas de dos puntos. Sea $G$ la masa total
fuera de $p$.

**Corolario PDC3.** Supongamos pesos al menos dos fuera de $p$
y masa transversal a lo sumo $b+2$, con $b\ge3$. Ordenemos los
pesos de cada transversal como $a_1,\ldots,a_l$, en cualquier
orden elegido para esa recta. Reunamos los rectángulos
$$
                     [a_i][a_{i+1}+\cdots+a_l]\quad (i<l)
$$
de todas las transversales y ordenemos los lados de cada uno.
Si aparecen los dos tipos de (3) al menos $C_b G$ veces cada
uno, el vector $h$ de independientes de $N^*$ es una O-sucesión
pura. Por ejemplo basta que haya al menos $C_b G$ transversales
de masa $b+2$ que contengan un punto de peso dos. En ese caso se
pone ese punto primero y coinciden los dos tipos.

En efecto, por [Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2, basta
realizar la suma de esos histogramas en el tablero de franjas
dadas por las masas de los rayos, cada una de altura igual a la
suma de las posteriores. Las dimensiones son a lo sumo $G$.
El tablero se divide en rectángulos cuyos lados son masas de
dos rayos distintos. Partamos cada lado en trozos de dos y tres.
En cada bloque marquemos la esquina superior derecha y, solo en
los de tres por tres, también el centro. Las edades son a lo sumo
tres incluso contando solo caminos internos a cada bloque.
Cada marca tiene sus dos predecesoras en el bloque. Las marcas
del mismo bloque son compatibles y las de bloques distintos
distan al menos dos en algún eje, pues ambas coordenadas de
cada marca están después de la primera posición del bloque.
Este fondo tiene déficit cero. El objetivo $z=V$ también lo
tiene. Resulta $M=G$ y se aplica PDC2.

## 7. Alcance y control

Los umbrales se dan por existencia. La hipótesis de abundancia
de (3) deja casos abiertos, aun con pesos exteriores al menos dos.
Los cambios de los §§2–3 y la corrección del error son enteros.

[Control auxiliar](control_parches_con_dobles.py) y
[registro](parches_con_dobles.log). Las comprobaciones ilustran
las operaciones locales y el pegado en tableros finitos.
No se usan para establecer los cuantificadores de la prueba.
