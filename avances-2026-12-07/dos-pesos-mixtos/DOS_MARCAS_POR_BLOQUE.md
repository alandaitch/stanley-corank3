# Dos marcas por bloque y el borde del tablero de rayos

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Objetivo

Sean $a\ge2$ y $D\ge2a-2$ enteros. Marcamos celdas de un
tablero finito. La edad cuenta la menor cantidad de pasos arriba
o a la derecha para llegar a una marca. Para una marca $p$
llamamos triángulo inicial al conjunto
$$
                 p-\{(i,j):i,j\ge0,\ i+j<a\}
$$
con coordenadas enteras. Una marcación será admisible si todas
las edades son a lo sumo $D$ y los triángulos iniciales son
disjuntos y están contenidos en el tablero. Equivale a la cota
de edad y a que su histograma $q$ cumpla
$q_j=(j+1)q_0$ para $0\le j<a$. En efecto esas igualdades piden
que todas las predecesoras a cada distancia menor que $a$ se
cuenten sin pérdidas ni repeticiones.

Al juntar piezas disjuntas con marcaciones admisibles se
conserva la admisibilidad. Las edades pueden bajar por
contacto entre piezas. Las cuentas hasta $a-1$ no cambian
porque los triángulos iniciales de cada pieza siguen dentro
de ella.

El §2 prueba que todo rectángulo de lados suficientemente
grandes admite una marcación incluso para $D=2a-2$.
El §3 da piezas para variar las igualdades iniciales.
El §4 aplica los rectángulos al borde de la escalera de
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT. El §5 permite
reservar cuadrados de lado fijo en una cuadrícula común.
Estos resultados por sí solos no prescriben las demás
frecuencias.

## 2. Dos marcas

**Lema DMB1.** Para todo $a\ge2$ existe $N=N(a)$ tal que
cualquier rectángulo de ancho y alto al menos $N$ admite una
marcación con los triángulos iniciales indicados y edad máxima
a lo sumo $2a-2$.

En un cuadrado de lado $a$ basta marcar la esquina superior
derecha. Para $r,s\ge1$ con $r+s=a$ tomemos el rectángulo de
ancho $a+r$ y alto $a+s$, con coordenadas desde cero.
Marquemos
$$
                       (a-1,a-1),\quad(a+r-1,a+s-1).
$$
Los triángulos están dentro y son disjuntos, pues las marcas
están ordenadas y distan $a$ pasos. El cuadrado inicial de lado
$a$ se dirige a la primera marca. El resto es la unión de una
franja derecha de ancho $r$ y una superior de alto $s$,
dirigidas a la segunda. Ambas franjas tienen suma de lados
$2a$ y dan la cota de edad. En el bloque aislado resulta el
polinomio
$$
         [a]^2+[a+r][a+s]-t^a[a]^2=2[a]^2+t^a[r][s],
               \qquad [u]=1+t+\cdots+t^{u-1}.                       \tag{1}
$$
Para la resta se quita del rectángulo completo la cuenta que
tendría el cuadrado inicial si solo se usara la segunda marca.
La igualdad se comprueba multiplicando por $(1-t)^2$.

### Aritmética de los tamaños

Usamos el siguiente criterio suficiente. Sea $\mathcal T$ una
lista finita de tipos de rectángulos de lados enteros positivos.
Si para cada par de primos $p,q$ hay un tipo $(u,v)$ con
$p\nmid u$ y $q\nmid v$, todo rectángulo suficientemente grande
en ambas dimensiones se parte en piezas de la lista.

Para probarlo, basta tomar los primos $p$ que dividen el
producto de los anchos, incluyendo un primo cualquiera si ese
producto es uno. Para cada uno retengamos los tipos cuyo ancho
no es múltiplo de $p$. Sus alturas tienen máximo común divisor
uno, por la condición sobre $q$. Denotemos por $W_p$ el mínimo
común múltiplo de sus anchos. Una franja de ancho $W_p$ puede
tener cualquier altura suficientemente grande. En efecto se
puede apilar una fila de cualquier altura de la lista retenida
y todo entero suficientemente grande es suma de esas alturas.
Para esta última afirmación, módulo una de las alturas, las
sumas no negativas forman un subgrupo por finitud y generan
todos los residuos por el máximo común divisor. Basta tomar un
representante en cada residuo y luego añadir copias de la altura
elegida. Los $W_p$ a su vez tienen máximo común divisor uno,
pues cada divisor primo posible se excluyó en su propia franja.
Se aplica el mismo argumento a los anchos y se juntan franjas
de la altura solicitada. Esto prueba el criterio.

