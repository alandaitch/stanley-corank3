# Tablero de frecuencias con empates iniciales

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio para la realización entera

Fijemos enteros $a\ge2$, $k\ge D\ge2a-2$. Las edades se
miden con pasos hacia arriba y a la derecha hasta una marca
alcanzable más próxima. Llamamos regular a la cuadrícula de
cuadrados de lado $a$ con marcas en las esquinas superiores
derechas. Usamos las marcaciones admisibles de
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md). Sus triángulos de
predecesoras a distancia menor que $a$ están dentro y son
disjuntos, con edad máxima según se indique. Recordamos
$$
             d_j(v)=(j+1)v_0-v_j\quad(0\le j<a).
$$
Usamos los espacios $E_{a,B}$ y los conos $C_{a,B}$ de
[Frecuencias por intervalos](FRECUENCIAS_POR_INTERVALOS.md),
FPI, §1, para $D\le B\le k$. Tomamos para todos un mismo
espesor de marco, múltiplo de $a$ mayor que $4k$.
Los conos se generan con histogramas de cuadrados admisibles
con ese marco regular, lado múltiplo de $a$ y edad hasta $B$.
Para un histograma $v$ escribimos $|v|$ para la suma de sus
coordenadas.

**Teorema TDFR1.** Consideremos una sucesión con parámetro
$G\to\infty$. Se pide el histograma entero no negativo
$z=(z_0,\ldots,z_k)$ en un tablero finito cerrado hacia abajo
y hacia la izquierda, de ancho y alto $O(G)$, con área $|z|$.
El tablero puede elegirse dentro de una familia permitida.
Supongamos las tres condiciones que siguen.

**Frecuencias iniciales.** Para $[u]=1+t+\cdots+t^{u-1}$ se tiene
$$
            z_{\le D}=\lambda U+\sum_R n_R R+O(G),\qquad
                      \lambda/G\to\infty,                          \tag{1}
$$
con $R=[p][c]$ de lados al menos $a$ y grado a lo sumo $D$,
$n_R\ge0$ y $U$ fijo interior a $C_{a,D}$ en $E_{a,D}$.
Los coeficientes de la combinación pueden ser reales.

**Frecuencias posteriores.** Se da una sucesión de vectores
enteros no negativos $y$ en los índices $D+1,\ldots,k$, con
$y=O(G)$. Se particionan los índices de $D+1$ a $k$ sin huecos
mediante uno o ambos de los siguientes segmentos, en este orden.
Se admite la lista vacía si $D=k$.

* Una sucesión fija de intervalos consecutivos $[A,B]$, cada
  uno con escala $t\to\infty$ de orden estrictamente menor
  que la anterior, si la hay. En cada intervalo,
  $y_{A,\ldots,B}/t$ tiene límite de coordenadas positivas
  interior a la proyección de $C_{a,B}$ a esos índices, en
  todo el espacio de la proyección.
* Una cola acotada convexa, incluyendo los ceros posteriores
  a $k$ en la condición de convexidad.

**Fondo.** Para cada múltiplo fijo $P$ de $a$ suficientemente
grande se puede elegir, desde cierto término, un tablero permitido
con una marcación de edad máxima a lo sumo $k$ e histograma $h$
tal que
$$
 \begin{aligned}
       d_j(h)&=d_j(z) &&(j<a),\\
       z_j-h_j&= y_j+o(1+y_j) &&(D<j\le k).                       \tag{2}
 \end{aligned}
$$
Tiene cuadrados de lado $P$ en una cuadrícula común, disjuntos
y marcados en forma regular, que cubren todo salvo $O_P(G)$
celdas. Las fases coinciden con los bordes de los cuadrados.
Los datos de (1) y $y$ se eligen antes de $P$.

Entonces se puede realizar $z$ desde cierto término. Si las marcas
del fondo tienen sus triángulos iniciales dentro del tablero,
las marcas finales también. No se pide que los triángulos del
fondo sean disjuntos.

## 2. Piezas y elección del lado

Usaremos pares de
[Cambios en cuadrados finitos](CAMBIOS_EN_CUADRADOS_FINITOS.md).
Fijado $B$, las diferencias de esos pares generan sobre los
enteros el retículo
$$
             \{v\in E_{a,B}\cap\mathbb Z^{B+1}:|v|=0\},            \tag{3}
$$
donde para un vector con signo seguimos sumando las coordenadas.
Los pares tienen marco regular y sus cambios no dependen de la
marcación exterior. Podemos realizar un vector de (3) con
$O_{a,B}(\|v\|_\infty)$ cambios de ambos signos. Para un intervalo
$[A,B]$ del segundo grupo de hipótesis, sus proyecciones generan
todo el retículo entero de las coordenadas solicitadas. Basta
proyectar $e_i-e_a$ para $A\le i\le B$, donde $e_i$ es el vector
unitario. Aquí $A\ge2a-1>a$.

