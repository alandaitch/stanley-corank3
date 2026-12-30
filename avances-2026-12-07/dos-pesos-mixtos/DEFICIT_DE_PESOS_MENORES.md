# Déficit de pesos menores en el tablero de un punto

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Fijemos enteros $a\ge2$, $D\ge2a-2$ y una cota constante
para la masa de las transversales de un punto $p$ como en
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §2.
La masa suma los pesos de los puntos, dados por las
multiplicidades de las clases paralelas en la simplificación
del dual de rango tres. Las transversales son las rectas que
evitan $p$. Los rayos son las rectas por $p$ sin ese punto.
Incluimos las rectas de dos puntos y trabajamos solo con los
puntos distintos de $p$.

Consideremos una sucesión de tales datos. Sean $G$ la masa total
de trabajo y $E$ la menor masa fuera de un rayo. Suponemos
$$
                 E/\sqrt G\longrightarrow\infty,\qquad
                 V_{D+1}=O(G),
$$
donde $V$ es el histograma pedido por CT, suma de $T_L$ sobre
todas las transversales. Suponemos que hay solo $O(1)$ puntos
de peso menor que $a$. Llamemos menores a esos puntos.

El tablero de rayos tiene una franja de ancho igual a cada masa
de rayo, con altura igual a la suma de las masas posteriores en
el orden que elijamos. Se permiten dos ajustes para usar luego
la conclusión tras una compresión como en
[Centros](CENTROS_CON_DOBLES.md), §2.

* Se puede modificar en $O(1)$ la masa de un rayo de masa máxima
  que tienda a infinito y ponerlo último. Solo se modifica el
  tablero, manteniendo $V$ como dato de referencia.
* En los índices $0\le j<a$ consideremos los déficits
  $d_j(v)=(j+1)v_0-v_j$. Se permite pedir, en vez de $d(V)$,
  el vector
$$
          d(V)+\sum_{u=1}^{a-1} c_u R_u,\qquad
          (R_u)_j=(j+1-u)_+,                                      \tag{1}
$$
  donde los $c_u$ son enteros no negativos acotados.

**Teorema DPM1.** Desde cierto término se puede ordenar y marcar
el tablero con las siguientes propiedades.

1. Las edades son a lo sumo $D$. Se avanza a la derecha o hacia
   arriba hasta una marca alcanzable más próxima.
2. Cada marca tiene su triángulo inicial dentro del tablero,
   es decir todas sus predecesoras a distancia menor que $a$.
   Se admiten intersecciones entre esos triángulos y los
   déficits son exactamente (1).
3. Para cada lado fijo $P$ suficientemente grande, se puede
   reservar una familia de cuadrados disjuntos de lado $P$ en
   una cuadrícula común. Cubren todo salvo $O(G)$ celdas.
   Cada cuadrado admite cualquier marcación propia de edad
   hasta $D$ con triángulos iniciales interiores y disjuntos,
   sin alterar las dos propiedades anteriores.

No se prescriben las demás frecuencias. El resultado extiende
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB, a los pesos menores.
La cantidad de rayos de masa menor que $a$ también puede ser
positiva.

## 2. Déficits positivos y negativos

De la fórmula de CT para una transversal $L$ de masa $w_L$ sale
$$
                  d(T_L)=\sum_{x\in L} R_{a_x}-R_{w_L},             \tag{2}
$$
donde $a_x$ es el peso y $R_u=0$ para $u\ge a$.
Así $d(V)$ tiene un término positivo por incidencia de un menor
y un término negativo por cada transversal de masa menor que $a$.
Los últimos son $O(1)$ porque usan solo puntos menores y cada
una se determina por una pareja. Para cada peso $u<a$ que esté
presente, las incidencias positivas son a lo sumo $O(G)$ y
tienden uniformemente a infinito. En efecto cada punto en un
rayo debe cubrir en sus transversales todos los puntos fuera de
ese rayo. Sus pesos y los tamaños de las transversales están
acotados.

Un déficit $R_u$, $1\le u<a$, se realiza en un cuadrado de lado
fijo por DMB2. Veamos cómo tratar una resta de $R_w$ cuando
$w=i+j<a$ con $i,j\ge1$. En un rectángulo de ancho $a+i$ y
alto $a+j$ usemos dos columnas de anchos $a,i$ y dos filas de
altos $a,j$, en ese orden desde el origen. Marquemos las cuatro
esquinas superiores derechas de las piezas. El histograma
interno es $([a]+[i])([a]+[j])$, pues las divisiones coinciden
y se llega a la esquina de cada pieza. Todos los triángulos están
dentro del rectángulo y la edad máxima es a lo sumo $2a-2$.
Por (2) para parejas, su déficit es
$$
                              2R_i+2R_j-R_{i+j}.                    \tag{3}
