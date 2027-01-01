# Nivelar los exteriores grandes con alturas diferentes

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. En la simplificación
ponderada por las multiplicidades sea $A$ una recta de centros y
sean $e\ge2$ los puntos exteriores a $A$, de pesos $b_i$.
Fijemos un conjunto finito no vacío $S$ de enteros positivos.
Sean $u=\min S$, $v=\max S$ y $g=\gcd S$.
Supongamos que podemos ordenar los exteriores de modo que
$$
        b_i\ge v\quad (1\le i\le h),\qquad
        b_i\le u\quad (h<i\le e),\qquad h\ge1 .                    \tag{1}
$$
Llamamos grandes a los primeros $h$ y pequeños al resto.

Una recta $L\ne A$ contiene a lo sumo un centro. Para cada grande
$i$ en $L$ que tenga otro grande de índice mayor en $L$ definimos
$$
                  a(i,L)=\sum_{j\in L,\ j>i} b_j .                \tag{2}
$$
La suma incluye los pequeños de $L$. En las demás incidencias
tomamos $a(i,L)=0$.

**Teorema candidato NGR1, a mano.** Supongamos (1) y
$$
                         g\mid a(i,L)                              \tag{3}
$$
para todo grande $i$ y toda $L$ que lo contiene.
Si hay suficientes centros de cada peso de $S$, el vector $h$
de independientes de $N^*$ es una O-sucesión pura. La cantidad
suficiente solo depende de los pesos de los exteriores y de $S$.
Los demás pesos de centros son arbitrarios.

**Corolario NGR2.** Si $g=1$ basta (1) y la reserva de NGR1.
No hay restricciones sobre las rectas ni sobre el número de grandes.

