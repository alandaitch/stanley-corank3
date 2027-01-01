# Rectángulo con triángulos de edades grandes

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Restar frecuencias altas conservando una parte acotada

Sea $a\ge2$ fijo y pongamos $b=2a-2$. En un tablero finito
cerrado hacia abajo y hacia la izquierda usamos edades hacia
arriba y a la derecha. Los triángulos iniciales de las marcas
son las predecesoras de distancia menor que $a$, como en
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB.
Escribimos $J_w(j)=(w-1-j)_+$.

Sean $s\ge a$ fijo y $N\ge a$ un umbral de DMB1. Tomemos una
constante entera $R_0\ge s+2N+2a$ y pongamos $C=R_0+a+N$.
Dado un entero $K$ suficientemente grande, supongamos que
tenemos una lista de enteros $w_i$ tales que
$$
                    C<w_i\le K+s,\qquad \sum_i w_i=O(K).
$$
Para cada uno sea $R_i$ el único entero de $[R_0,R_0+a)$
congruente con $w_i$ módulo $a$. Sea $u_i=w_i-R_i$.

**Lema RTGE1.** Se puede marcar un rectángulo de ancho $K$ y
altura $O(K)$, con triángulos iniciales interiores y disjuntos,
y distinguir en él regiones triangulares recortadas, una por
índice con las siguientes propiedades.

1. En la región distinguida $i$ todas las edades superan $b$.
   Las frecuencias para $j>b$ son $J_{w_i}(j)-J_{R_i}(j)$.
   Las edades allí no cambian al juntar este rectángulo con
   una parte superior de ancho a lo sumo $K$ que deje sin marcas
   sus primeras $a-1$ filas.
2. Las demás celdas tienen edad a lo sumo $b$. Para todo
   múltiplo fijo $P$ de $a$ se pueden reservar fuera de las
   regiones distinguidas cuadrados regulares de lado $P$,
   salvo en $O_P(K)$ celdas. Se usa una cuadrícula común de
   origen en el extremo inferior derecho, con marcas regulares
   en las esquinas superiores derechas de los cuadrados de
   lado $a$.
3. Las conclusiones de edad del primer punto siguen vigentes
   si los cuadrados reservados se sustituyen por marcaciones
   con triángulos iniciales contenidos en los propios cuadrados,
   sin alterar el resto de las marcas.

La lista puede ser vacía, en cuyo caso no hace falta rectángulo.

## 2. Una pieza recortada

Omitamos el subíndice. Esta construcción recorta las columnas
del §2 de [Islas de cola convexa](ISLAS_DE_COLA_CONVEXA.md).
En coordenadas locales desde cero marquemos en el rectángulo
de ancho $u$ y alto $w-a$ los sitios
$$
            (x_l,w-2-x_l+ha),\qquad
            x_l=a-1+la,\qquad 0\le l<u/a,\quad 0\le h\le l.
$$
La última ordenada de cada columna es $w-a-1$ y la menor de
todas es $R-1$. Las abscisas empiezan en $a-1$. Así los triángulos
iniciales están dentro y son disjuntos, por la separación entre
columnas y entre marcas de cada columna.

Para una celda $(x,y)$ sea $l$ el primer índice con $x_l\ge x$.
Si $y\ge w-2-x_l$ se alcanza una marca en a lo sumo $b$ pasos.
En otro caso se alcanza la primera marca de la columna en
$w-2-x-y$ pasos. Como ninguna marca tiene suma de coordenadas
inferior a $w-2$, en este último caso la edad es exacta.
También en el primero $w-2-x-y\le b$. Para $j>b$ la frecuencia
es por tanto el número de soluciones
$$
                     x+y=w-2-j,\quad 0\le x<u,\quad y\ge0.
$$
La cota de altura se cumple automáticamente. La cantidad es
$J_w(j)-J_R(j)$, como se afirmaba.

Distinguimos precisamente la región
$$
                 0\le x<u,\qquad y\ge0,\qquad x+y<w-2-b.          \tag{1}
$$
En ella todas las edades superan $b$. En lo que queda hay un
patrón regular salvo cerca del corte diagonal. En efecto en las
columnas marcadas, las marcas del patrón regular alineado desde
arriba son las de la lista prolongada a $h<0$ mientras la
ordenada sea no negativa. Los puntos de esa prolongación tienen
suma a lo sumo $w-2-a$. Los que no están en (1) distan por
tanto una cantidad acotada de la diagonal del corte.

## 3. Disposición de las piezas y reservas

Cada rectángulo de la construcción anterior va contra el costado
derecho del tablero, sin celdas a su derecha. Su ancho $u_i$ es
múltiplo de $a$ y supera $N$. A su izquierda quedan
$K-u_i\ge R_0-s$ columnas. Reservemos en el extremo izquierdo
una banda continua de ancho $c$ con $N\le c<N+a$ y $c\equiv K$
módulo $a$. Así la parte entre la banda y la pieza tiene ancho
múltiplo de $a$ y al menos $N$.

