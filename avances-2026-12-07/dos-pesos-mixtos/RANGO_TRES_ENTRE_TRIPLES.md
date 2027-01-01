# Rango tres entre los triples con ciento cuarenta unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y datos de partida

**Teorema candidato asistido por cómputo.** Sea $N$ una matroide de rango tres sin lazos, con $u,b,t$ clases de tamaños uno, dos y tres respectivamente y ninguna otra. Sean $r$ el rango del dual y $h$ el vector de su complejo de independencia. Supongamos que

- las clases de tamaño tres tienen rango tres,
- $u\ge140$ y toda recta de la simplificación tiene al menos seis puntos fuera,
- $h_{r-3}\le h_{r-2}\ge h_{r-1}$.

Entonces $h$ es una O-sucesión pura.

Partimos de [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), abreviado TP. La comprobación numérica de esta nota solo se necesita en el §6, donde se verifican desigualdades afines en $u$. La construcción usa una franja de tres columnas para proteger un extremo a lo largo de muchas filas. En una segunda pieza se pueden pagar dos unidades adicionales de $D-J$ cada seis filas.

De TP tomamos la notación
$$
 \begin{gathered}
 n=u+2b+3t,\quad W=n-4,\quad T=h_r,\quad H=h_{r-2},\\
 D=H-h_{r-1},\quad J=h_{r-1}-T,\quad \sigma=D-J,\quad
 g=J-2D,\quad \Lambda=T-D,\\
 H=3D+\Lambda-\sigma,\qquad
 2\Lambda=F_1+g,\qquad g=\delta+\#\{L:w_L=3\}-F_3.
 \end{gathered}                                                    \tag{1}
$$
Aquí $F_i$ suma el número de rectas por punto menos uno sobre las clases de tamaño $i$. Si en una recta $L$ hay $u_L,b_L,t_L$ clases de cada tamaño, sean $w_L=u_L+2b_L+3t_L$ y $c_L=(w_L-4)_+$. Tenemos $\delta=W-\sum c_L\ge0$. Usaremos el tablero de TP, §2, con $H$ celdas y altura a lo sumo $W$. Las marcas dan las celdas de edad cero. Las de edad uno se alcanzan en un paso desde una marca, hacia abajo o hacia la izquierda. Las restantes deben alcanzarse en dos pasos. Basta obtener $D$ celdas de edad dos y $J$ de edad uno. Todas las celdas no usadas en las piezas que se describan se marcan.

## 2. Cuentas de incidencias

Definimos
$$
 \tau=1-t+\sum_L(t_L-1)_+,\quad m=\max_L t_L,\quad
 R=\#\{L:t_L=0,\ w_L\ge3\},\quad
 K=n-\max_L w_L.
$$
Se tiene $2\le m<t$, algún $c_L>0$ y $K<W$. Sea $A$ una recta con el máximo número $a$ de unitarios y $v=u-a$. Usamos también
$$
 E=\sum_{t_L>0}(u_L-1)_+,\quad Q=\sum_{t_L=0}c_L,\quad
 S=E+Q,\quad I=\sum_{t_L>0}b_L,\quad p=b+t-2 .
$$

Por TP, §§4 y 5, tenemos $\sigma=\tau-R$, $\tau\ge t-2$ y
$$
 S+2\tau+I\le u+2b+t-2,\qquad
 S+2\tau+b+(m-2)\le u+t-2.                                       \tag{2}
$$
La segunda incluye la mejora $m-2$. En efecto en una recta con $t_L\ge2$ se puede contar
$$
       c_L\ge 2(t_L-1)+(u_L-1)_+ +2b_L+(t_L-2).
$$
El cobro de tres unidades por doble en TP no usa el último sumando. Como $S\ge a-4$, se deduce $S\le u-p$ y $p\le v+4$.

