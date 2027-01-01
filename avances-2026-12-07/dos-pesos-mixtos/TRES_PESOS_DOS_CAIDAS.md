# Dos caídas cuando los puntos de peso tres tienen rango tres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado candidato a mano

Sea $N$ una matroide de rango tres sin lazos, con pesos uno, dos y tres en su simplificación. Escribimos $u,b,t$ para las cantidades de puntos respectivos. Sean $n=u+2b+3t$, $r=n-3$ y $h$ el vector de los independientes de $N^*$.

Supongamos las condiciones siguientes.

- Los puntos de peso tres tienen rango tres.
- $u\ge1000000$ y cada recta deja por lo menos ocho puntos fuera.
- $h_{r-3}\le h_{r-2}\ge h_{r-1}$.

Entonces $h$ es una O-sucesión pura.

El valor 1000000 facilita las estimaciones. No se afirma que sea necesario. La prueba también da condiciones numéricas para tamaños menores. Se admite que la caída al penúltimo grado sea mayor que la caída al último. En ese caso no bastan piezas rectangulares de área a lo sumo cuatro de las usadas en [Cuadrados por rayos](CUADRADOS_RAYOS.md). El §3 usa una pieza de cien celdas hallada a partir de un patrón periódico.

## 2. Tablero y parámetros

Para cada recta $L$ escribimos $u_L,b_L,t_L$ para los números de puntos por peso y $w_L=u_L+2b_L+3t_L$. Contamos también las rectas de dos puntos. Ponemos $f_p=\#\{L:p\in L\}$ y
$$
 W=n-4,\quad T=h_r,\quad D=h_{r-2}-h_{r-1},\quad
 J=h_{r-1}-h_r,\quad F_i=\sum_{p:a_p=i}(f_p-1).
$$
Otras cantidades útiles son
$$
 c_L=(w_L-4)_+,\quad \delta=W-\sum_L c_L,\quad
 g=J-2D,\quad \Lambda=T-D.
$$

Usamos el tablero del §2 de [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md). A partir de la fórmula de diferencias, válida hasta grado $r-1$ sin que intervengan los puntos, se tiene
$$
 \delta=h_{r-2}-h_{r-3}\ge0,\qquad D=\sum_L(w_L-3)_+-(n-3).
$$
En el grado final aparece el término $F_3$. Invirtiendo el numerador se mantiene $F_1=3h_r-h_{r-1}$. Resulta
$$
 g=\delta+\#\{L:w_L=3\}-F_3,\quad
 F_1=2T-J,\quad 2\Lambda=F_1+g.                                  \tag{1}
$$

Sea $A$ una recta elegida de antemano y $k=n-w_A$. El tablero $B$ se obtiene del triángulo $x+y\le W-1$ de celdas enteras no negativas. Para cada $c_L>0$ se quita el subtriángulo dado por $x\ge z$, $y\ge W-z-c_L$, con intervalos $[z,z+c_L)$ disjuntos en $[0,W)$. Cuando $c_A>0$ su intervalo es $[k,W)$. El ancho es a lo sumo $K=\min(W,k)$ y la altura a lo sumo $W$. Si $k<W$, el rectángulo de ancho $k$ y altura $W-k$ desde el origen está completo. En efecto, los demás intervalos terminan a lo sumo en $k$.

El tablero tiene $|B|=T+D+J$ celdas. Para un conjunto de marcas $S$ dentro de $B$ denotemos por $\partial S$ la unión de $S$ con sus vecinas inmediatas a la izquierda y abajo de coordenadas no negativas. Basta marcar el tablero de manera que $\partial^2 S=B$, con $D$ celdas fuera de $\partial S$ y $J$ celdas de $\partial S$ fuera de $S$. Entonces hay exactamente $T$ marcas y cada una da un maximal $X^x Y^y Z^{r-x-y}$, como en la referencia. Llamamos edades cero, uno y dos al primer número de aplicaciones de $\partial$ que alcanza la celda.

## 3. Piezas y dos criterios de cobertura