Para $a\ge3$ bastan el cuadrado y los tipos de (1).
Si ninguno de los primos divide $a$ sirve el cuadrado.
Por simetría supongamos $p\mid a$. Con $r=1$ o $r=a-1$ los
anchos son ambos coprimos con $p$ y las alturas son $2a-1$ y
$a+1$. Solo podrían fallar ambas por $q=3$ y $a\equiv2\bmod3$.
Entonces $a\ge5$. Si $p$ es impar usemos $r=2$.
Si $p=2$ usemos $r=3$. En ambos casos $p\nmid a+r$ y
$3\nmid 2a-r$. Concluimos por el criterio.
Para $a=2$ sirve [Incidencias con dobles](INCIDENCIAS_CON_DOBLES.md),
§6, donde se da $N=5$. Esto prueba DMB1.

## 3. Modificar las cuentas de edades menores que $a$

**Lema DMB2.** Para cualquier entero $1\le u<a$ hay una pieza
con dos marcas en la que los triángulos iniciales están dentro
y el histograma cumple
$$
              (j+1)q_0-q_j=(j+1-u)_+\quad(0\le j<a).
$$
En el rectángulo de ancho $a+u$ y alto $a$ se marcan
$(a-1,a-1)$ y $(a+u-1,a-1)$. La parte izquierda de ancho $a$
y la derecha de ancho $u$ dan $[a]^2+[u][a]$ y verifican la
cota $2a-2$ de edad máxima. La pérdida viene de la superposición
de los triángulos de estas dos marcas. Al juntar tales piezas y
bloques admisibles, los déficits indicados se suman exactamente.
Ningún triángulo inicial alcanza otra pieza.

En particular se puede imponer un número cualquiera de estos
cambios en cuadrados disjuntos de lado fijo suficientemente
grande. Elijamos $P$ grande de modo que $P-a$ sea múltiplo de
todos los enteros entre $a$ y $2a-1$. Se pone la pieza en la
esquina inferior izquierda del cuadrado y se prolonga encima
hasta el borde con copias del bloque de (1) para $r=u$.
La altura de la prolongación es $P-a$, múltiplo de $2a-u$.
El resto es un rectángulo de lados $P-a-u$ y $P$, al que
se aplica DMB1. Para no introducir déficit se usa el cuadrado
original cubierto con cuadrados de lado $a$.

## 4. La escalera de rayos

Sea $g_1,\ldots,g_l$ una lista de masas enteras de rayos.
El tablero de CT se obtiene poniendo franjas de esos anchos
y de alturas iguales a las sumas de las masas posteriores, en
el orden que se elija. Escribimos $G=\sum g_i$ y
$E=G-\max g_i$. Una lista de rayos consecutivos se llama
grupo. El tablero es unión disjunta de las escaleras internas
de los grupos y un rectángulo de sus masas por cada par de
grupos distintos. En efecto el tablero se puede representar
por los pares de posiciones de la lista de $G$ unidades cuyo
primer rayo precede estrictamente al segundo. En el segundo
eje se invierte el orden de las posiciones.

**Teorema DMB3.** Fijemos $a,D$ como en el §1 y un entero $P$
suficientemente grande en función de $a$. Sea
$h=\lfloor(D+2)/2\rfloor$. Consideremos una sucesión de listas
con todas las masas al menos $a$ y $E\to\infty$. Llamemos
excepcionales a las masas que no son suma de enteros del
intervalo $[a,h]$ y sea $z$ su cantidad. Si $z=o(E)$, desde
cierto término existe un orden de los rayos y una marcación
admisible. Además se puede reservar una familia de cuadrados
disjuntos de lado $P$ de una misma cuadrícula, que cubran
todo salvo $O_{a,D,P}(G+z^2)$ celdas. En cada uno se puede
usar cualquier marcación admisible propia, manteniendo la
admisibilidad en todo el tablero. En particular, si $a$ divide
$P$, se pueden llenar todos ellos con el patrón regular de
cuadrados de lado $a$.

La condición $z=o(E)$ se puede debilitar. En la demostración
solo hay que contar las masas excepcionales menores que la
constante $U$ que se fija a continuación. Se puede también
reservar para el final un rayo de masa máxima si esta es al
menos $U$.

### Preparación

Tomemos $P\ge N$ de DMB1, aumentando $N$ si hace falta para
que $N\ge a$. Sea $T$ un múltiplo común de los enteros desde
$a$ hasta $2a-1$. Para cada $g\ge a$ un rectángulo de ancho
$g$ y altura múltiplo de $T$ admite la marcación requerida.
En efecto $g$ se parte en sumandos entre $a$ y $2a-1$. En
ancho $a$ se apilan cuadrados y en ancho $a+r$ se apilan los
bloques del §2 de altura $2a-r$. Fijemos
$$
                           U=10(P+N+T).