Tendremos en cuenta las cotas
$$
 \begin{aligned}
 \max\big((m-1)(t-m),(t-1)(t-m)/m\big)
 &\le\tau\\
 &\le \min\left(\binom{t-1}2-\binom{m-1}2,\ (v+4+t-b-m)/2\right).
 \end{aligned}                                                     \tag{3}
$$
Para la primera cota inferior, además de $m-1$ en una recta con $m$ triples, las demás aportan a la suma de $(t_L-1)_+$ al menos $m(t-m)$ por parejas entre esa recta y su exterior. Para la segunda se cuenta cada pareja de triples con peso $2/m$. Las cotas superiores se obtienen contando todas las parejas de triples, descontando la diferencia en la recta de $m$, y aplicando (2). En particular
$$
                       2t+b\le v+9 .                             \tag{4}
$$
En efecto $2\tau+m-2\ge3t-7$. Si $m=2$ la diferencia es $(t-3)^2$ y si $m\ge3$ es al menos $(2m-5)(t-m-1)$.

Una cota para $D$ que se usará en ambos regímenes es
$$
                         D\ge 8{,}5\tau+55.                       \tag{5}
$$
Por (7) de TP, antes de su última estimación,
$$
 D\ge(t-m)u+m(2\tau-t+2)-t-\tau\ge (t-m)u+(m-2)\tau-2 .
$$
Escriba $e=t-m$. Si $m\ge11$ basta esa desigualdad. Para $m\le10$ y $e\le5$, por (3) tenemos $\tau\le e(e+2m-3)/2\le e(m+1)$ y $(10{,}5-m)(m+1)\le34$. Por tanto $D-8{,}5\tau\ge e(u-34)-2$. Para $m\le10$ y $e\ge6$ use $\tau\le(u+t-2)/2$ de (2), así
$$
 D-8{,}5\tau\ge(e-4{,}25)u-4{,}25(e+8)-2\ge55 .
$$

## 3. La región con margen grande

Demostraremos primero la suficiencia de
$$
                          K\ge36,\qquad\Lambda\ge5W.             \tag{6}
$$
Dejamos a la derecha el corte de una recta de masa máxima. Así el ancho del tablero es $K$. Si $g\ge0$, cada recta de masa tres usa algún unitario, por lo que $g\le W+F_1+u$. Así $F_1\ge\Lambda-(W+u)/2\ge4W$ y sirve TP, §3.1. Tomamos desde ahora $g<0$.

### 3.1. Franjas horizontales y celdas sobrantes

Agrupamos las filas de tres en tres desde abajo, con ceros hasta completar $W$ filas y descartando el último grupo incompleto. Hay $M=\lfloor W/3\rfloor$ grupos. Si las tres filas tienen un intervalo común de $l+1$ columnas, con $l\ge1$, podemos realizar en él $(D,J)=(l,l+1)$ por la franja interior de TP, §3. Se marca la fila superior y la última celda de la intermedia. En la fila inferior las primeras $l$ celdas de edad dos quedan protegidas por sus sucesoras internas.

La suma de las capacidades $l$ en el tablero inicial es al menos $(H-2K-W)/3$. Para un grupo de anchuras $x\ge y\ge z$ se pierde al usar $(z-1)_+$ a lo sumo $2(x-z)+3$ celdas. La suma de las diferencias, incluyendo la del grupo final completado con ceros, no excede $K$. En el último grupo incompleto alcanza con $2(x-z)$ de pérdida sin el tres adicional.

Cuando se han quitado algunas columnas desde la izquierda en cada fila, con cantidades no crecientes de abajo arriba y máximo a lo sumo $K$, se puede usar la misma regla en la intersección de los intervalos supervivientes. Sobre el número de celdas restantes la pérdida está acotada por $4K+W$. Basta sumar los cambios de extremo izquierdo y derecho en cada grupo, cada uno con factor dos. Esta cota vale también si queda vacía la intersección.