Para cada intervalo con escala divergente preparemos una lista
finita de cuadrados de edad a lo sumo $B$ y marco regular.
Incluimos ambas opciones de los pares de (3). Del límite de las
cuentas dividido por la escala restemos una cantidad fija positiva
y pequeña de cada opción proyectada. Por interioridad podemos
hacerlo conservando la interioridad. Usemos un símplex alrededor
del resultado con vértices del cono proyectado, y agreguemos
las piezas que intervienen en los vértices. Así todo punto
suficientemente próximo al límite se representa con coeficientes
acotados de las piezas y al menos la reserva fija para cada
opción. Se usa la convexidad del símplex tras descontar las
reservas.

Para la cola acotada con primer índice $A$ basta una lista
finita de [Islas de cola convexa](ISLAS_DE_COLA_CONVEXA.md),
porque $A>2a-2$. Permiten representar la cola exactamente con
un número acotado de piezas, mediante sus diferencias segundas.
Se les agrega también el marco regular con un margen tan amplio
como haga falta.

Por último representemos $U$ en (1) con una lista fija de
cuadrados de edad hasta $D$ y marco regular, incluyendo ambas
opciones de todos los pares de (3) para $B=D$ con coeficientes
positivos. Se puede hacer por la interioridad en (1), restando
primero una cantidad pequeña y positiva de cada opción.

Elegimos ahora $P$, suficientemente grande para el fondo y
múltiplo común de $a$, de los lados de todas las piezas y de
los lados de todos los rectángulos de (1).
Para los **índices iniciales** repetimos cada cuadrado de la
representación de $U$ hasta llenar el cuadrado de lado $P$.
Por ICRF1, §2, de [Interior](INTERIOR_DE_RECTANGULOS_FINITOS.md),
el histograma se multiplica por el número de copias, conservando
la identidad para $U$ al dividir el coeficiente por ese número.
Al realizar cambios se podrá actuar en una sola de las copias.
Los rectángulos de (1) se repiten por la cuadrícula de sus
propios lados, con marcas en las esquinas superiores derechas,
sin agregar ningún marco.

Para los **índices posteriores** ponemos solo una copia de la
pieza en un cuadrado de lado $P$ y completamos con la cuadrícula
regular de paso $a$. Podemos tomar $P$ tan grande que la pieza
quede rodeada por todos lados con margen regular mayor que $4k$.
En los índices mayores que $D$ esto no añade frecuencia alguna.
La pieza y su prolongación coinciden en la fase de la cuadrícula
a través de la unión. Las cuentas dentro de la pieza se mantienen
por la anchura del marco. La prolongación tiene edad a lo sumo
$2a-2$ por sus propios cuadrados regulares. En particular las
cuentas de edades mayores que $D$ quedan dentro de la pieza y
no pueden cambiar por cualquier marcación exterior al cuadrado
de lado $P$.

## 3. Protección del fondo y tratamiento de la cola

De los cuadrados regulares que da (2) dejemos intactos los
que tengan alguno de sus ocho vecinos de la cuadrícula ausente
de la lista. Se pierden $O_P(G)$ celdas. En efecto hay
$O_P(G)$ cuadrados de la cuadrícula que cruzan el contorno
del tablero o lo tocan, por el perímetro $O(G)$ que resulta del
cierre hacia abajo y hacia la izquierda. Los ausentes interiores
ocupan solo $O_P(G)$ celdas. En lo que sigue llamamos libres a
los cuadrados no apartados.

Cambiemos dentro de los cuadrados libres las marcas regulares
por marcaciones admisibles propias de edad máxima a lo sumo
$k$. Tales sustituciones tienen tres propiedades.

1. No cambia ningún $d_j$ con $j<a$. Cada triángulo inicial
   retirado o agregado está dentro de su cuadrado. Ningún
   triángulo exterior llega a esas celdas, pues el entorno de
   cuadrados vecinos es regular o también se sustituyó con
   triángulos propios. Por tanto, en cada edad $j<a$ el cambio
   es $j+1$ veces el cambio en la cantidad de marcas.
2. Las celdas que no estaban en la lista regular original
   conservan sus edades. En efecto están a distancia mayor
   que $k$ de toda sustitución por la fila de vecinos
   reservados y $P>k$. Los cuadrados regulares intactos siguen
   con edad a lo sumo $2a-2$ por su marcación propia. En los
   índices mayores que $D$ se mantienen por tanto las cuentas
   del fondo y solo se agregan las de las piezas especiales
   del §2, si en los demás cuadrados libres se usan piezas de
   edad a lo sumo $D$.
3. Se conserva la cota $k$. Si los triángulos del fondo estaban
   dentro del tablero, los finales también.

