# Centros de peso dos con pesos exteriores arbitrarios

30 de diciembre de 2026. Prueba candidata.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos, con los pesos de su
simplificación dados por las multiplicidades. Fijemos una recta
$A$ y llamemos centros a sus puntos. Los otros $e\ge2$ puntos
tienen pesos $b_i$ con $K=\sum_i b_i$ y $b=\max_i b_i$.

**Teorema candidato CPDO1.** Para cada $K$ basta que haya
suficientes centros de peso dos para que el vector $h$ de
independientes de $N^*$ sea una O-sucesión pura. Se permiten
todos los pesos exteriores de esa suma y pesos arbitrarios en
los demás centros. No se acotan las caídas de $h$.

La prueba para $e\ge6$ es a mano, sin umbral explícito. Si $e\le5$
se aplica [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores),
asistido por cómputo, sin pedir centros de peso dos.
Para $K$ fijo solo hay una cantidad finita de listas de pesos
exteriores. Fijemos una lista con $e\ge6$.

## 2. Paridad y exteriores unitarios

Si hay a lo sumo un peso exterior impar, basta
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG2, con
$c=2$. Podemos suponer que hay al menos dos impares.
Si $K$ es par trabajamos con todos los índices.
Si $K$ es impar hay al menos tres pesos impares. Apartamos un
índice impar distinto de dos índices fijados de mínimo y máximo.
Sea $I$ la lista de índices que quedan activos y sea
$W=\sum_{i\in I} b_i$. Se tiene $2\mid W$ y $|I|\ge5$.

Si hay un exterior de peso uno, usemos
[Reservas por configuraciones](RESERVAS_POR_CONFIGURACIONES.md),
RPC1, con $a=1$ y $c=2$.
Usamos con probabilidad uno la lista que consta solo del índice
apartado, o la vacía si no lo hay. Así se cumple (1) de RPC1
tomando el índice de mínimo fijado. En su (2) usamos $s=2$ si
hay índice apartado y $s=0$ en otro caso. Se tiene
$W\ge b+4$, por lo que $W-s\ge\max(2,b)+1$.
Esto prueba el caso con unitarios exteriores.

## 3. Dos alturas aprovechables

En adelante todos los $b_i$ son al menos dos y $b\ge3$.
Se usará el método de RPC, pero girando los rectángulos de
los centros de peso dos para que las columnas de ajuste tengan
ancho dos. La altura menor aporta los cambios en edades bajas
aunque ningún peso exterior sea dos.

Sean
$$
          l=\min_{i\in I} b_i,\qquad M=W/2,\qquad R_d=[2][d],
          \qquad [d]=1+\cdots+z^{d-1}.
$$
Se cumplen
$$
             W\ge5l,\qquad W\ge b+4l,\qquad
             W\ge\max(8,2l+2,b+2).                                 \tag{1}
$$

**Observación CPDO2.** Sea $v$ un cambio entero en las edades
de cero a $b$, con $\sum v_j=0$ y $v_1=2v_0$.
Para $U$ múltiplo de $M$ suficientemente grande, en ancho $W$
y alto $2U$ se puede realizar el histograma
$$
                     U\sum_{i\in I} R_{b_i}+v.                       \tag{2}
$$
La fila superior tiene edad a lo sumo uno.

En efecto, por cada índice podemos poner $U/M$ bandas de su
altura $b_i$, con una marca en la esquina superior derecha de
cada rectángulo de ancho dos. La suma de alturas es $2U$.
Si $l=b$ aplicamos [Pulsos de pares](PULSOS_DE_PARES.md), PDP1,
con altura $l$ y ancho $W$. Si $l<b$, aplicamos RPC2 de
[Reservas](RESERVAS_POR_CONFIGURACIONES.md), §2, con sus parámetros
$a=2$, $c=l$, $L=b$, $A=W$, $\alpha=\gamma=U$.
La cota de ancho sale de (1).
Aquí se usa solo el lema de histogramas. Sus parámetros de altura
no tienen que ser los pesos de los centros. En la segunda parte
del lema se puede aumentar $\gamma$ por múltiplos de $M$ dejando
el exceso en bandas ordinarias, y lo mismo vale para $\alpha$.
Así para cualquier $v$ fijo basta tomar $U$ grande.
El resto de las bandas ordinarias se apila sin modificar las
cuentas porque en la fila superior de cada pieza se necesita
a lo sumo un paso. Esto prueba la observación.

## 4. Parte exterior al ajuste

Elegimos un centro simple $p$ y reservamos $R$ centros simples
de peso dos distintos de $p$. Un centro es simple si sus rectas
distintas de $A$ tienen solamente dos puntos. Basta tener
$R+1+\binom e2$ centros de peso dos, por unicidad de la recta
de cada pareja exterior. El número $R$ se fijará en el §5.

Seguimos RPC, §3. El tablero tiene una tira de ancho $K$ y alto
igual a la masa de los centros salvo $p$, y arriba la escalera
de los pesos exteriores. El histograma requerido es la suma
sobre las rectas $L$ que evitan $p$ de
$$
            T(L)=\frac{|L|-1-\sum_{x\in L} z^{a_x}+z^{w_L}}
                            {(1-z)^2},                              \tag{3}