Una vez elegida una franja en la parte más a la izquierda de cada intersección utilizada, quedan a lo sumo dos intervalos libres por fila. Emparejando horizontalmente sus celdas se pierden a lo sumo $2W$ celdas. Cada dominó que se decida usar da $(D,J)=(0,1)$ marcando solo la derecha. Estas operaciones no modifican las edades dos protegidas.

### 3.2. Si $J-D\ge M$

Sea $x=J-D-M\ge0$, $y=D-x>0$, donde se usa $g<0$. Entonces
$$
                           H=4x+3y+\Lambda+M .
$$
Situamos $x$ cuadrados completos de dos por dos formando un ideal desde el origen. Es posible porque los cuadrados alineados dejan fuera a lo sumo $W+K$ celdas, por la cuenta de filas de TP, §3.1. Marcando únicamente las esquinas superiores derechas se cubren esos cuadrados con contribución $(x,2x)$ y las edades dos quedan protegidas.

Las franjas del §3.1 en las celdas restantes admiten capacidad total al menos $y$ porque $\Lambda\ge4K+W$. Se pueden usar $j\le M$ franjas con suma exactamente $y$, reduciendo la última si hace falta. Quedan $\Lambda+M-3j$ celdas, suficientes para $M-j$ dominós pues $\Lambda\ge 2W+M+j$. Esto da exactamente $D$ y $J$.

### 3.3. Bandas de ocho columnas

Para $s\ge1$ usamos un rectángulo interior de anchura ocho y altura $6s+5$. La tabla de edades se lee de arriba abajo. Se usan las ocho filas del primer bloque, $s-1$ veces el segundo bloque y por último las tres filas finales.

~~~text
00000000
00111000
11222100
22210210
21021210
21002210
02112100
00222100

11210210
22210210
21021210
21002210
02112100
00222100

00210210
00021210
00002210
~~~

Cada uno tiene una sucesora cero y cada dos tiene dos sucesoras no nulas dentro de la pieza, al menos una de edad uno. La interfaz de los bloques repetidos es siempre la misma porque el primero y el segundo terminan con la misma fila. Las contribuciones son
$$
                    D_s=17s+7,\qquad J_s=15s+7.
$$
En efecto para $s=1$ resultan 24 y 22 y cada repetición agrega 17 y 15.

### 3.4. Si $J-D<M$

Pongamos
$$
 s=\min\left(\left\lceil\frac{\sigma+M}{2}\right\rceil,
              \left\lfloor\frac{D-21}{17}\right\rfloor\right),
 \qquad a'=\min(3,s),\qquad m'=2s-\sigma .
$$
Entonces $s\ge1$ por (5) y $\sigma+M>0$. Tenemos $m'\le M+1$. Cuando el primer término determina el mínimo, $m'\ge M$. Si lo determina el segundo, (5) da $m'\ge3$ y $a'=3$ porque $D\ge u-2$ por la estimación anterior a (5).

**Corrección del cálculo de cabida.** En la primera versión se promedió incorrectamente $\max(B_1,W-23-B_2)$ para estimar la altura común de las 24 columnas. Se usan en cambio tres cotas de altura y un reparto que puede ser desigual.

Sean $B_1=W-K$ el corte máximo y $B_2$ el mayor de los restantes, o cero si no hay otro. Su suma no excede $W-2\tau$ porque dos rectas aportan a lo sumo $t-1$ a $\sum(t_L-1)_+$ y cada otra tiene $c_L\ge2(t_L-1)_+$. Así $B_2\le\lfloor W/2\rfloor-\tau$. Sea $X=\lceil W/2\rceil+\tau$. Las primeras $8i$ columnas para $i=1,2,3$ tienen altura al menos $W-8i+1-B_2\ge X-8i+1$, ya que el corte máximo elegido está a la derecha y $K\ge36$.