En una columna de tres celdas, marcar únicamente la celda más alta no garantiza edad dos en la inferior. Una marca de la columna vecina podría alcanzarla. Para evitarlo, en este texto las columnas de tres se usan juntas en franjas horizontales, con el cuidado de borde que se especifica más abajo.

Un dominó vertical con marca arriba tiene $(D,J)=(0,1)$. Un cuadrado de dos por dos con marca en la esquina superior derecha tiene $(D,J)=(1,2)$. La pareja indica la contribución local al número de celdas de edades dos y uno.

Una franja interior de altura tres y ancho $l+1$ con $l\ge1$ lleva marcas en toda la fila superior y en la última celda de la fila intermedia. Tiene $(D,J)=(l,l+1)$. Las $l$ primeras celdas de la fila inferior están protegidas de las demás marcas porque sus dos sucesoras están dentro de la franja y no llevan marca.

En el borde derecho de un rectángulo de ancho completo del tablero se puede usar una franja de altura tres y ancho $l$, con su lado derecho en el borde y marcas en toda la fila superior. Entonces $(D,J)=(l,l)$. La celda de la derecha en la fila inferior carece de sucesora horizontal.

**Una pieza con $D>J$.** Fijemos $R=\{0,\ldots,9\}^2$ y
$$
 H=\{(x,y)\in\{0,\ldots,7\}^2:(8-x-7y)\bmod16\in\{3,4,5,9,12,15\}\}.
$$
Dejamos sin marcar $M=H\cup(H+(1,0))\cup(H+(0,1))$. Todas las demás celdas de $R$ llevan marca. La tabla da las edades de arriba abajo. El cero indica una marca.

~~~text
0000000000
0011100000
0022210000
1121021000
2221002100
2102100210
2100211210
0210022210
0021121000
0002221000
~~~

La verificación es local. Todo uno tiene un cero a la derecha o arriba. Cada dos tiene las dos sucesoras dentro de la pieza, ambas positivas y alguna igual a uno. Al contar hay 24 doses y 23 unos. Así $(D,J)=(24,23)$ y las edades se conservan al añadir marcas exteriores.

El patrón se obtuvo buscando clases de residuos en un toro. En $\mathbb Z/16$ se toma $S=\{0,1,6,7,10\}$ y $P=\{0,1,7\}$. El conjunto $S+P$ tiene diez elementos y $S+P+P$ llena el grupo. De ese modo seis residuos necesitan dos pasos frente a cinco que necesitan uno. La pieza anterior recorta ese fenómeno sin usar condiciones periódicas en el tablero.

### 3.1. Criterio con franjas interiores

Escribamos $\sigma=D-J$. Si $g\ge0$ y $F_1\ge4W$, basta el §3 de Dos caídas con unitarios. Ese argumento usa $g\ge0$, las identidades (1) y el ancho a lo sumo $W$. No depende de que los pesos sean uno y dos.

Si $g<0$, elija para $A$ una recta de **masa máxima**. Sean
$$
 L_0=\lceil 4D/K\rceil,\quad p=(\sigma+L_0)_+,\quad
 x=(-\sigma-L_0)_+,\quad y=D-24p-x .
$$
El criterio siguiente supone $D>0$, $K\ge20$ y
$$
 y\ge0,\qquad \Lambda\ge29p+4L_0+23W.                           \tag{2}
$$
Usaremos $p$ piezas de diez por diez, $x$ cuadrados de dos por dos, franjas interiores cuyos parámetros $l$ sumen $y$ y un dominó por cada franja que falte para llegar a $L_0$. Si hay $j$ franjas, sus contribuciones totales junto a las demás piezas son
$$
 24p+x+y=D,\qquad23p+2x+y+j+(L_0-j)=J.
$$
Todas las celdas sin pieza se marcan. Para la cabida usamos la identidad
$$
 |B|=3y+3L_0+100p+4x+\Lambda-29p-2L_0.                          \tag{3}
$$

Las filas del tablero tienen longitudes no crecientes. Agrupémoslas de abajo arriba de tres en tres, completando con filas vacías hasta tener $W$ filas y descartando al final las que no lleguen a un grupo de tres. Un grupo de longitudes $a\ge b'\ge c$ permite una franja con $l\le(c-1)_+$. La suma de las capacidades multiplicada por tres es al menos $|B|-4K-W$. En efecto, los grupos completos pierden a lo sumo $2(a-c)+3$ cada uno, las diferencias suman a lo sumo $K$ y el final pierde a lo sumo $2K$. Por (2) y (3) alcanza para $y$.

