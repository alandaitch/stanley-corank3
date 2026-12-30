# Piezas de seis columnas para tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos, con $16\le u\le19$ clases de tamaño uno y $b\ge3$ de tamaño dos,
sin otros pesos. Suponga que los unitarios no son colineales, toda recta
deja al menos seis puntos de la simplificación fuera y $W=u+2b-5\le69$.
Sea $r=W+2$ y sea $h$ el vector del complejo de independencia de $N^*$.
Si
$$
              h_{r-3}\ge h_{r-4},\qquad h_{r-3}>h_{r-2},
$$
entonces $h$ es una O-sucesión pura.

**Corolario candidato.** Por [Franjas para tres caídas](FRANJAS_PARA_TRES_CAIDAS.md),
abreviado FT, el resultado vale para todo $u\ge16$ sin cota superior
sobre $W$, con las demás hipótesis del teorema.

Usamos la notación de FT, §1, y de
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
abreviado TC. Para $Q(x)=x(x-1)/2$, $T(x)=Q(x+1)$, cortes
$c_L=(w_L-5)_+$ según las masas de las rectas,
$B=\max c_L$, $K=W-B$, $D=W+K$, $\delta=W-\sum c_L$, se tiene
$$
 W\ge17,\qquad K\ge6,\qquad\delta\ge0,\qquad
 H=h_{r-3}=T(W)-\sum T(c_L),\qquad k=H-h_{r-2}>0 .
$$
Usamos los parámetros $C,M,F,S$ y las identidades (1) de FT.
Podemos suponer $F\ge D$ por FT, §2. Esa prueba requiere solo $u\ge16$
y en dicha rama da $W\ge21$ por (2). En todo lo que sigue vale el §3 de
FT. El uso de $W\ge21$ allí, para disponer de seis filas en la primera
franja si $K\le8$, sigue siendo válido con $W\ge17$ pues $B\ge9$.

## 2. Ocho piezas

En la tabla cada palabra da las filas de edades desde arriba,
cada fila de derecha a izquierda, de una pieza de ancho seis y altura
$n$. Los ceros son las marcas.

| $n$ | $k$ | $C$ | $M$ | $F$ | Palabra |
|---:|---:|---:|---:|---:|---|
|6|6|11|−4|2|010101121212012323123012012123123230|
|10|10|18|−5|1|010101121212012323123012012123123230012011123101012212123323|
|10|11|18|−5|2|010101121212012323123012012123123230012011123122012233123301|
|12|12|22|−7|1|010101121212012323123012012123123012012123123230012011123101012212123323|
|12|13|22|−7|2|010101121212012323123012012123123012012123123230012011123122012233123301|
|14|14|26|−9|1|010101121212012323123012012123123201012312123012012123123230012011123101012212123323|
|14|15|26|−9|2|010101121212012323123012012123123230012011123122012233123301012012123101012212123323|
|14|16|25|−6|2|010101121212012323123012012123123230012011123122012233123301012310123011012122123233|

Cada entrada positiva vale uno más el mínimo de las sucesoras presentes,
arriba y a la derecha. Ambos bordes tienen edades a lo sumo uno. Por
tanto son piezas protegidas y pueden yuxtaponerse. El control verifica
estas condiciones, cuenta las cuatro edades y comprueba en cada pieza
$$
          M\le0,\qquad C\le 2k,\qquad C-6n/4\ge k/4 .               \tag{1}
$$

Tomemos el tablero con un corte máximo a la derecha y sean $a_x$ cotas
inferiores no crecientes para las alturas de sus columnas $x=1,\ldots,K$.
Sea $q$ la cantidad de cuadrados completos alineados de dos por dos.
Para aprovechar (1) basta el siguiente criterio.

* Se tiene $C-q\le\lceil k/4\rceil$.
* En franjas verticales de seis columnas, con alturas disponibles
  $a_6,a_{12},\ldots,a_{6\lfloor K/6\rfloor}$, se pueden apilar piezas de
  la tabla con suma de sus $k$ igual al valor pedido y suma de sus $F$
  a lo sumo $F-D+2$.