$$

Para alojar ese rectángulo o el cuadrado de DMB2 en uno de
lado $P$ usaremos un marco.
Si el rectángulo tiene ancho $u$, alto $v$ y origen $(0,0)$,
tomemos el cuadrado $[-N,P-N)\times[-N,P-N)$ con $N$ como en
DMB1, aumentado para que $N\ge a$, y $P$ lo bastante grande. Se divide lo restante en cuatro
rectángulos en espiral
$$
\begin{array}{cc}
 [u,P-N)\times[0,P-N),       &[-N,u)\times[v,P-N),\\
 [-N,0)\times[-N,v),         &[0,P-N)\times[-N,0).
\end{array}
$$
Todos sus lados son al menos $N$ y se usa DMB1 en cada uno.
Sus déficits son cero. En toda unión de piezas con los triángulos
iniciales contenidos en sus respectivas piezas, los recuentos de
edades menores que $a$ se suman exactamente. En efecto, los
destinos a distancia menor que $a$ solo cubren celdas de la
propia pieza. Las edades mayores pueden acortarse.

Llamemos $S$ al conjunto de pesos de los puntos menores presentes.
Si $w<a$ es suma de miembros de $S$, se pueden realizar
$-R_w$ más una combinación entera no negativa de $R_u$ para
$u\in S$, con una cantidad acotada de cuadrados y coeficientes
acotados en función de $a$. Para un solo sumando no hay que
usar ninguna pieza, pues $-R_w+R_w=0$. Para varios, dividamos
la suma en dos sumas no vacías $i,j$. Usemos (3) y dos copias
de la construcción recursiva para cada una de $i$ y $j$.
Se cancelan $2R_i+2R_j$. La recursión termina porque disminuye
el número de sumandos.

Esto resuelve las restas de (2), pues el coste positivo adicional
solo usa pesos presentes y se puede descontar de sus incidencias.
Quedan $O(G)$ términos positivos por realizar, incluidos los
ajustes de (1). Falta comprobar que el borde nos permita hacerlo.

## 3. Los rayos de masa pequeña

Separamos los rayos de masa menor que $a$ y los llamamos
cortos. Solo contienen puntos menores y su masa total es $O(1)$.
En los rayos restantes, antes de cualquier ajuste, hay
$O(\sqrt G)$ masas excepcionales para DMB3. En efecto cada rayo
cuya masa no sea suma de enteros entre $a$ y
$h=\lfloor(D+2)/2\rfloor$ contiene un punto menor o uno de peso
mayor que $h$. Del primer tipo hay $O(1)$ rayos. Los del segundo
tipo se acotan como en DMB, §6, pues dos puntos elegidos en dos
de esos rayos distintos dan una transversal que aporta en
$V_{D+1}$. Si se ajusta una masa grande se puede sumar una
excepción. Al excluir los rayos cortos y ajustar la masa se
conservan las estimaciones con $E$ y $G$ salvo $O(1)$.
Por hipótesis el número de excepciones es $o(E)$.

Aplicamos la agrupación de DMB, §4. Como allí, un rayo grande
que se quiera poner último se deja individual al inicio.
Si el ajuste le quita la condición de mayor, podemos apartarlo
antes de emparejar y agregarlo al final. La suma de masas salvo
el mayor de los demás podría entonces ser pequeña. Para evitar
esa pérdida, si hay otro grupo aún mayor podemos reservar
los dos para formar una pareja, con el rayo prescrito a la
derecha. Los dos tienen masas que difieren a lo sumo en $O(1)$,
pues el rayo prescrito era de masa máxima antes del ajuste y
los grupos que no son rayos individuales tienen masa acotada.
La suma de las masas derechas sigue siendo al menos la mitad de
la masa emparejada menos $O(1)$. El resto de los grupos se
empareja como en DMB. Todo esto se usa solo si la masa del
rayo prescrito tiende a infinito.

