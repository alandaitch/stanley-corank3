# Un recorte para los pulsos con dos alturas grandes

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Conservamos la notación de
[Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md), PLAR.
Sean $2\le a\le l\le b$, $D=a+b-2$ y $R_t=[a][t]$, con
$[t]=1+z+\cdots+z^{t-1}$.
En un bloque de ancho $Ma$ las edades son las distancias mínimas
a marcas subiendo o avanzando a la derecha. Se exige edad máxima
a lo sumo $D$, y a lo sumo $a-1$ en la fila superior.
Los triángulos de predecesoras de cada marca a distancia menor
que $a$ deben ser internos y disjuntos. Sus histogramas pertenecen
al espacio
$$
      E_{a,D}=\{q\in\mathbb R^{D+1}:q_j=(j+1)q_0,\quad j<a\}.
$$

**Lema candidato URPP1, a mano.** Para cada $a$ hay una constante
$C_1(a)$ tal que si
$$
                   M\ge\max\{3\lfloor l/a\rfloor+C_1(a),
                                        \lfloor b/a\rfloor+1\},   \tag{1}
$$
todo funcional real $w$ no positivo sobre los histogramas de los
bloques y nulo en $R_l+R_b$ se anula en $E_{a,D}$.

La constante de PLAR1 que multiplicaba a $l$ se sustituye aquí
por una constante aditiva, con coeficiente de $l$ a lo sumo $3/a$.
Esto permite usar el lema con una cantidad acotada de exteriores
de pesos grandes.

## 2. Reducción de PLAR

Escribamos $W_t=w(R_t)$ en $a\le t\le b$.
Las bandas ordinarias de altura $t$ dan $W_t\le0$, de modo que
$W_l=W_b=0$. Si $W_a=0$, basta la segunda afirmación de PLAR1
aumentando $C_1(a)$ solo según $a$.
Para $l<10a^2$ podemos aplicar directamente la primera afirmación
de PLAR1 con ese mismo tipo de aumento. Supongamos entonces
$l\ge10a^2$, $W_a<0$ y normalicemos $W_a=-1$.

Por PLAR, §§2 y 3, al tomar $C_1(a)$ suficientemente grande
según $a$ obtenemos
$$
                   W_{ia}=-i\quad (1\le ia\le b)
$$
y una cota según $a$ para la norma de $w$ restringido a
$E_{a,a+10a^2-2}$. En efecto los pulsos solo piden ancho
$M\ge\lfloor b/a\rfloor+1$ y en la cota de la norma se usa un
cuadrado de lado fijo según $a$.
Escribimos $l=qa+r$, donde $1\le r<a$ pues $W_l=0$.

## 3. Una sola pieza de altura $l$

Dividimos el ancho en intervalos de $a$ columnas.
En todos salvo los dos primeros marcamos la esquina superior
derecha, con lo que cada uno aporta $R_l$.
En coordenadas desde uno ponemos en los dos primeros las marcas
$$
                            (a+r,2a),\qquad (2a,l).
$$
En el primero, por encima de la fila $2a$, se usan además
$q-2-r$ bandas de altura $a$ y $r$ de altura $a+1$, con marcas
en sus esquinas superiores derechas. Es posible porque $q\ge10a$.

Los triángulos de las bandas y de la marca alta están en sus
rectángulos respectivos. El de la marca baja está en las primeras
$2a$ filas de los dos intervalos, y no alcanza los otros triángulos.
En la fila superior están marcados todos los extremos derechos,
como se requiere.

Las primeras $a+r$ columnas en las $2a$ filas inferiores usan
la marca baja. Su suma $3a+r$ es menor que $4a$, primera suma
posible de las marcas sobre esas filas en el primer intervalo.
La edad máxima allí es $3a+r-2$. En las bandas del primer
intervalo se llega en el borde a la marca propia en a lo sumo
$a$ pasos. De las marcas a la derecha solo se puede alcanzar
la alta y las posteriores, a distancia horizontal de al menos
$a$ y a altura no menor. Los demás rectángulos ordinarios a
partir del tercero conservan sus edades. En el segundo intervalo
fuera del recorte inferior izquierdo de $r$ por $2a$ se usa
la esquina $(2a,l)$ y se mantiene la cota $D$.
El histograma total es por tanto
$$
   (M-2)R_l+[a+r][2a]+(q-2-r)R_a+rR_{a+1}+Q,\qquad
   Q=[a][l]-z^{(q-1)a}[r][2a].                                    \tag{2}