$$

Dejamos como grupos individuales los rayos de masa al menos
$U$. Entre los menores apartamos los excepcionales. Con los
demás formamos grupos acumulando masas hasta llegar a $U$
cada vez. Quedan de masa menor que $2U$. Si sobra un resto
de masa menor que $U$, se incorpora al último grupo de estos
si existe. En caso contrario se aparta con los excepcionales,
conservando los rayos por separado. Cada grupo formado tiene
una escalera interna que se puede marcar. En los individuales
es vacía. En los demás, de masa menor que $3U$, cada rectángulo
entre dos rayos se divide en bloques de lados en $[a,h]$.
Se marca la esquina superior derecha de cada bloque. La cota
de edad es $2h-2\le D$ y los triángulos quedan dentro.

Los rayos apartados son $O(z+1)$ y de masa total $O(z+1)=o(E)$.
En los grupos ya formados, la suma de masas salvo el mayor
es al menos $E-o(E)-3U$. En efecto, el mayor es un rayo o
tiene masa menor que $3U$. En particular hay dos o más grupos.

### Absorción de los rayos apartados

Ordenemos los grupos por masa creciente y hagamos parejas desde
el mayor hacia el menor, dejando en su caso el más pequeño solo.
En una pareja de masas $A\le B$ pongamos el primer grupo a la
izquierda y el de masa $B$ a la derecha. Permitimos intercalar
entre ambos hasta
$$
                   \left\lfloor\frac{B-N}{N+T}\right\rfloor
$$
rayos apartados. Es suficiente en total porque la suma de los
$B$ es al menos la mitad de la masa agrupada salvo el eventual
grupo suelto, y la capacidad de cada pareja es al menos
$B/(2(N+T))$. El grupo suelto, si existe, es de masa a lo sumo
la mayor. Esto permite distribuir todos los apartados. Una
pareja sin inserciones puede dejarse como dos grupos distintos.
En una con inserciones se reúnen todos en un grupo nuevo.
Si se prescribió para el final un rayo de masa máxima que es un
grupo individual y también es uno de los grupos de mayor masa,
lo ponemos como miembro derecho de la última pareja.

Si su grupo individual no es uno de los mayores, la masa del
rayo prescrito es menor que $3U$. Se lo excluye antes
del emparejamiento y se lo agrega solo al final. Se pierde una
masa acotada y la cota anterior de masa salvo el mayor disminuye
a lo sumo en $3U$. Por tanto sigue habiendo capacidad suficiente.

Consideremos una pareja que recibe $t$ rayos de masas
$g_1,\ldots,g_t<U$. Las dos escaleras internas de los grupos
de masas $A,B$ se dejan intactas. La parte que hay que llenar
tiene una primera franja de ancho $A$ y alto
$H_0=B+\sum_{j=1}^t g_j$, seguida de las franjas de anchos
$g_i$ y altos $H_i=B+\sum_{j>i}g_j$. Podemos separar a la
izquierda un rectángulo de ancho $A-N$ y alto $H_0$ por DMB1.
Al resto de la primera franja, de ancho $N$, le iremos uniendo
las franjas siguientes.

Empecemos con $Y_0=H_0$. En el paso $i$ tenemos sin llenar el
rectángulo de ancho $N+\sum_{j<i}g_j$ y alto $Y_{i-1}$.
Tomemos $b_i$ igual al menor múltiplo no negativo de $T$ tal
que $Y_i=H_i-b_i\le Y_{i-1}-N$. Llenemos la parte superior
de la nueva franja, de alto $b_i$, por la regla de $T$ si es
positiva. En el rectángulo anterior llenemos la parte entre
las alturas $Y_i$ y $Y_{i-1}$ por DMB1. Se puede porque ambos
lados son al menos $N$. Lo pendiente es de nuevo un rectángulo.
En todo momento
$$
         Y_i\ge \min(H_i,Y_{i-1}-N-T)\ge B-i(N+T)\ge N .
$$
La última desigualdad viene de la capacidad de la pareja.
Por tanto al final se puede llenar el rectángulo pendiente por
DMB1. Así están resueltas las escaleras internas de los grupos
nuevos. Las partes entre grupos distintos son rectángulos con
ambos lados al menos $U$.

En el caso de una pareja con inserciones, los pasos intermedios
entre $Y_0$ y $Y_t$ usan un área $O(t^2)$, pues el ancho es a
lo sumo $N+tU$ y la altura a lo sumo $t(U+N+T)$. Los otros dos
rectángulos, el de la izquierda y el último pendiente, tienen
suma de perímetros $O(A+B+t)$. Estas cuentas se usarán en el
apartado siguiente.