Por (1) el área dividida por $G$ tiende a infinito. Aquí
$|U|>0$ porque $U$ es interior de un cono de vectores no
negativos en un espacio con vector no nulo. Habrá por tanto
cuadrados suficientes para las siguientes sustituciones.

Realicemos primero las cuentas acotadas de la cola, donde
$z_j-h_j=y_j$ desde cierto término por integridad y (2).
Usemos las islas del §2. Continuemos con los intervalos de
escala divergente, desde los índices más altos hacia abajo.
En cada uno, las piezas ya usadas son en cantidad $o(t)$
y alteran el objetivo pendiente en $o(t)$ por el lado fijo.
Luego, restando del objetivo el fondo y las piezas anteriores
y dividiendo por $t$, se sigue obteniendo el mismo límite
del enunciado.

Tomemos la representación del §2 con reserva para cada opción.
Multipliquemos los coeficientes por $t$ y redondeemos hacia
abajo. El error es entero y acotado, pues solo interviene la
lista fija. Se corrige intercambiando un número acotado de
opciones de las reservas, por (3) y su proyección. Hay ejemplares
suficientes de ambas opciones porque la reserva multiplicada
por $t$ tiende a infinito. Las piezas no aportan en índices
mayores que $B$, de modo que lo realizado en los índices
posteriores queda intacto. Esto exige $O(t)$ cuadrados en
cada intervalo. En total la cola usa $O(G)$ cuadrados pues
sus escalas son $O(G)$. Las posiciones de estos cuadrados
pueden elegirse arbitrariamente entre los libres.

## 4. Frecuencias iniciales y corrección exacta

Quedan $N$ cuadrados libres no destinados a la cola.
En ellos trabajamos con los cuadrados de lado $P$ de los
índices iniciales del §2. Escribamos $S$ para el vector del
lado derecho de (1) sin el error. Tomemos su representación
en esos cuadrados. Para un rectángulo $R$ se usan
$n_R|R|/P^2$ ejemplares de la cuadrícula respectiva.
Los coeficientes para los cuadrados procedentes de $U$
incluyen cantidades al menos proporcionales a $\lambda$
de ambas opciones de cada par.

La suma de los coeficientes difiere de $N$ en $O(G)$.
En efecto, multiplicando por $P^2$ se compara $|S|$ con
el área pendiente. Por (1) y (2), $|S|=|z|+O(G)$, pues las
cuentas posteriores del fondo ocupan solo $O(G)$ celdas,
fuera de sus cuadrados regulares originales. El área restante
también es $|z|+O(G)$. Escalemos los coeficientes por un mismo
factor para que sumen $N$. El factor tiende a uno y el cambio
total absoluto de los coeficientes es $O(G)$. Redondeemos a
enteros no negativos de suma $N$, bajando a la parte entera y
añadiendo las unidades faltantes a coeficientes distintos.
Se sigue teniendo la reserva de orden al menos $\lambda$.

Asignemos los $N$ cuadrados en orden de columna y, dentro
de cada columna, en orden de fila. Se dan lugares consecutivos
a cada tipo. El histograma calculado en todo el tablero hasta
$D$ difiere en $O(G)$ de la suma previa a ambas correcciones,
es decir de $S$. En efecto las celdas fuera de estos cuadrados
son $O(G)$. Las edades dentro, comparadas con las de sus piezas
aisladas, solo pueden cambiar en un entorno de radio $k$ del
borde del tablero, de las celdas excluidas o de las divisiones
entre tipos distintos. Las divisiones atraviesan a lo sumo
una columna parcial por cambio de tipo. Basta excluir esas
columnas y las vecinas, con área total $O(G)$ pues los tipos
son fijos. Entre cuadrados adyacentes de un mismo tipo
rectangular la fase de su cuadrícula coincide. En los demás
tipos se aplica el marco regular del §2. Esto justifica el
recuento aun si hay huecos entre los cuadrados asignados.

Sea $h'$ el histograma alcanzado. El error $z-h'$ es nulo
por encima de $D$ y su norma es $O(G)$. Su área es cero y
$d_j(z-h')=0$ para $j<a$, por (2) y el §3. Por tanto pertenece
al retículo (3) con $B=D$. Se corrige en $O(G)$ cambios exactos,
posibles por las reservas y $\lambda/G\to\infty$. Se usa una
copia de la opción solicitada en cada cuadrado reservado para
el cambio, dejando las demás intactas. El marco y la protección
de los cambios garantizan que sus efectos se suman. Esto prueba
TDFR1.

## 5. Control auxiliar

[Programa](control_tablero_de_frecuencias.py) y
[registro](tablero_de_frecuencias.log). Se comprueban contactos,
cuentas iniciales, redondeos y separación de edades en tableros
de prueba. La demostración es a mano.