Además,
$$
 |B|=\binom{W+1}{2}-\sum_L\binom{c_L+1}{2}\ge WK/2,
$$
porque $\max c_L=W-K$ y $\sum c_L\le W$. La capacidad media por grupo es al menos $K/2-5\ge K/4$. Las capacidades son no crecientes. Si hay más de $L_0$ grupos, los primeros $L_0$ bastan para $y\le D$. Usamos los grupos iniciales hasta sumar $y$, reduciendo la última franja si hace falta. Cuando $y=0$ no se usan franjas.

Los grupos utilizados ocupan a lo sumo $3y+3L_0+5K$ celdas. Aquí se cuentan también sus sobrantes. Las diferencias entre las longitudes de las filas cuestan a lo sumo $2K$ como antes y la reducción en el último grupo cuesta a lo sumo $3K$. Queda arriba un tablero inferior después de trasladarlo al origen. Por (2) y (3) tiene al menos
$$
 100p+4x+\Lambda-29p-2L_0-5K
$$
celdas.

Como $px=0$, solo hace falta uno de los tamaños de cuadrado. Los cuadrados alineados de lado $s=10$ o $2$ dejan fuera a lo sumo $(s-1)(W+K)$ celdas. Se ve agrupando las filas de $s$ en $s$ desde abajo, incluyendo un último grupo completado por vacías. Cada grupo pierde a lo sumo $s-1$ veces la diferencia entre las longitudes extremas, más $s-1$ celdas por fila no vacía. Por (2) alcanzan los cuadrados. Se eligen formando un ideal de orden en sus índices, con lo cual las columnas restantes son intervalos. Al emparejar verticalmente las celdas de estos intervalos se pierde a lo sumo $K$ celdas. Queda lugar para $L_0-j$ dominós, otra vez por (2). Esto prueba el criterio.

### 3.2. Criterio con franjas en el borde

Elija ahora cualquier $A$ con $k<W$. Ponga $p=\sigma_+$ y suponga $D\ge24p$, además de $k\ge10$ cuando $p>0$. Basta que
$$
 T-J\ge130p+15k+k^2.                                              \tag{4}
$$
En el rectángulo inferior de ancho $k$ y altura $W-k$, coloquemos $p$ piezas de diez por diez, $q=D-24p$ columnas de tres en franjas de borde y $l=J-D+p$ dominós verticales. Se tienen exactamente $D$ celdas de edad dos y $J$ de edad uno. Las piezas de diez por diez se colocan en grupos horizontales de hasta $\lfloor k/10\rfloor$. Reservando franjas completas se gastan a lo sumo $200p+10k$ celdas pues $k/\lfloor k/10\rfloor<20$ cuando se usa esa división. Para las columnas de tres se reservan franjas de altura tres, con la última ajustada a la derecha. Consumen a lo sumo $3q+3k$ celdas. Para los dominós bastan $2l+2k$ celdas. El coste total no pasa de
$$
 200p+3q+2l+15k = D+2J+130p+15k.
$$
La parte de $B$ sobre ese rectángulo tiene a lo sumo $k^2$ celdas. De (4) y $|B|=T+D+J$ se sigue la cabida requerida.

## 4. El efecto del rango tres entre los triples

Llamemos triples a los puntos de peso tres. Pongamos
$$
 \tau=1-t+\sum_{L:t_L>0}(t_L-1),\qquad
 R=\#\{L:t_L=0,\ w_L\ge3\}.
$$
En la suma, las rectas con un solo triple tienen aporte nulo. Si $m=\max t_L$, entonces
$$
 t-2\le\tau\le t(t-m),\qquad \sigma=\tau-R.                      \tag{5}