La banda $i$ del §3.3 se apoya abajo en las columnas de $8(i-1)$ a $8i-1$ y admite parámetro hasta $C_i=\lfloor(X-8i-4)/6\rfloor$. Son tres capacidades positivas no crecientes y
$$
 \sum_{i=1}^3 C_i
 =\sum_{i=1}^3\left(\left\lfloor\frac{X-4-2i}{6}\right\rfloor-i\right)
 =\lfloor X/2\rfloor-11
 \ge\left\lceil\frac{\tau+M}{2}\right\rceil\ge s .
$$
La segunda igualdad se verifica agrupando los tres enteros consecutivos $\lfloor(X-4)/2\rfloor-i$ antes de dividir por tres. La desigualdad usa $\lceil W/2\rceil-M\ge23$ por $W\ge145$. Damos una unidad a cada una de las primeras $a'$ bandas y repartimos el resto llenándolas de izquierda a derecha hasta sus capacidades. Así se obtienen alturas no crecientes.

Las franjas horizontales deben realizar todavía
$$
                         D'=D-17s-7a'\ge0 .
$$
Al quitar las bandas del tablero inicial la capacidad de las franjas del §3.1 baja como máximo en $16s+16a'$, ya que cada banda de parámetro $z$ quita ocho columnas en $2z+2$ grupos de filas. Por ello basta para la capacidad total que
$$
         H-2K-W-48s-48a'-3D'
          =\Lambda-\sigma-2K-W+3s-27a'\ge0.
$$
Esto se cumple por (6), $\sigma\le\tau\le W/2$ y $W\ge145$.

Si $m'\ge M$ podemos usar todas las franjas. Si $m'<M$, tenemos $D'\le16$ y $m'\ge3$ por la elección del segundo término. Los tres primeros grupos tienen capacidades al menos $9,6,3$, respectivamente. En efecto sus filas superiores tienen anchuras iniciales de al menos $K-2,K-5,K-8$ porque el tablero contiene el triángulo $x+y<K$. Se quitan como máximo 24 columnas y se reserva una para el fin de cada franja. Por tanto siempre podemos usar $j\le m'$ franjas con suma exacta $D'$.

Faltan $m'-j$ dominós. Quedan
$$
 H-48s-40a'-3D'-3j=\Lambda-\sigma+3s-19a'-3j
$$
celdas. Por (6), $m'\le M+1$ y $\sigma\le W/2$ hay al menos $2W+2(m'-j)$ celdas. Esto alcanza por el §3.1. El valor de $D$ es el requerido y la diferencia $D-J$ es $2s-m'=\sigma$. Queda probado (6).

## 4. Cuándo se obtiene el margen

La cuenta de los pares unitarios en TP, §5, da
$$
 \Lambda\ge \frac{u(u-1)-(a+3)S}{6}+b-2\tau-I
          \ge \frac{u(u-1)-(a-3)S}{6}-(u+p).
$$
La segunda desigualdad usa (2). Recordemos $p\le\min(u,v+4)$ y $W\le u+3p+2$.

Si $v\ge36$, se obtiene $\Lambda\ge5W$. En efecto si $a\le3$ alcanza $u(u-37)\ge96p+60$, válida por $u\ge140$. Para $a\ge3$ usamos $S\le u-p$. Basta
$$
                     u(v-34)+p(a-99)\ge60 .
$$
Es inmediato si $a\ge99$. Si $a<99$ sustituimos $p$ por $v+4$. La expresión es cóncava en $v$ y basta evaluar en $36$ y $u-3$. En $36$ el valor es $2u+40(u-135)$ y en $u-3$ es $u(u-37)-96(u+1)$. Ambos alcanzan. Además $K\ge v\ge36$, por lo que sirve (6).