$$

## 4. Valor del recorte

Se tiene directamente
$$
                          Q+R_{l-a}=R_{qa}+R_{(q-1)a} .
$$
En efecto $R_l-R_{qa}=z^{qa}[a][r]$ y
$R_{l-a}-R_{(q-1)a}=z^{(q-1)a}[a][r]$. Las dos diferencias
suman el término recortado en (2). Por lo tanto
$w(Q)=-2q+1-W_{l-a}$.

Para comparar con PLAR, §4, pongamos también
$$
          F(x)=\sum_{j=0}^{x-2}(x-1-j)w_j
                     \qquad(0\le x\le a+b).
$$
Por la fórmula del rectángulo de PLAR, §4, se tiene
$W_t=F(a+t)-F(a)-F(t)$, luego
$$
                  F(ia)=iF(a)-\binom i2\qquad(1\le i\le q+1).
$$
Al desarrollar $(1-z)^2Q$ o aplicar (5) de PLAR con
$(p,h,u,v)=(a,l,r,2a)$ sale
$$
\begin{aligned}
  w(Q)
    &=F((q+1)a)+F(l-a)-F((q-1)a)-F(a)-F(l)\\
    &=-2q+1-W_{l-a}.
\end{aligned}
$$
Los productos $[a+r][2a]$ y $R_{a+1}$ están en el espacio de
norma acotada del §2. Por tanto el valor de (2) es
$-3q-W_{l-a}+O_a(1)$. Al ser no positivo implica
$$
                         W_{l-a}\ge-3q-O_a(1).
$$
El período del §5 de PLAR da $W_{l-a}+M-1\le0$, incompatible
con (1) para $C_1(a)$ suficientemente grande según $a$.
Esto descarta $W_a<0$ y termina la prueba. $\square$

## 5. Consecuencia sobre una tira de exteriores

En [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX1, supongamos $c$ fijo, $e\ge6$ y todos los pesos exteriores
suficientemente grandes según $c$. Supongamos además que existe
una sublista de al menos cuatro pesos con suma múltiplo de $c$.
Entonces la conclusión de RMEX1 vale sin pedir $e\ge E(c)$.
De nuevo la cantidad suficiente de centros de peso $c$ puede
depender de $K$, la suma de los pesos exteriores.

En efecto basta considerar $c\ge2$. En la primera alternativa
del §3 de RMEX1 usamos esa sublista en lugar de los pesos de un
mismo residuo. Si $l,d$ son su mínimo y máximo y $Mc$ su suma,
entonces $M\ge4l/c$ y $M\ge\lfloor d/c\rfloor+1$.
Para $l$ suficientemente grande según $c$ se cumple (1) con
$a=c$ y máximo $d$. Por URPP1 se obtiene la misma conclusión
sobre el funcional local. La masa elegida supera la cota fija
del §4 de RMEX1. En los otros pasos, $K$ y $K-\max_i b_i$
son suficientemente grandes según $c$, pues lo son los pesos
exteriores. Esto permite aplicar tanto la anulación con
$u=c$ de los §§4 y 5 como la generación del §7.
No queda ningún requisito sobre $e$ aparte de $e\ge6$.

## 6. Control auxiliar

El [programa](control_un_recorte_para_pulsos.py) verifica dos copias
apiladas en ancho $3a$ para todos los restos no nulos con
$2\le a\le15$ y $q=10a,10a+7$. Las columnas ordinarias posteriores
a las tres primeras no cambian el cálculo. En 210 bloques dobles
se revisaron las edades de 20 301 120 celdas, los empates y (2).
Se verificó la identidad del §4 con elecciones enteras de las
segundas primitivas sujetas a las igualdades de los múltiplos
y $W_l=0$.

El [registro](un_recorte_para_pulsos.log) se reproduce con
Python 3.12 y aserciones activas.

~~~sh
python3 -B control_un_recorte_para_pulsos.py | diff - un_recorte_para_pulsos.log
~~~