$$
Para la primera cota fijemos un triple y quitemos de la suma las rectas que pasan por él. Su contribución suma $t-1$. Las restantes conectan los otros $t-1$ triples. En efecto, los pares en rayos distintos del triple fijado forman un grafo multipartito completo conexo por el rango tres. Cada recta puede reemplazarse por un árbol entre sus triples. Se necesitan al menos $t-2$ aristas en total. Para la cota superior, fuera de la recta con $m$ triples se puede pagar cada término $t_L-1$ por pares con al menos un extremo exterior. Hay a lo sumo $t(t-m)$ pares así. La identidad de $\sigma$ se obtiene de $J-D=\#\{L:w_L\ge3\}-1-F_3$.

Definamos
$$
 E=\sum_{t_L>0}(u_L-1)_+,\qquad
 I=\sum_{t_L>0}b_L,\qquad Q=\sum_{t_L=0}c_L.
$$
Para una recta con triples,
$$
 c_L=3t_L+2b_L+u_L-4\ge2(t_L-1)+(u_L-1)_++b_L.
$$
En las que tienen al menos dos triples, el lado derecho se puede aumentar en $b_L$. En efecto, la diferencia antes del aumento es $t_L+b_L+\min(u_L,1)-2$. Para $t_L=1$ es no negativa porque la recta tiene otro punto. Para $t_L\ge2$ alcanza al menos $b_L$.

Cada doble ve los triples en al menos dos rectas. Si solo hay dos, alguna contiene por lo menos dos triples. Al sumar se pueden cobrar por lo menos tres unidades por doble. De ambas formas de la cuenta obtenemos
$$
 E+Q+\delta+2\tau+I\le u+2b+t-2,
 \qquad E+Q+\delta+2\tau+b\le u+t-2.                            \tag{6}
$$
Con (5) resulta $b+t\le u+2$, $\tau\le u$ y $W\le4u+2$.

Hay suficientes celdas de edad dos para pagar las piezas caras. Cada triple ve a los $u$ unitarios en $u-\sum_{L\ni p}(u_L-1)_+$ grupos. Por tanto $F_3\ge t(u-1)-m E$. Toda recta de masa tres está incluida en $R$. De (1), (5) y (6) se sigue
$$
 \begin{aligned}
 D&=F_3-\delta-\#\{L:w_L=3\}-\sigma\\
  &\ge t(u-1)-m(E+\delta)-\tau\\
  &\ge (t-m)u+m(2\tau-t+2)-t-\tau\\
  &\ge (\sqrt u-4)\tau.                                          \tag{7}
 \end{aligned}
$$
Para la última línea usamos $2\tau-t+2\ge\tau$, $t\le3\tau$ y $(t-m)u/\tau\ge\max(u/t,t-m)$. Al agregar $m$, este último máximo llega al menos a $\max(u/t,t)\ge\sqrt u$.

## 5. Estimación por los pares unitarios

Sea $a=\max u_L$, $v=u-a$ y $d=v+b+t$. En una recta que alcanza $a$, se aporta por lo menos $a-4$ a $E+Q$. Por (6) y (5),
$$
 b+t\le v+6,\quad d\le2v+6,\qquad \tau\le v+4.                 \tag{8}
$$

Recordemos $T=1-u-b-t+\sum_L(|L|-1)$. Restando la fórmula de $D$ del §2,
$$
 \Lambda=\sum_{t_L=0}(2-b_L-[w_L=2])+b-2\tau-I.
$$
El corchete es un indicador. Para las rectas sin triples se tiene
$$
 \binom{u_L}{2}\le3(2-b_L-[w_L=2])+\frac{a+3}{2}c_L .
$$
Para masas dos y tres se comprueba directamente. Desde masa cuatro, al usar $u_L$ en vez de $a$ en el lado derecho, la diferencia con el izquierdo es $u_L b_L\ge0$. Para las rectas con triples, $\binom{u_L}{2}\le a(u_L-1)_+/2$. Al sumar sobre todos los pares de unitarios y usar (6),
$$
 \begin{aligned}
 \Lambda
 &\ge \frac{u(u-1)-(a+3)(E+Q)}6+b-2\tau-I\\
 &\ge \frac{u(u-1)-(u-v+3)(u-t-b+2)}6-2u .
 \end{aligned}