Para colocar una pieza, elijamos una franja horizontal de altura
múltiplo de $a$ obtenida sumando a $w_i-a$ entre $N$ y $N+a-1$
unidades. La pieza ocupa la parte superior derecha de esa
franja. El rectángulo inmediatamente debajo de ella, del mismo
ancho, admite DMB1. Entre la banda izquierda y estos dos
rectángulos queda un rectángulo de lados múltiplos de $a$.
Marquémoslo regularmente. Apilemos las franjas sin huecos y
llenemos la banda del costado izquierdo por DMB1. La altura
total es $O(K)$ y se conservan todos los triángulos iniciales.
Fuera de (1) toda celda tiene edad a lo sumo $b$ en su propia
pieza.

En una pieza de la derecha toda marca alcanzable de más arriba
tiene ordenada local al menos $w_i-a+a-1=w_i-1$. Esto vale
por los triángulos internos de las piezas superiores y también
para cualquier parte superior del enunciado. Una marca exterior
a la izquierda no es alcanzable. Por tanto las edades de (1)
siguen siendo exactas.

El patrón regular de las zonas intermedias y el de la parte
regular de cada pieza derecha tienen la misma fase, pues las
franjas empiezan y terminan en múltiplos de $a$ y las piezas
derechas se alinean por la derecha. Tomemos todos los cuadrados
de paso $P$ con el origen indicado que estén completamente en
una de las zonas regulares y alejados del corte diagonal al
menos $3a$ en norma del máximo. En las zonas intermedias
permitimos cruzar fronteras entre franjas donde solo se tocan
zonas intermedias. Así solo se pierden $O_P(K)$ celdas fuera
de (1). En efecto la suma de los perímetros de las piezas
derechas y de los rectángulos inmediatamente inferiores es
$O(\sum_i w_i)=O(K)$. Los cortes diagonales tienen longitud
total $O(K)$ y los rectángulos inferiores y la banda izquierda
tienen área total $O(K)$. El entorno de espesor fijo de todos
esos bordes y del contorno exterior tiene también área $O_P(K)$.

Al sustituir los cuadrados, una marca nueva dentro de la pieza
derecha y lejos del corte, del lado de las cuentas bajas, tiene
suma mayor que $w_i-2$. No se retiran las marcas de suma
$w_i-2$ que sirven a (1). Las de los cuadrados sustituidos de
otras zonas tampoco dan atajos, por la posición a la izquierda
o por la separación en altura ya demostrada. Esto prueba RTGE1.

## 4. Excluir las celdas ya resueltas

**Lema RTGE2.** El criterio TDFR1 de
[Tablero de frecuencias](TABLERO_DE_FRECUENCIAS.md)
admite excluir un conjunto de celdas, bajo las condiciones
siguientes.

* La edad sigue calculándose en el tablero completo. Las celdas
  excluidas tienen sus edades prescritas y conservan esas
  edades bajo todas las sustituciones admisibles de edad a lo
  sumo $k$ en los cuadrados libres. Se permiten edades excluidas
  superiores a $k$.
* La suma de los perímetros de las regiones excluidas es $O(G)$,
  con el perímetro medido por aristas unitarias expuestas.
  Puede haber una cantidad fija de cuadrículas distintas para
  los cuadrados de paso $P$ si la parte de cada una se delimita
  con perímetro $O_P(G)$.
* Todas las condiciones de TDFR1 sobre el área y los histogramas,
  la cota de edad $k$ del fondo y la cobertura con cuadrados
  regulares se piden solo para las celdas restantes. Los cuadrados
  son completos y están en esa parte. En particular $z$ e $h$
  ya descuentan las mismas cuentas excluidas.

En efecto en el §3 de TDFR1 se mantienen intactos los cuadrados
con algún vecino ausente de la misma cuadrícula. Agreguemos a
los cuadrados apartados los que toquen las fronteras de las
partes o estén a distancia a lo sumo $2P$ de ellas o de las
celdas excluidas. Se pierden $O_P(G)$ celdas adicionales, por
la cota de los perímetros y porque $P$ es fijo. Las celdas no
excluidas que estaban fuera de los cuadrados regulares conservan
su edad por distancia, pues tenían edad a lo sumo $k$. En las
excluidas la conservación es hipótesis. En las sustituciones
se conservan los déficits de la parte medida, ya que los
triángulos retirados y los nuevos están dentro de sus propios
cuadrados y hay un entorno de cuadrados regulares o sustituidos
con la misma propiedad. En el §4 las divisiones por tipos se
hacen en orden de columnas concatenando las listas de las
distintas cuadrículas. La cuenta de contactos se mantiene
porque los cambios de cuadrícula tienen entorno de área
$O_P(G)$ y se hicieron solo una cantidad fija de listas.
El resto de la demostración usa únicamente las cuentas
pedidas en la parte no excluida. Esto prueba la extensión.

En RTGE1 podemos aplicar esta regla si $K=O(G)$ y las regiones
excluidas son las de (1). En el límite superior del rectángulo,
si hay otra parte con cuadrados disponibles, basta conservar
las primeras $a-1$ filas sin marcas. Así ocurre cuando esa
parte tiene todos los triángulos iniciales dentro de ella,
incluso tras las sustituciones.

## 5. Control

[Programa](control_rectangulo_con_triangulos.py) y
[registro](rectangulo_con_triangulos.log). Se comprueban el
recorte diagonal, el empalme vertical y la protección al
alterar las zonas regulares en ejemplos finitos. Los dos
argumentos son a mano.