Si $14\le v\le35$ empleamos los pares de unitarios a ambos lados de $A$ como en el §4 de [Mejora a cinco mil](MEJORA_5000.md). Para cada recta, el producto de sus números de unitarios en $A$ y fuera de ella no excede $(u_L-1)_+$ si hay triples. En las rectas sin triples no excede $\frac32(2-b_L-[w_L=2])+c_L$. Esta desigualdad se verifica directamente para masas dos y tres, y para masa al menos cuatro el lado derecho vale $u_L-1+b_L/2$. Al sumar y usar la identidad de TP, §5, obtenemos
$$
        av\le \tfrac32(\Lambda-b+2\tau+I)+S
           \le\tfrac32(\Lambda+u+p).
$$
De ahí $\Lambda\ge5W$, pues $2(u-v)v/3\ge6u+16(v+4)+10$ por concavidad en $v$ y evaluación en los extremos. Si $k=n-w_A\ge36$, otra recta deja fuera por lo menos $u-v-1\ge104$ unitarios. En consecuencia $K\ge36$ y usamos (6).

## 5. Piezas para el borde derecho

A partir de ahora el corte de $A$ queda a la derecha, con $B=w_A-4>0$. El rectángulo inferior de ancho $k$ y altura $B$ ocupa todo el ancho del tablero.

Para $\sigma>0$ ponemos $P=\sigma+1$. Afirmamos que basta
$$
             k\ge8,\quad B\ge6P,\quad
             D\ge6P+2,\quad 3D+3+2k\le kB .                      \tag{7}
$$
La siguiente pieza de tres columnas y seis filas se apoya en el borde derecho. Sus edades se leen de arriba abajo.

~~~text
000
111
222
210
021
002
~~~

Se obtiene $(D,J)=(6,5)$. Las únicas celdas de edad dos con una sucesora ausente están en el borde derecho, de modo que se pueden apilar $P$ piezas desde abajo.

Para $1\le h'\le2P$, en las $3h'$ primeras filas contadas desde arriba de esta pila, ponemos a su izquierda franjas de ancho $w_i$ entre 3 y $k-3$, uno por cada terna de filas. Se alinean los extremos derechos, adyacentes a la pila. En las tres columnas derechas de estas franjas se usan edades horizontales $210$ en todas las filas salvo la superior, donde se usa $100$. La primera columna de esta guarda no tiene marcas. En las restantes columnas de cada terna se usan edades verticales $0,1,2$ de arriba abajo. Ninguna de las edades dos se modifica por una marca externa. La contribución de las franjas es
$$
                    (D,J)=\left(\sum_i w_i-1,\ \sum_i w_i\right).
$$
Todos los valores de $D$ desde 2 hasta $2P(k-3)-1$ son posibles. Los intervalos $[3h'-1,(k-3)h'-1]$ son consecutivos o se superponen, por $k-3\ge5$.

Tomamos el mayor valor permitido que no exceda $D-6P$. Ya se obtuvo la diferencia $\sigma$. Si queda un resto $d'>0$ en $D$, se tiene $d'=D-2Pk+1$. Para este resto agregamos arriba franjas de borde de TP, §3, con $d'$ columnas de altura tres en total, alineadas a la derecha y usando todo el ancho salvo tal vez en la última terna de filas. Dan $(d',d')$. Entran porque $3d'+2k\le k(B-6P)$, de donde $3\lceil d'/k\rceil\le B-6P$. Esto prueba (7).

## 6. Control con pocos exteriores

Quedan $0\le v\le35$ con $v<14$ o $k<36$. Sean $h'$ y $j$ las cantidades de dobles y de triples exteriores a $A$. Definimos
$$
 b_0=b-h',\quad t_0=t-j,\quad s=v+h'+j,\quad
 k=v+2h'+3j,\quad B=a+2b_0+3t_0-4 .
$$
Se tiene $s\ge6$, $j\ge t-m$. Usaremos las tres expresiones
$$
 \begin{aligned}
 f&=as-\binom s2+v(a+b_0+t_0-1),\\
 z&=t_0s+j(a+b_0+t_0+s-2)-[m>t_0]m(m-2),\\
 y&=z-h'(a-s+1).
 \end{aligned}                                                     \tag{8}