Si no hay rayos cortos basta esa construcción. En otro caso
elijamos una pareja de grupos para recibirlos y pongámoslos
como primeras inserciones, antes de los rayos apartados en DMB.
Es posible reservar una altura constante adicional en esa pareja.
En detalle, sea $C$ el primer múltiplo de $a$ al menos igual al
$N$ de DMB1, con $N\ge a$. La pareja tiene masas $A,B$ ambas al
menos $U=10(P+N+T)$, donde $T$ es el múltiplo de DMB, §4.
En ella limitamos el número de inserciones ordinarias a
$\lfloor(B-C-N)/(N+T)\rfloor$. La capacidad se reduce en
$O(1)$ y queda suficiente como en DMB.

Sean $t_1,\ldots,t_s$ las masas de los rayos cortos, con
$t=\sum_i t_i$. Sean $g_1,\ldots,g_l$ las masas de las inserciones
ordinarias de la pareja y $H=B+\sum_i g_i$. Excluidas las
escaleras internas de los dos grupos, a la izquierda queda una
franja de ancho $A$ y alto $H+t$. Separemos un rectángulo de
ancho $A-C$ y alto $H+t$ y procedamos en él como en DMB, §5.
En las siguientes $C+t$ columnas, la parte por encima de la
altura $H-C$ es exactamente la escalera de la lista
$$
                         C,t_1,\ldots,t_s,C .
$$
Esto se verifica en las alturas de las franjas. En la primera
queda $t+C$ y en la de $t_i$ queda $C+\sum_{j>i}t_j$.

En esa escalera dividamos cada intervalo de longitud $C$ en
partes de tamaño $a$, manteniendo las restantes longitudes.
En los rectángulos entre dos rayos usemos la cuadrícula así
inducida y marquemos cada esquina superior derecha. Todas las
edades internas son las de las piezas aisladas, pues las
divisiones están alineadas. Las esquinas de las piezas son los
primeros cruces de cortes en las dos direcciones desde las
celdas respectivas. El menor lado puede ser uno, pero cada
marca dista al menos $a-1$ de los bordes inferior e izquierdo
de la escalera, porque estos corresponden a los intervalos
de longitud $C$. Su triángulo inicial está dentro de la
escalera por cierre hacia abajo y hacia la izquierda.
La edad máxima es a lo sumo $2a-2$.

La parte pendiente empieza con un rectángulo de ancho $C+t$
y alto $H-C$. Para cada inserción ordinaria se sigue la regla
de DMB, §4. La cota de altura en el paso $i$ es ahora
$B-C-i(N+T)\ge N$ y el ancho inicial es al menos $N$.
La escalera de los rayos cortos ocupa $O(1)$ celdas.
El coste de los pasos intermedios de la pareja es $O((l+1)^2)$
y el coste total ajeno a la cuadrícula común sigue siendo
$O(G)$ por DMB, §5, dado que hay $O(\sqrt G)$ excepciones.
Se obtiene el orden exigido y se conservan los triángulos
iniciales dentro de cada pieza.

## 4. Pago de los déficits del borde

Solo la escalera de los rayos cortos causa déficits iniciales.
Cada rectángulo entre partes de longitudes $u,v$ aporta
$R_u+R_v-R_{u+v}$, por (2). Hay $O(1)$ de ellos. Los índices
menores que $a$ que aparecen son sumas de pesos presentes de
$S$, pues solo intervienen masas de rayos cortos.
Por tanto, al descontar estos déficits del objetivo (1), todos
los términos negativos que se deben realizar son un número
acotado de restas de $R_w$ con $w$ suma de miembros de $S$.
Se aplica el §2, dejando siempre suficientes términos positivos
en los índices de $S$ por la divergencia de sus incidencias.

El área del tablero es al menos $(G-O(1))(E-O(1))/2$, por la
suma de productos de masas de rayos distintos. Dividida por $G$
tiende a infinito. Por tanto hay cuadrados de lado $P$ para
realizar todos los cambios de los §§2 y 4. Se ocupan $O(G)$
cuadrados y $P$ es fijo. Las superficies de los restantes
cubren todo salvo $O(G)$ celdas. Dado que ningún triángulo
inicial sale de su pieza, se satisfacen las tres conclusiones
de DPM1.

## 5. Control auxiliar

[Programa](control_deficit_de_pesos_menores.py) y
[registro](deficit_de_pesos_menores.log). Se comprueban las
identidades de déficit de las piezas, las cancelaciones
recursivas y los contornos cortos. La prueba cuantificada
es a mano.
