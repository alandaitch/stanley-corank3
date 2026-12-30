# Un peso exterior distinto

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos.
Trabajamos en su simplificación con las multiplicidades como pesos.
Los puntos de una recta $A$ se llaman centros y los demás exteriores.

**Teorema candidato UPED1, a mano.**
Fijemos enteros $m,a,b,c\ge1$ con $c\le b$.
Si la lista de pesos exteriores consta de un $a$ y $m$ copias de
$b$, y hay suficientes centros de peso $c$, el vector $h$ de
independientes de $N^*$ es una O-sucesión pura.
La cantidad suficiente depende solo de $m,a,b,c$.
No se limita el peso de los demás centros ni la cantidad de caídas.

El mecanismo de [Intercambiar alturas](INTERCAMBIAR_ALTURAS.md),
IAL1, se usa solo entre las columnas de ancho $b$.
La columna excepcional permanece en el extremo izquierdo.

## 2. Orden de los incrementos

Elegimos un centro simple $p$, es decir, cuyas rectas distintas
de $A$ tienen solo dos puntos.
Reservamos $R$ centros simples de peso $c$ distintos de $p$.
Como en [Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md),
IFC, §2, bastan $R+1+\binom{m+1}2$ centros de ese peso.

Sea $D$ la masa de los centros salvo $p$.
Usamos el tablero de [Transversales acotadas](TRANSVERSALES_ACOTADAS.md),
§2, poniendo al final el rayo de $A$.
Las columnas se numeran de cero a $m$.
La columna cero tiene ancho $a$ y las demás ancho $b$.
La altura final de la columna $i$ es
$$
                        H_i=D+(m-i)b .
$$
La edad de una celda es la distancia mínima a una marca avanzando
arriba o a la derecha. Ponemos $[u]=1+z+\cdots+z^{u-1}$ para
$u>0$ y $[0]=0$.

Los centros simples de fuera de la reserva distintos de $p$ se
ponen al principio en capas horizontales de sus propias alturas,
marcando en cada columna la esquina superior derecha de la capa.
Un rectángulo ordinario ocupa el ancho de su columna y tiene
altura $c$ con esa misma marca.

Queda una lista por cada centro no simple distinto de $p$ y por
cada recta sin centros. Las primeras tienen base $d$ igual al
peso del centro y sus grupos son las partes de la partición de
los exteriores por las rectas de ese centro distintas de $A$.
Cada lista por recta sin centros tiene base $d=0$ y un grupo con
los exteriores de esa recta. Los demás forman grupos unitarios.

En cada grupo numeramos los exteriores con sus índices de columna.
A cada uno le corresponde el incremento $v$ dado por la cantidad
de índices mayores en el grupo.
El aporte al histograma es $[a][d+bv]$ para el índice cero y
$[b][d+bv]$ para los otros índices. En efecto, al descomponer
la contribución de la recta ponemos primero el índice cero si
participa y último el centro si lo hay. Todos los exteriores
posteriores al que se considera tienen peso $b$.
Si $d=0$ los grupos unitarios agregados no aportan nada.

Sea $h$ el incremento del índice cero en la lista actual.
Asignamos los incrementos a las columnas en el orden
$$
           h,\ h-1,\ \ldots,\ 0,\ v_{h+1},\ldots,v_m ,
$$
donde los últimos son todos los de los demás grupos, puestos
en orden no decreciente. Esta asignación conserva el histograma
requerido porque solo permuta los incrementos con factor $[b]$.
Se cumplen
$$
     \sum_{\rm listas}h=m,\qquad
     \sum_{\rm listas}\sum_{i=1}^m v_i=\binom m2 ,
$$
tomando $v_i=h-i$ para $1\le i\le h$.
Cada pareja de exteriores se cuenta una vez, en la recta que determina.

## 3. Ajuste de alturas y contactos

Llamemos $Y_i$ a las alturas alcanzadas y sea $g=\gcd(b,c)$.
Al principio son iguales. En todo momento, al concluir cada
lista u operación, son iguales módulo $g$. En efecto, los
incrementos de una lista suman a cada altura un término común
$d$ más un múltiplo de $b$ y los rectángulos ordinarios la
aumentan en $c$.