$$
En la última desigualdad, $b-2\tau-I\ge -u-b-t+2\ge-2u$. Si $d\ge5$, los dos factores no negativos del producto suman $2u-d+5$. Su producto es a lo sumo $(u-(d-5)/2)^2\le u^2-u(d-5)/2$. Por tanto
$$
                       \Lambda\ge u(d-31)/12.                   \tag{9}
$$

## 6. Aplicación cuando $d\ge10000$

Tomemos una recta de masa máxima para el §3.1. Toda recta deja al menos $v$ unitarios fuera. Por (8), $K\ge4997$. Tenemos $W\ge u$ y $W\le4u+2$. Por (9), $\Lambda\ge200W$.

Si $g\ge0$, por (1) se cumple $g\le W+F_1+u$. En efecto cada recta de masa tres tiene un unitario y se cuenta al menos una vez en $F_1+u$. Entonces $F_1\ge\Lambda-(W+u)/2\ge4W$, como se quería.

Si $g<0$, usamos las cantidades del §3.1. Tenemos $D\le|B|\le WK$, luego $L_0\le4W$ y $p\le\tau+4W\le5W$. Se sigue $29p+4L_0+23W\le184W$, suficiente para la segunda condición de (2). Si $p=0$, entonces $y=2D-J+L_0>0$. Si $p>0$, $x=0$ y (7) da
$$
 24p\le24\tau+24L_0\le24D/996+96D/4997+24 < D.
$$
Usamos $D\ge996$ porque $\tau\ge1$. Se cumplen todas las condiciones de (2).

## 7. Aplicación cuando $d<10000$

Elijamos una recta $A$ con $a$ unitarios. Sean $s$ el número de puntos exteriores y $k=n-w_A$. Tenemos $8\le s\le d$ y $k\le3s<W$. Por (8), $v\ge1$ y $d\le8v$. Como hay al menos un triple exterior, $k\ge s+2\ge10$. Por (5), (7) y (8) se cumple
$$
                 p=\sigma_+\le\tau\le5v,\qquad D\ge24p.
$$

Cada unitario de $A$ ve los $s$ puntos de fuera en grupos. En total se ahorran a lo sumo $\binom s2$ grupos respecto de verlos por separado. En efecto, un ahorro de $l-1$ por un grupo de tamaño $l$ se paga con pares de ese grupo. Cada par exterior se usa a lo sumo una vez. Cada unitario exterior ve al menos $|A|$ rectas por los puntos de $A$. Así
$$
 F_1\ge as-\binom{s}{2}+v(|A|-1).
$$
Por otra parte, las rectas que cortan $A$ y son distintas de ella aportan exactamente $|A|s$ a $\sum_L(|L|-1)$. Las que evitan $A$ aportan a lo sumo $\binom s2$. Luego $T\le|A|s-s+\binom s2$. Con (1) se obtiene
$$
 T-J=F_1-T\ge v(u-d-1)-2d^2\ge v(u-17d-1).
$$
Finalmente,
$$
 130p+15k+k^2\le650v+45d+9d^2\le v(1010+72d).
$$
Como $u\ge1000000$ y $d<10000$, se cumple (4). Esto termina la prueba candidata. $\square$

## 8. Control local y límites

[Programa](control_tres_pesos_dos_caidas.py) y [registro](tres_pesos_dos_caidas.log). Usar Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B control_tres_pesos_dos_caidas.py
~~~

En ocho geometrías por debajo de la cota del teorema se verificaron directamente los criterios del §3. Se calcularon todos los coeficientes del vector $h$ desde los subconjuntos generadores contados por cardinalidad. Se construyeron las marcas y se calcularon los divisores inmediatos en cada grado con filas binarias. Se contrastaron 1640 coeficientes y 60678 maximales. El programa compara además la tabla del §3 con la definición modular de la pieza y sus sombras.

Se verificaron también las desigualdades de cabida para quince geometrías con un millón de unitarios por conteo de incidencias, sin expandir sus tableros ni construir los ideales. La prueba a mano no usa los ejemplos. El rango de los triples es necesario para la cuenta de (6). Quedan fuera de este argumento los triples colineales, los pesos superiores a tres y la situación con más caídas.