## 5. Cuadrícula común

Tomemos la cuadrícula de paso $P$ en las dos copias de la lista
de $G$ posiciones, con origen antes de la primera posición.
La inversión en el segundo eje se aplica a la cuadrícula junto
con todas las piezas.

En cualquier rectángulo de lados al menos $N$ se puede reservar
su interior alineado con esta cuadrícula, perdiendo a lo sumo
$O_P(1)$ veces su perímetro. Si algún lado es menor que $6P$,
se usa DMB1 sin reservar nada. En otro caso se separa en cada
extremo de cada eje una banda de ancho entre $P$ y $2P$,
dejando los dos extremos interiores en líneas de la cuadrícula.
Los rectángulos de la periferia admiten DMB1, y el central se
divide en cuadrados de lado $P$.

En el interior de cada grupo final, apliquemos esta observación
a los dos rectángulos grandes de cada pareja con inserciones.
Las escaleras de los grupos individuales iniciales eran vacías
o tenían masa acotada por $3U$. Su área total es $O(G)$.
Los pasos intermedios de las parejas gastan en total
$O(\sum t^2)=O((z+1)^2)$. Por la cota de perímetros del §4,
en todos los interiores de grupos finales se pierde a lo sumo
$O(G+z^2)$.

Para las regiones entre grupos hay que evitar sumar el perímetro
de cada par de grupos por separado. Dividamos la lista de $G$
posiciones de la siguiente manera, en ambas copias.

* En cada frontera $s$ entre grupos finales reservemos el
  intervalo de extremos
  $P\lfloor s/P\rfloor-P$ y $P\lfloor s/P\rfloor+2P$.
  Las posiciones se representan por intervalos unitarios
  semiabiertos y la frontera es la suma de masas hasta ella.
  Las dos partes de este intervalo están en grupos adyacentes
  y miden entre $P$ y $2P$.
* Al final de la lista separemos también el intervalo desde
  $P\lfloor G/P\rfloor-P$ hasta $G$. Cada tramo entre intervalos
  sucesivos, incluida la parte inicial, es otro intervalo de
  la partición.

No hay solapamientos porque los grupos finales tienen masa al
menos $U$. Todos los intervalos tienen longitud al menos $P$,
y todos salvo posiblemente el último están alineados en ambos
extremos. Cada grupo corta a lo sumo tres intervalos.

Para dos intervalos en orden estricto y sin grupo común, su
producto se llena con cuadrados de lado $P$, excepto si uno es
el intervalo final, en cuyo caso usamos DMB1 con pérdida total
$O(PG)$. Para dos intervalos con un grupo común, admitiendo ahora
dos copias del mismo intervalo, se separan las porciones de cada
grupo. Solo hay que cubrir los productos de porciones de grupos
distintos en orden creciente, porque las partes del mismo grupo
ya se trataron. Los productos pendientes tienen lados al menos
$P$ y se resuelven con DMB1. En cada uno al menos un lado mide
a lo sumo $3P$, pues se usa al menos un intervalo que cruza una
frontera. El área total es $O_P(G)$. En efecto, cada intervalo
corta a lo sumo dos grupos y cada uno de esos grupos corta a lo
sumo tres intervalos. Así cada longitud se usa como lado mayor
un número acotado de veces. Esto termina la prueba de DMB3.

## 6. Cuándo el error es lineal

Consideremos el tablero de CT para un punto $p$. Supongamos que
cada punto exterior tiene peso al menos $a$ y que las masas de
las transversales están acotadas por una constante fija.
Los rayos tienen masas $g_i$. Sea $q$ la suma de los histogramas
$T_L$ de CT, §2. Supongamos que $q_{D+1}=O(G)$.

Un rayo excepcional tiene un punto de peso mayor que $h$,
pues de lo contrario sus pesos ya darían la partición requerida.
Elijamos uno por rayo excepcional. Dos elegidos están en rayos
distintos y determinan una transversal de masa al menos $2h+2$,
que es al menos $D+3$. Cada una de esas transversales aporta
al menos una unidad en el índice $D+1$, y contiene un número
acotado de pares. Por tanto $\binom z2=O(G)$ y $z^2=O(G)$.

En particular, si $E/\sqrt G\to\infty$, se aplica DMB3 con
pérdida $O(G)$. Este argumento proporciona un fondo admisible
para reservar regiones de trabajo. Todavía no garantiza el
histograma exacto requerido en CT.

## 7. Control auxiliar

[Programa](control_dos_marcas_por_bloque.py) y
[registro](dos_marcas_por_bloque.log). Se comprueban los bloques,
el criterio aritmético en una lista de parámetros y el recorrido
de alturas de las parejas con inserciones. La prueba es a mano.