Por IAL, §3, podemos modificar en las columnas $1,\ldots,m$
los residuos de las alturas módulo $c$ preservando su clase
común módulo $g$ y su suma módulo $c$. Basta sumar $ib$ para
pasar de residuos a etiquetas. En esta operación se mantiene la
clase común, por el mismo resultado. Si $c\mid b$ o $m=1$ no se
requiere ningún cambio para esta afirmación.
Las piezas de IAL se separan de otras piezas o listas por al
menos $3b$ filas ordinarias, igual que allí.
El contacto de esas piezas con la columna cero es válido para
todo $a$. Desde el borde derecho de esa columna una celda
ordinaria puede subir a lo sumo $c-1$ pasos para hallar su marca.
Durante las operaciones las marcas de la derecha están al menos
a $b$ pasos horizontales de ese borde.

Antes de colocar la lista ajustamos los primeros $h$ residuos
entre los del sufijo $1,\ldots,m$ para que sean iguales al de
la columna cero. Si $h<m$ podemos compensar la suma en la
última columna sin cambiar la clase común. Si $h=m$, todas
las parejas están en un grupo y es la única lista. En tal caso
las alturas iniciales ya son iguales.

Con rectángulos ordinarios elevamos las bases de las columnas
cero a $h$ a una misma altura. Elegimos luego las otras bases
de izquierda a derecha, cada una tan alta como permita su
residuo sin superar a la anterior. Las caídas sucesivas son
menores que $c$ y tomamos la altura común suficientemente grande
para la separación indicada. En cada columna marcamos la esquina
superior derecha del rectángulo de altura $d+bv_i$, con $v_0=h$,
omitiendo los rectángulos de altura cero.

En el tramo inicial las cimas sucesivas bajan exactamente $b$
y las abscisas de los bordes derechos aumentan exactamente $b$,
incluso al salir de la columna cero. En el resto, desde la
columna $h$, las cimas bajan menos de $c$ o suben.
Las sumas de coordenadas de las esquinas no decrecen.
En cualquier columna posterior una celda de la lista queda por
encima de la base, y las marcas ordinarias por encima de la lista
tienen suma mayor que la esquina indicada, aun si su altura fue
cero. Esto protege las edades, como en IFC, §4.
El cruce desde las celdas ordinarias tampoco mejora distancias
por $c-1<b$. Para las capas iniciales las cimas son constantes
y rige la misma comparación de sumas en todas las columnas.

## 4. Cierre

Al terminar las listas, $Y_0\equiv H_0\bmod c$ por la cuenta de
$h$ del §2. En el sufijo se tiene
$$
                \sum_{i=1}^m Y_i\equiv mD+b\binom m2
                        =\sum_{i=1}^m H_i \pmod c .
$$
Los $H_i$ están en la clase común módulo $g$, de modo que
aplicamos una última vez IAL, §3 y completamos con rectángulos
ordinarios hasta las alturas finales.

Hay a lo sumo $\binom{m+1}2$ listas. La cantidad de operaciones
de ajuste por lista está acotada por IAL, §3 en función de $m,b,c$.
El mismo argumento de reserva de IAL, §4, da una cota
$D-Rc+C(m,b,c)$ para las alturas usadas antes de completar.
En efecto, las bases $d$ ya están en $D-Rc$ junto con las capas
iniciales. El ajuste a la altura común requiere a lo sumo
$3b+m(c-1)+c$ filas adicionales sobre la mayor cima previa
para respetar la separación y los residuos.
Cada incremento cuesta a lo sumo $mb$ filas y cada operación
tiene la cota de IAL. Elegimos $Rc\ge C(m,b,c)+3b+c$.

La columna cero usa exactamente $R$ productos $[a][c]$ al
descontar las capas y listas del §2, por la cuenta de $h$.
El área restante en el sufijo después de descontar aquellas
mismas capas y listas es $mRbc$, por la cuenta de las demás
parejas. Cada operación en el sufijo da tantos productos $[b][c]$
como su área dividida por $bc$. La reserva aporta por tanto el
histograma requerido. Esto prueba UPED1. $\square$

## 5. Control auxiliar

El [programa](control_un_peso_exterior_distinto.py) adapta el de
IAL1. En 94 tableros con 359 listas hubo 197 ajustes de bases
comunes con $h>0$, 1 207 intercambios de etiquetas y 477
diagonales. El objetivo se computó por grupos, sumando los
pesos en orden inverso al del cálculo de incrementos.
El histograma de 7 058 731 celdas se obtuvo por sucesoras, sin
diferencias. Se reproduce el [registro](un_peso_exterior_distinto.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_un_peso_exterior_distinto.py | diff - un_peso_exterior_distinto.log
~~~