En efecto, se ordenan las pilas por alturas usadas no crecientes.
Siguen entrando pues la $i$-ésima altura usada más grande exige al menos
$i$ franjas que la alcancen. Ocupan así un ideal de orden de cuadrados
completos, ya que todas las dimensiones son pares. Por (1) el consumo
$C_0$ no supera $C$, y la ganancia frente a los cuadrados ocupados es
un entero al menos $\lceil k/4\rceil$. Por tanto se puede extender el ideal
con $C-C_0$ cuadrados ordinarios. Se termina con colores por (5) de TC.

La segunda condición se prueba guardando para cada $0\le j\le k$ el
mínimo coste en $F$ para realizar $j$ treses. Antes de usar franjas solo
es finito el coste cero para $j=0$. Al abrir una franja, la tabla
anterior sirve para altura cero. Para cada altura $y$ creciente se toma
el menor de los costes a altura $y-1$ y los obtenidos agregando una
pieza de altura $n\le y$, $k'=k_{\rm pieza}\le j$, a la posición
$j-k'$ de la tabla a altura $y-n$. Se conserva la tabla de la altura
disponible al pasar a la siguiente franja. Quitar la última pieza de
una pila no vacía muestra que el mínimo es exacto para este criterio.

## 3. Ensayos con uno o dos cortes finales

Con cotas inferiores $f,m,c,H_-$ de $F,M,C,H$ y superior $L_*$ de
$L=H-4q$ se hace la prueba de FT, §5, pasos 1 a 3, tomando $x=f$
después de incorporar las otras cotas a $f$. Para $C-q$ usamos
$$
           r_0=\left\lfloor\max(0,2L_*+k-f-3m)/8\right\rfloor ,
$$
también al recalcular en el paso 3. Es válido por la integridad y
$8(C-q)=2L+k-F-3M$. Si los tres pasos no bastan, se prueba el §2 con
$r_0$ y $f$ en lugar de $C-q$ y $F$, usando los datos originales
anteriores al paso 3.

En el desglose más fino fijamos el segundo mayor corte $t$, con $t=0$
si hay un solo corte positivo. El último sigue siendo uno de tamaño $B$.

**Orden de AS.** En el primer orden de FT, §4, se puede mejorar la
altura a
$$
                a_x=\max(B,W-x-t+1)
$$
pues el corte que cubre la columna, si lo hay, termina a más tardar en
$x+t-1$. Para $W$ par usamos además $L\le W+\lfloor\delta/2\rfloor$,
por la fórmula de [Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), §2,
$$
 L=V_{\rm tot}+(3\delta-o)/2,\qquad V_{\rm tot}\le W-\delta ,
$$
con $o$ la cantidad de cortes impares verdaderos.

**Orden creciente.** Se colocan las $\delta$ libres primero, luego
los cortes de menor a mayor. Para $x>K-t$ usamos $a_x=B$.
Para las primeras $K-t$ columnas usamos la cota de FT, §4, segundo
orden, cambiando $K,B$ a $K-t,t$ en el cálculo de $e_x$ y conservando
$a_x=W-e_x$. Quedan $K-t$ posiciones en las que todo corte tiene
tamaño a lo sumo $t$. Para $t=0$ son todas libres y $a_x=W-x+1$.

Se usa $L\le D$. Si $W$ es impar, $K$ es par y $K>2t+2$, se usa
$$
                   L\le 2K-2-[\delta=0].                            \tag{2}
$$
Para probarlo sean $h_x$ las alturas reales y $b_0$ la cantidad de
índices pares con $h_x$ impar. Tenemos $h_K=B$ en la rama con $B>0$
donde usaremos (2), y contando por parejas,
$$
 L=\sum_{x\text{ impar}}(h_x-h_{x+1})+2b_0 .
$$
Así
$$
     2K-L=W-h_1+\sum_{\substack{x<K\\x\text{ par}}}(h_x-h_{x+1})
                            +2(K/2-b_0).
$$
El primer término es al menos $[\delta=0]$. Si $b_0<K/2$ se concluye.
De lo contrario no hay dos libres, pues darían $h_2=W-1$ par. La
columna dos pertenece a un corte que termina en un índice $y\le t+1$,
par por la imparidad de $h_2=W-y$. La columna $y+2$ pertenece a un
corte que termina en un índice $z\le y+t+1\le2t+2<K$, par también.
Hay una caída positiva en ambos índices pares $y,z$. Esto prueba (2).

## 4. Parámetros del barrido