$$
Tenemos $F_1\ge f$ por el conteo de exteriores de TP, §7. Además $F_3\le z$. Cada triple interior aporta a lo sumo $s$ por las agrupaciones de puntos exteriores y cada triple exterior aporta a lo sumo el número de puntos de la simplificación menos dos. Si $m>t_0$, una recta de $m$ triples es distinta de $A$ y cada triple en ella ahorra al menos $m-2$ agrupaciones en esa cota.

Cada doble exterior ve por lo menos $a-s+1$ unitarios interiores en rectas de dos puntos porque solo hay $s-1$ otros puntos exteriores. Esas rectas tienen masa tres. De (1) se sigue
$$
        -g\le y,\qquad 2\Lambda\ge f-y,\qquad
        \sigma\le\tau-h'(a-s+1).
$$
Si $h'=0$, también tenemos $R\le1+\binom v2+b_0v$. En efecto aparte de $A$, una recta sin triples de masa al menos tres contiene una pareja de unitarios exteriores o bien un unitario exterior y un doble de $A$.

### Comprobación de desigualdades

Para cada $v$ indicado se recorren $t\ge3,b\ge0$ con (4), luego $2\le m<t$. Sea $\tau_0$ el techo del máximo inferior de (3) y sea
$$
             \tau_1=\min\left(\binom{t-1}2,
                    \left\lfloor(v+4+t-b-m)/2\right\rfloor\right).
$$
Solo se usan los casos $\tau_0\le\tau_1$. Se recorren $t-m\le j\le t$ y $0\le h'\le b$ con $s\ge6$, conservando los casos con $v<14$ o $k<36$. Se escribe $q=\tau_1-h'(a-s+1)$. Cada expresión de la tabla es afín en $u$, con $a=u-v$. El control comprueba su valor en 140 y su pendiente. Las dos últimas columnas son mínimos tomados por separado.

| Expresión | Condición | Tuplas | Valor | Pendiente |
|---|---|---:|---:|---:|
| $f-2(W+k)$ | todas | 62 555 | 493 | 4 |
| $k(B-2)-3y$ | todas | 62 555 | 7 | 1 |
| $f-y-2(W+4k)$ | $h'>0$ o $1+\binom v2+b_0v\ge\tau_0$ | 62 549 | 67 | 2 |
| $k-8$ | $q>0$ en 140 | 19 718 | 0 | 0 |
| $B-6(q+1)$ | $q>0$ en 140 | 19 718 | 11 | 1 |

El valor de $q$ no aumenta con $u$, de modo que se controlan todos los casos que podrían dar $\sigma>0$.

Si $g\ge0$, la primera desigualdad alcanza para (3) del §2.1 de [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md). Ese criterio usa solo el tablero y los márgenes allí indicados. Si $g<0$ y $\sigma\le0$, se cumple la condición de la tercera fila porque $R\ge\tau$. Así $\Lambda\ge W+4k$, y $3\lceil-g/k\rceil\le B$ por la segunda fila. Se aplica (4) de la misma referencia con $R$ de ese criterio igual a $J-D$.

Finalmente, si $\sigma>0$, las dos últimas filas dan los dos primeros requisitos de (7). De (5) se obtiene $D\ge6(\sigma+1)+2$. Como $D=-g-\sigma\le y-1$, la segunda fila implica $3D+3+2k\le kB$. Se concluye por (7). Esto termina la prueba candidata. $\square$

## 7. Reproducción

[Programa](control_rango_tres_entre_triples.py) y [registro](rango_tres_entre_triples.log). Usar Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B control_rango_tres_entre_triples.py
~~~

Además de la tabla se verifican las edades de las bandas del §3.3 para los primeros 64 valores del parámetro, y 7560 rectángulos del §5 con distintos anchos internos. Estas verificaciones locales complementan las pruebas a mano.