La idea es nivelar los grandes por separado y terminar de pagar las
capas de los centros simples en un orden distinto para cada grande.
A la derecha del último grande se mantiene la construcción común
para los pequeños. La aproximación usa la independencia de las capas
ordinarias de columnas anchas de
[Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL, junto con
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG.

## 2. Listas y cuenta

Usamos el tablero de [Tapas](TAPAS_ENTRE_GRUPOS.md), TEG, §2.
Se elige como pivote un centro simple $p$, uno cuyas rectas
distintas de $A$ no reúnen dos exteriores. Hay a lo sumo
$P=\binom e2$ centros no simples. En el tablero, con la edad
mínima a una marca por pasos arriba o a la derecha, basta obtener
el histograma
$$
              \sum_{L\not\ni p} T(L),\qquad
              T(L)=\frac{\sum_{x\in L}[b_x]-[w(L)]}{1-z} ,         \tag{4}
$$
donde $w$ suma pesos, usamos $b_x$ también para pesos de
centros y $[d]=1+z+\cdots+z^{d-1}$, $[0]=0$.
Adoptamos la misma definición de $T$ en cualquier conjunto
no vacío de puntos.

En el orden de columnas de (1), con anchuras $b_i$, las alturas
finales han de ser
$$
                    D+\sum_{j>i} b_j ,
                  \qquad D=w(A\setminus\{p\}).                    \tag{5}
$$
Cada centro simple distinto de $p$ y de peso $s$ pide
$\sum_i [s][b_i]$. Esto es la cuenta de una capa ordinaria de
altura $s$, un rectángulo por columna con marca en su esquina
superior derecha.

Para los centros no simples hacemos una lista por centro, de base
$d$ igual a su peso, con los grupos de exteriores alineados con
ese centro, incluidos los grupos unitarios. Para cada recta libre
de centros hacemos una lista de base cero, tomando el conjunto de
la recta como un grupo y los otros exteriores sueltos.
Incluimos las rectas libres de dos puntos. Hay a lo sumo $P$ listas.
La contribución requerida por grupo $G$ es
$$
                          [d][w(G)]+T(G).                         \tag{6}
$$

Llamemos activos a todos los grandes de $G$ salvo el último.
Los activos se leen en el orden de (1). Sea $F$ el resto del grupo.
Si no hay grandes, $F=G$. Para la lista $t$ denotemos por $a_{it}$
el valor de (2) para la recta de $i$ en ella, cero si no es activo.
La cuenta (6) es
$$
            \sum_{i\text{ activo en }G} [b_i][d+a_{it}]
                               +[d][w(F)]+T(F).                   \tag{7}
$$
En efecto, quitar el primer punto de peso $b$ de un conjunto
con resto de masa $m$ resta $[b][m]$ del valor de $T$ y
$z^m[d][b]$ del primer término de (6). Se itera.

Para el grupo $F$ usaremos TEG, que realiza su parte de (7)
menos
$$
                         \sum_{\{i,j\}\subset F}[b_i][b_j].        \tag{8}
$$
Todo producto de (8) tiene un pequeño como segundo índice.
Como cada pareja de exteriores aparece en una sola lista,
quedarán pendientes precisamente las parejas $i<j$ con $j$
pequeño que nunca se contabilizaron en el primer término
de (7). Quiere decir que $i$ no era activo en la recta de
la pareja. En particular quedan todas las parejas de pequeños
y todas las del último grande con pequeños.

## 3. Distribuir las capas ordinarias

Para cada $i,t$ elegimos por (3) enteros con signo $m_{its}$
para $s\in S$ tales que
$$
                      \sum_{s\in S} s\,m_{its}=a_{it}.             \tag{9}
$$
Tomamos cero para todos si $a_{it}=0$. Con los pesos exteriores y
$S$ fijos solo hay finitos valores de $a_{it}$ y podemos elegir
una representación fija para cada uno. Sea $B$ una cota entera
no negativa de los valores absolutos de los coeficientes elegidos.
Pongamos
$$
                n=B+P+2,\qquad r=PB+1,\qquad N_0=n\sum_{s\in S}s .
$$

En cada lista reservamos $n$ centros simples de cada peso $s\in S$
para las capas posteriores al inicio de base $d$. De esta cuenta
ordinaria, a cada activo $i$ le asignamos en realidad
$n-m_{its}$ rectángulos de altura $s$. Tras su rectángulo de
altura $d+a_{it}$ llega así a la misma altura $d+N_0$ que los
demás. Separamos aparte una capa común al pie de la lista y las
capas para los cambios de orden.

Al final de todas las listas reservamos $r$ centros simples de
cada peso $s\in S$. En la columna $i$ usamos en esa parte
$$
                        r+\sum_t m_{its}                           \tag{10}
$$
rectángulos de altura $s$, cantidad positiva. Para los pequeños
y para el grande de índice $h$ esa cantidad es $r$. Por adición
de las cantidades de cada lista y del final hemos usado la
contribución de los centros reservados, contando en cada columna
de ancho $b_i$ la cantidad de productos $[b_i][s]$ que corresponde.
Las capas empleadas por TEG se cuentan aquí por su contribución
ordinaria además de la corrección de (7) y (8).

## 4. Una lista y sus contactos

Hacemos un sector por grupo $G$ que tenga al menos un grande.
Dentro del sector ponemos los activos de $G$ en el orden fijado,
luego $F$ comenzando por su único grande. Los grupos de pequeños
sin grande se distribuyen libremente detrás de $F$ en estos
sectores. Así cada sector tiene una parte de activos, tal vez
vacía, y un tramo final que empieza con un grande y solo contiene
pequeños después de él. Ordenamos los sectores empezando por el
que contiene el grande de índice uno. Este grande queda primero.

Comenzamos con una capa ordinaria de altura $u$ en el orden de
la lista. Medimos las alturas siguientes desde su borde superior.

* En cada activo ponemos el rectángulo de altura $d+a_{it}$
  y los rectángulos ordinarios del §3, todos con la esquina
  superior derecha marcada. Se termina con uno de altura $u$.
* En cada tramo final aplicamos TEG a sus grupos, con $F$ primero,
  tomando todas sus columnas. Se usa la capa ordinaria ya puesta
  como protección inferior. La escalera de base $d$ y las tapas de
  TEG se siguen de los intercambios y del cierre con alturas $u$.
  Se necesitan a lo sumo $P+1$ de las $n$ capas de altura $u$.
  Ponemos las capas restantes como ordinarias en ese tramo,
  terminando con otra de altura $u$.

La cima es común y cada zona lleva la misma partición horizontal
al pie y al final. Verifiquemos los contactos laterales.
Toda marca dentro de un tramo final dista horizontalmente al
menos $v$ de su borde izquierdo, entendiendo la distancia desde
la última celda anterior. Es la propiedad de la primera columna
en SEG, §3, pues esa columna tiene ancho al menos $v$.
Lo mismo vale para cada columna activa considerada por separado.

En todas las zonas las marcas por encima del nivel cero están a
altura al menos $d$. En el borde derecho de un tramo final se sube
a lo sumo hasta $d$ en las primeras $d$ filas y a lo sumo $v-1$
pasos en las siguientes, como en SEG. En efecto la última columna
de la escalera inicial tiene altura $d$, y en cada intercambio
su extremo derecho conserva una marca a la nueva altura común.
Ninguna marca posterior de otro sector puede mejorar esos recorridos.
También los rectángulos ordinarios de los activos se protegen
porque la subida propia en el borde es a lo sumo $v-1$.

Para el primer rectángulo de un activo, sea $X$ la abscisa
del fin de su grupo $G$, sin los grupos añadidos al sector.
La suma de coordenadas de la marca es $X+d$ en todos esos
rectángulos del grupo. En el tramo final la primera esquina de
la primera columna tiene también suma $X+d$ por la regla de
las tapas. Si la primera parte tiene altura positiva, el ángulo
inferior izquierdo del tramo alcanza esa esquina como destino
más próximo por TEG. Alcanza también cualquier otra marca
del tramo por encima del nivel cero. Así todas esas marcas tienen
suma al menos $X+d$. Si la primera parte tiene altura cero,
entonces $d=0$ y $F$ es un grande solo. La cota se sigue de la
abscisa mínima de las marcas. Más a la derecha bastan la abscisa
mayor que $X$ y la altura al menos $d$. Queda protegido el
rectángulo inicial de cada activo. La comprobación en el borde
derecho basta en cada zona, ya que cualquier camino a la zona
siguiente se puede comparar al atravesar ese borde.

## 5. Remate y reserva

Cambiamos el orden entre listas y antes del remate mediante
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3, con
alturas $u$ y dejando fijo el índice uno. Los contactos verticales
quedan protegidos por las capas ordinarias al pie y al final de
cada lista, en los órdenes respectivos. Más precisamente, se
cumple la condición de entrada y salida de RPDG, §2. En la primera
fila se usan las marcas ordinarias del pie y en la última las del
cierre. Los destinos interiores ya se verificaron en el §4.

En el remate volvemos al orden de (1). Los primeros $h-1$ grandes
usan cada uno sus rectángulos ordinarios de (10), y luego, por
cada pareja pendiente con un pequeño $j$, un rectángulo de altura
$b_j$. En las columnas desde $h$ usamos capas ordinarias comunes
en las cantidades de (10), y al final la escalera de todas las
parejas en esas columnas, como en TEG, §2. Podemos comenzar
todas las columnas con una capa común de altura $u$.
Los rectángulos independientes tienen alturas a lo sumo $v$
y la siguiente columna tiene ancho al menos $v$, de modo que
ninguna marca a la derecha acorta los caminos propios. Las capas
comunes y la escalera se protegen como en TEG. Se completan
así las contribuciones (8).

Al llegar al remate, antes de las capas de (10), la altura común
es $D-r\sum_{s\in S}s$. Tras ellas la columna $i$ alcanza
$D+\sum_t a_{it}$ por (9). Cada pareja con primer índice $i$
y segundo $j>i$ aporta una vez $b_j$ a ese exceso de altura
o bien es pendiente y lo aporta después. Se obtiene exactamente
(5), con el histograma (4).

Como en SEG, §2 cada cambio de orden usa a lo sumo
$R=\sum_{i=2}^e\lceil b_i/u\rceil$ centros de peso $u$.
Basta entonces disponer de
$$
                       P+1+P(n+1+R)+r
$$
centros de cada peso de $S$, contando los que pudieran no ser
simples y la elección de $p$. Los centros simples sobrantes se
colocan al pie en capas ordinarias con el orden de la primera
lista, que da el contacto adecuado para empezar. Esto demuestra
NGR1 y su corolario. $\square$

## 6. Control auxiliar

El [programa](control_nivelar_grandes.py) usa los controles de
[ODP](control_orden_de_parejas.py), SEG y TEG. Para acortar las
pruebas elige cantidades de capas por peso y por lista que cubren
directamente los requisitos de (9), (10) y de las bandas de
protección, sin usar en cada paso la cota uniforme del §5.

Se ensayaron 134 tableros con 774 listas y 664 activos.
Hubo 29 representaciones con coeficientes negativos. Se incluyeron
dos ejemplos con pesos exteriores todos impares y $g=2$, en los que
cada pareja de grandes está en una recta con un pequeño impar.
Las 2 840 397 edades dieron el numerador de (4) sin diferencias.

El [registro](nivelar_grandes.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_nivelar_grandes.py | diff - nivelar_grandes.log
~~~