1. Se toman $6\le K\le69$, $\max(17,K)\le W\le69$. Se usa el primer
   ensayo de FT, §5, con $u_0=16$, el mismo intervalo de $k$, las mismas
   cotas y el primer orden. En caso de que el ensayo del §3 no baste y
   $B=0$, se verifica $15k+8W+\max(D,f_*)>2H$. Esto excluye el caso por
   $C\ge2k+\delta$ y $\delta=W$.
2. Para $B>0$, si hace falta, se usan los datos de la recta de corte
   máximo de FT, §5, imponiendo $16\le u\le19$ y manteniendo sus
   filtros y los dos órdenes originales. Escribimos $i,l$ para los
   unitarios y dobles sobre esa recta y $A,G,Z$ para los conteos de
   parejas de FT tras retirarla. Denotamos por $f$ la cota inferior
   final de $F$ que incluye $D$ y $k+m+s$. Sea $U=T(W)-T(B)$.
3. Cuando no baste ninguno de los dos órdenes se recorre
   $0\le t\le\min(K,B)$ y se etiqueta la segunda recta como sigue.

Para $t>0$ se recorren enteros $a,h$ de unitarios y dobles con
$$
 a+2h=t+5,\quad 0\le a<u,\quad 0\le h\le b,\quad
 d_2=u+b-a-h\ge6,\quad (i+a-u)_++(l+h-b)_+\le1 .
$$
La última condición es necesaria por intersección. Se mejora $f$
tomando el máximo $f_1$ con
$$
                (u-a)(a+h-1)+
                \max(ad_2-Q(d_2),(a-1)(W-t)/4)
$$
por (8) de TC, con redondeo hacia arriba. Para $t=0$ se pone
$a=h=0$, $f_1=f$ y $\delta=K$. En ambos casos se exige
$A\ge Q(a)$, $G\ge ah$, $Z'=Z-Q(h)\ge0$ por conteo de parejas.

Se recorre $0\le\delta\le K-t$ respetando lo anterior y se define
$$
      e=K-t-\delta,\qquad R=k+\delta-[t>0],\qquad e\le Rt .
$$
En efecto, después de las rectas retiradas quedan cortes de longitud
total $e$ y $R$ rectas de masa al menos cinco por (1) de FT.
Los nuevos límites para los ensayos son
$$
\begin{aligned}
 H_-&=U-T(t)-\lfloor e/t\rfloor T(t)-T(e\bmod t),\\
 H_+&=U-T(t)-e,\qquad c'=\max(c,2k+\delta),\\
 f'&=\max(f_1,i+a-u-2Z'+3R+e).
\end{aligned}
$$
Los dos términos finales de $H_-$ son cero para $t=0$. Las cotas de
área siguen por convexidad y $T(x)\ge x$ para $x$ entero no negativo.
La mejora de $F$ se deduce de que para cada recta restante con
$I$ unitarios, $J$ dobles y $w=I+2J$ vale
$$
                 I\ge -2Q(J)+3[w\ge5]+(w-5)_+ .
$$
Para $w\ge5$ la diferencia es $(J-1)(J-2)$ y para $w<5$ es inmediata.
Se suma usando $F=\sum I_L-u$ sobre todas las rectas. Por (1) de FT
se exige $8c'+3m+f'-k\le2H_+$. Se prueban ahora los dos órdenes del
§3 con $f',m,c',H_-$. Este es el último nivel del barrido.

## 5. Resultado y reproducción

El [control C++17](control_piezas_de_seis_columnas.cpp) debe ejecutarse
con las aserciones activas. Se reproduce el
[registro](piezas_de_seis_columnas.log) desde la carpeta de esta nota.

~~~sh
c++ -O3 -std=c++17 control_piezas_de_seis_columnas.cpp -o control_piezas_de_seis_columnas
./control_piezas_de_seis_columnas | diff - piezas_de_seis_columnas.log
~~~

Se probaron 227 441 ternas de $K,W,k$, 137 878 casos con una recta
etiquetada y 387 833 con el segundo corte fijado, tras los filtros
correspondientes. En los dos últimos niveles se usó el segundo orden
para terminar en 6 458 y 1 039 casos respectivamente. El §2 terminó
28 445 ensayos. Ningún caso quedó pendiente. Esto completa la prueba
candidata. $\square$