$$
con $a_x$ el peso del punto y $w_L$ la masa de la recta.
Cada centro simple de peso $d$ salvo $p$ aporta
$[d]\sum_i[b_i]$. El área total coincide con la suma de los
coeficientes de (3) sobre las rectas. Este es el criterio
del tablero usado en RPC.

Apliquemos la construcción del §3 de RPC para separación dos
y límite de edades $B=b$. Precisamos su uso porque en aquella
nota se fijó el mínimo exterior en uno o dos. La parte del §3
para separación dos requiere solo que cada $b_i\ge2$, que
$B\ge b$ y que $B\ge3$. Todos los anchos de relleno a los que
se refiere esa construcción están disponibles por (1).
Recordemos los pasos.

* Para los centros simples no reservados salvo $p$ se ponen
  capas ordinarias al pie, en el mismo orden con anchos $b_i$,
  y después una protección de parámetro $b$. Así se tienen
  sus histogramas exactos.
* La escalera se rellena por rectángulos de lados $b_i,b_j$,
  de edad a lo sumo tres y déficit $2q_0-q_1$ nulo.
* Bajo la escalera se ponen las bandas del §3 de RPC para los
  centros no simples y las rectas sin centro. Una recta con
  masa exterior $w$ y centro de peso $d$, o $d=0$ si no hay
  centro, requiere para $j>b$ exactamente
  $\min\{w,(w+d-1-j)_+\}$ y su déficit es uno si $d=1$ y
  cero en otro caso. Esto sale de (3) porque $2\le b_i\le b$.
  Para $d\ge2$ se usan los anchos $w$ de los grupos del centro,
  con suma $K$, y las diagonales de suma local $w+d-2$ de RPC.
  Para $d=0,1$ solo hace falta una diagonal si $w+d-2>b$.
  Su ancho $\max(2,w+d-2-b)$ es a lo sumo $K-2$ y se coloca a
  la derecha. Se agrega una pieza de déficit por recta con
  $d=1$. El cálculo de RPC para los contactos conserva todas
  esas cuentas y no usa un exterior de peso exactamente dos.

Dejemos entre las capas del pie, con su protección, y las bandas
excepcionales un espacio de altura $2U$ para el ajuste y otra
protección de parámetro $b$ encima de ese espacio.
La altura de las bandas excepcionales menos la masa de los centros
no simples es no negativa y acotada en función de $K$.
También están acotados sus coeficientes hasta el índice $b$,
aun con $d$ arbitrario. En efecto sus cuentas altas ya son exactas,
la diferencia de áreas es acotada y las cuentas bajas pedidas
por (3) son acotadas por el número de incidencias en estas rectas.
El razonamiento es el de RPC, §3.

## 5. Ajuste y terminación

Fijemos un entero $\lambda$ en función de $K$ de modo que
$2\lambda$ cubra el exceso de altura anterior, las dos protecciones
y al menos dos filas sobrantes. Estas últimas se completan
encima de la segunda protección con el relleno de RPC de edad
a lo sumo tres y sin déficit. Ponemos $R=U+\lambda$.

Si se apartó un índice, ponemos en el espacio de ajuste a la
izquierda una columna de ese ancho. Usamos $U$ rectángulos
de alto dos con la marca en la esquina superior derecha.
Cumple la cuenta de ese índice para $U$ centros de peso dos.
Un cruce horizontal desde su borde derecho exige al menos un
paso y en el propio borde basta a lo sumo uno.
La protección de arriba cuesta al menos $b-1$ desde la última
fila, suficiente para todos los anchos. A la derecha, o en todo
el ancho si no se apartó índice, ponemos (2) inicialmente con
$v=0$. Su propia fila superior protege las edades.

Consideremos el histograma pedido menos el construido. Es un
cambio de suma cero por el área. Tiene $v_1=2v_0$ por las
cuentas exactas de déficit. Está soportado hasta $b$ porque
las $R$ copias requeridas de cada $R_{b_i}$ no pasan de ese
índice y todo lo demás tiene las cuentas altas correctas.
Su tamaño está acotado independientemente de $U$ y de los
pesos de los centros no reservados. En efecto las $U$ copias
ordinarias se cancelan y quedan solo las $\lambda$ copias por
índice y los errores acotados del §4 y de los rellenos.

Solo hay una cantidad finita de cambios posibles dentro de
esa cota. Tomamos $U$ suficientemente grande y múltiplo de $M$
para todos ellos. Entonces CPDO2 hace el cambio exacto sin
alterar el resto del tablero. Esto prueba CPDO1. $\square$

## 6. Control auxiliar

El [programa](control_centros_de_peso_dos.py) comprueba la
selección de índices y las cotas de ancho en las ramas aplicables
de las 287 742 listas no decrecientes de longitud de seis a nueve
con pesos de uno a doce. Para 158 geometrías en la rama del §3
compara el histograma de partida y el objetivo por rectas con
$U=M$ y $U=5M$. Se verifican la suma cero del cambio, el
empate en las dos primeras edades, el soporte hasta $b$ y la
igualdad de los dos residuos. Se apartó índice en 73 casos.
En 120 casos no había ningún exterior de peso dos.
Se recorrieron 15 916 470 celdas. Esta prueba auxiliar termina
antes de realizar el cambio con CPDO2.

El [registro](centros_de_peso_dos.log) se reproduce con Python
3.12 y aserciones activas.

~~~sh
python3 -B control_centros_de_peso_dos.py | diff - centros_de_peso_dos.log
~~~
