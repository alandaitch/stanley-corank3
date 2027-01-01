# Bloques de filas con dos cortes mayores

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y notación

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos. Supongamos que sus clases paralelas tienen pesos uno, dos o tres, en cantidades $u,b,t$. Los puntos de peso tres tienen rango tres, $u\ge35$ y cada recta deja al menos seis puntos de la simplificación fuera. Si $r$ es el rango del dual y $h$ el vector de su complejo de independencia, basta $h_{r-2}\ge h_{r-3}$ para que $h$ sea una O-sucesión pura.

Extendemos [Bandas de triples](BANDAS_DE_TRIPLES.md), en adelante BT, al tramo $35\le u\le47$. También usamos [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), abreviado RT, y [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), abreviado TP. Conservamos las reducciones de BT y la notación
$$
 \begin{gathered}
 W=u+2b+3t-4,\quad c_L=(w_L-4)_+,\quad\delta=W-\sum c_L\ge0,\\
 D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 \sigma=D-J,\quad -g=D+\sigma,\quad\Lambda=h_r-D .
 \end{gathered}
$$
$w_L$ denota la masa de una recta. El tablero se forma quitando del triángulo de lado $W$ los triángulos de lados $c_L$ en intervalos disjuntos de la diagonal. Basta marcarlo de forma que las edades, distancias a una marca hacia arriba o a la derecha, no superen dos y haya exactamente $D$ doses y $J$ unos.

Sea $A$ una recta con el máximo de unitarios $a$ y ponga $v=u-a$. Entre los triples una recta $P$ alcanza el máximo $m$. Contamos $j$ triples y $h'$ dobles fuera de $A$. Así $t_0=t-j$ y $b_0=b-h'$ son los de $A$. Con $t_L$ el número de triples de $L$,
$$
 \tau=1-t+\sum_L(t_L-1)_+,\qquad
 R=\#\{L:t_L=0,\ w_L\ge3\},\qquad \sigma=\tau-R .
$$
El ancho con el mayor corte a la derecha es $K=W-\max c_L$. Las cotas de BT son
$$
 k\le K\le k',\qquad F_1\ge f,\quad -g\le y,\quad
 D\ge D_0,\quad\Lambda\ge L_*,\quad \sigma\le U .
$$
La letra $L_*$ denota aquí la cota final llamada $L$ en BT. $F_1$ suma sobre los unitarios la cantidad de rectas por el punto menos uno.

Se comienza con el recorrido de BT usando sus mismas pruebas en los perfiles y refinamientos. Para cada refinamiento que queda abierto se recorren todos los enteros $\tau$ de su intervalo. Los apartados siguientes tratan un valor fijo de $\tau$.

## 2. Un presupuesto para dobles y parejas

En una recta usemos $(i,l,p)$ para las cantidades de unitarios, dobles y triples. Defina
$$
 s_L=\begin{cases}
 c_L & p=0,\\
 i+l-1 & p=1,\\
 i & p\ge2,
 \end{cases}
 \qquad
 X=\sum s_L,\quad I=\sum_{p>0}l,\quad Y=\sum_{p>0}(1+[p\ge2])l.
$$
Se tiene $s_L\ge0$ y
$$
  W=\delta+X+2(\tau+t-1)+\sum (p-2)_++Y.                 \tag{1}
$$
En efecto es la expansión de $c_L$ en cada caso. Cada doble aporta al menos tres a $Y$. Ve los triples en dos direcciones o más, y con solo dos direcciones alguna contiene al menos dos triples. Si el doble es exterior a $P$, ve los $m$ triples de $P$ en direcciones distintas y otro triple aporta al menos una unidad más, ya sea por una dirección nueva o por una segunda incidencia en una de las anteriores.

Escribimos
$$
 S=u+t-m-b-2\tau,\qquad
 G=\begin{cases}a-1&t_0>0,\\(a+2b_0-4)_+&t_0=0.\end{cases}
$$
Como $s_A\ge G$ y $\sum(p-2)_+\ge m-2$, se tiene $G\le X\le S$. Si $m\ge3$, la recta $P$ contiene al menos
$$
 b_*=\max(0,b-\lfloor(S-G)/(m-2)\rfloor)
$$
dobles. Con $m=2$ tomamos $b_*=0$. Si $t_0<m$, se exige $b_*\le h'+1$ porque $A$ y $P$ son distintas. Actualizamos
$$
 k\gets\max(k,2(\tau+t-m)),\qquad k'\gets\min(k', W-3m+4-2b_*) .
$$
La primera mejora repite la de BT, §2, para el valor exacto de $\tau$. La segunda usa $P$. Si el intervalo es vacío o una exigencia de este párrafo falla, se descarta el caso. En $U$ se sustituye $\tau_1$ por $\tau$ en (2) de BT.

### Dos cotas de $\Lambda$

Sea $\mu_L=2-l-[w_L=2]$ en una recta sin triples y cero en las otras. Por TP, §5,
$$
 \Lambda=\sum\mu_L+b-2\tau-I .
$$
Además $I\le bt$ por las parejas de dobles y triples, y $2\tau+I+X\le u+2b+t-2$ por (1).

Afirmamos que
$$
 \begin{aligned}
 \binom i2+il &\le 3\mu_L+\tfrac12(a+3+2b)s_L,\\
 \binom i2 &\le \mu_L+4[p=0,\ w_L\ge3]+\tfrac12(a+3)s_L .
 \end{aligned}                                                     \tag{2}
$$
Con $p=0$ y masa al menos cuatro se tiene exactamente
$\binom i2+il=3(2-l)+(i+3)c_L/2$ y $3(2-l)\le 2-l+4$. Para masas dos y tres se comprueban las parejas $i,l$ directamente. Cuando $p>0$ se tiene $s_L\ge i-1$ y además $s_L\ge i$ si $l>0$. Así $\binom i2\le as_L/2$ e $il\le bs_L$.

Sumando la primera de (2) y usando las dos cotas de $I$ obtenemos, con $U_0=u(u-1)+2ub$,
$$
 L_*\gets\max\left(L_*,
 \left\lceil\frac{U_0-((a-3)_++2b)S}{6}\right\rceil-u-b-t+2,\
 \left\lceil\frac{U_0-(a+3+2b)S}{6}\right\rceil+b-2\tau-bt\right).  \tag{3}
$$
La parte positiva permite sustituir $X$ por su cota superior aun si $a=2$.

Ponga $M=\lfloor W/3\rfloor$. Si ya se resolvió el caso $\sigma\le-M$ por BT, §3, podemos suponer $R\le\tau+M-1$. Para estos casos la segunda desigualdad de (2) implica
$$
 L_*\gets\max\left(L_*,\binom u2-4(\tau+M-1)-
               \left\lfloor (a+1)S/2\right\rfloor-u-b-t+2\right).   \tag{4}
$$
Aquí se utilizó $2\tau+I+X\le u+2b+t-2$ otra vez.

## 3. Dos cortes y cotas de ancho

Sean $B,x$ los tamaños de los dos cortes mayores en ese orden, con $B=W-K$. Hay al menos dos cortes de tamaño dos o más porque los triples tienen rango tres. Para $r=1,2,3$ rectas, la suma de sus $(p-1)_+$ no pasa de
$$
        m-1,\qquad m_2=\min(t-1,2m-2),\qquad m_3=\min(t,3m-3),
$$
respectivamente. Para dos y tres se cuenta la unión de los conjuntos de triples y se suman a lo sumo una y tres repeticiones por intersecciones. Si alguno de los sumandos es cero basta la cota para menos rectas. Como $c_L\ge2(p-1)_+$,
$$
 \begin{aligned}
 2\le x&\le\min(B,K-2Z),\qquad Z=\tau+t-1-m_2,\\
 c&=\min(x,K-x-2(\tau+t-1-m_3))
 \end{aligned}                                                       \tag{5}
$$
da en $c$ una cota superior del tercer corte. Si $c<0$ la opción es imposible.

Aprovechamos el dato $B_0=w_A-4=W-v-3j-2h'$ si es positivo. Ponga
$$
   p_0=(t_0-1)_+,\qquad V=K-x-2(\tau+t-1-p_0-m_2).
$$
En los empates se coloca $A$ lo antes posible entre las dos rectas de corte mayor, si corresponde.

- Si $B=B_0$, tomamos $A$ como primera. Exigimos $x\le K-2(\tau+t-p_0-m)$ y, si $t_0<m$, también $x\ge3m-4$ por $P$. Sustituimos $c$ por $\min(c,V)$.
- Si $B>B_0$, pedimos $x\ge B_0$. Si hay igualdad tomamos $A$ como segunda y sustituimos $c$ por $\min(c,V)$. Si $x>B_0$, exigimos $B_0\le\min(c,V)$.

En cada caso la cota con $V$ resulta de excluir a $A$ y otras dos rectas. Entre las otras dos la suma de $(p-1)_+$ no pasa de $m_2$.

### Filas disponibles

Para usar $B$ a la derecha y $x$ inmediatamente a su izquierda, se toman en el orden de abajo arriba las siguientes anchuras garantizadas.
$$
 \underbrace{K,\ldots,K}_{B},\
 \underbrace{K-x,\ldots,K-x}_{x},\
 K-x-c,K-x-c-1,\ldots,1.                                          \tag{6}
$$
La cola se omite si el primer término es menor que uno. Las dos primeras partes dan anchuras exactas. Las demás son cotas inferiores porque cada corte restante mide a lo sumo $c$. En efecto, en la fila de índice $j$ contado desde uno se tienen al menos $W-j+1-c$ celdas salvo el recorte de las dos primeras posiciones de corte. Por encima de sus $B+x$ filas esta cota ya no excede $K-x$. También se permite intercambiar los dos cortes, aplicando (6) con $(W-x,x,B,c)$ en vez de $(K,B,x,c)$.

Hay una prueba más rápida, válida para todo el intervalo $[k,k']$. Se usan en (6) los argumentos
$$
 \left(k,W-k',0,\min(W-k,k'-2Z,\lfloor W/2\rfloor-Z)\right).
$$
El último es la cota del segundo corte de BT, §4. Las primeras $W-k'$ filas tienen el mismo ancho real $K\ge k$ y la cola es una cota inferior por el mismo argumento. Si se usa el borde derecho en esas primeras filas se alinea la construcción con el borde real. Se puede aplicar también a un ancho individual, tomando $k=k'=K$.

## 4. Concatenación de bloques de filas

Procesamos las filas de (6) desde abajo. En cada paso añadimos un bloque de $h$ filas, de ancho disponible $w$ igual al último ancho del bloque. Siempre podemos marcar todas las celdas sobrantes. Para un bloque registramos su diferencia local $\sigma=D-J$ y un intervalo entero para $D$. Los bloques son independientes. Las sucesoras de las celdas de edad dos quedan protegidas dentro de cada pieza o faltan en el tablero real. Las celdas de edad uno ya ven una marca, así que las demás marcas no pueden cambiar su edad.

Para usar una pieza de **borde** se exige que todo el bloque esté en una misma parte constante de las dos primeras de (6), con las precisiones del caso rápido. Las demás piezas son interiores. Usamos siempre el rectángulo común de ancho $w$.

### Opciones básicas

- Se puede marcar una fila completa. En una fila caben $i$ dominós horizontales para $2i\le w$, con $D=0,\ \sigma=-i$. En dos filas caben $i$ cuadrados de dos por dos, con $D=i,\ \sigma=-i$.
- En tres filas la franja interior de TP da $1\le D\le w-1,\ \sigma=-1$. Si se usa el borde la franja da $1\le D\le w,\ \sigma=0$.
- En una caja de altura $3i$ y anchura $w\ge5$ se puede realizar
$$
                2\le D\le iw-1,\qquad \sigma=-1 .
$$
Se usan las franjas con tres columnas comunes de RT, §5, que también se describen en [Uno o dos triples](UNO_O_DOS_TRIPLES.md), §3.2. Con $j$ ternas, $1\le j\le i$, sus anchuras se eligen entre tres y $w$, dando el intervalo $[3j-1,wj-1]$. Estos intervalos se solapan o son consecutivos. Se puede trasponer la caja. El control usa la primera orientación para $i\ge2$ y la traspuesta en cada grupo de $h\ge5$ filas con $w\ge3$, tomando $i=\lfloor w/3\rfloor$ y dando $2\le D\le ih-1$.

### Opciones con bandas y borde

Cada opción principal da un valor fijo de $D$ y de $\sigma$. Se admiten las siguientes.

1. Una pila de $p\ge1$ piezas de borde de tres columnas y seis filas de RT, §5, da $D=6p,\ \sigma=p$.
2. Si el bloque termina en la última fila de la primera parte de (6) y $x\ge3$, se admite una pila de $p\ge0$ piezas como en 1 y encima esta esquina de tres por tres, de arriba abajo.

~~~text
210
021
002
~~~

   Las celdas de edad dos de la fila superior y del extremo derecho tienen ausente la sucesora exterior, pues la anchura desciende en $x$ y se está en el borde. El cuadro central de edad dos tiene dos sucesoras de edad uno. La pila con esquina da $D=6p+3,\ \sigma=p+1$.
3. Para $s,z\ge1$ se colocan $z$ bandas interiores de RT, §3.3, lado a lado, con altura común $6s+5$ y ancho total $8z$. Dan $D=z(17s+7),\ \sigma=2sz$.
4. Se permite una banda traspuesta de altura ocho y ancho $6s+5$, con $D=17s+7,\ \sigma=2s$.
5. Las opciones 3 y 4 admiten una pila adicional de borde de tres columnas en el mismo bloque, de $s$ piezas para 3 y de una para 4. Se suman sus valores de la opción 1 y se marca el resto de esas tres columnas.

Con $w'$ columnas sobrantes, hay dos maneras de completar. Si la opción no exige borde y el bloque admite borde, se deja el sobrante a la derecha y se usan franjas de borde de tres filas. Puede añadirse cualquier cantidad de doses entre cero y $\lfloor h/3\rfloor w'$ sin cambio de $\sigma$. En cualquier opción con $w'\ge5$ se puede usar en el sobrante una caja con tres columnas comunes, ganando $2$ a $\lfloor h/3\rfloor w'-1$ doses y reduciendo $\sigma$ en uno. La caja va a la izquierda cuando el borde ya se usa. También se permite no usar complemento alguno.

### Procedimiento finito

Para cada prefijo de filas y cada suma de diferencias en $[-160,50]$ se guarda a lo sumo un intervalo no vacío de valores realizables de $D$. Se empieza con $[0,0]$ para el prefijo vacío y diferencia cero. Para añadir $h$ filas se suman los extremos de cada intervalo disponible del prefijo anterior con los del bloque, y se suma la diferencia. Si dos intervalos se tocan o son consecutivos se toma su unión. Si son disjuntos se conserva solo el de mayor extremo superior. Se ignoran las diferencias fuera del intervalo indicado. Estos descartes pueden perder soluciones, pero cada intervalo guardado sigue siendo realizable completo por inducción.

Se exige para cada diferencia pendiente $\sigma$ que el intervalo final contenga $[D_0,y-\sigma]$ cuando este no sea vacío. Esto es suficiente por $D+\sigma=-g\le y$. Si se obtuvo el resultado en las filas garantizadas, se marcan también todas las celdas de las demás filas.

## 5. Orden de las pruebas y registro

El [control](control_filas_con_dos_cortes.cpp) copia los criterios y el recorrido inicial de BT. Sus primeros tres apartados numéricos son $u$, el número acumulado de perfiles y el de refinamientos. Entre los refinamientos se cuentan aparte los que no resuelve directamente BT. Para estos y cada valor exacto de $\tau$ se procede en el orden siguiente, numerando desde cero.

0. Se descartan los datos incompatibles del §2.
1. Con la actualización de (3) de esta nota, se repiten las pruebas de BT para (3), (4) y las bandas de su §4. Desde aquí se exige siempre (3) de BT, que cubre $g\ge0$.
2. Se intenta el borde de $A$ de BT, §5.
3. Si se cumple (4) de BT, se ha cubierto $\sigma\le-M$. Se impone (4) de esta nota y se repiten las pruebas de la salida 1.
4. Se parte del intervalo de $\sigma$ de BT, §5, esto es
$$
 \tau-1-\binom{v+h'}2-b_0(v+h')-ah'\le\sigma\le U,
$$
   quitando $\sigma\le-M$ cuando se haya usado la salida 3 para esas diferencias. Si el mínimo pendiente es mayor que $-M$ se ensaya (5) de BT con ese mínimo como cota superior, primero en el intervalo de anchos y luego por anchos individuales. Si resulta, se incrementa el mínimo y se repite. La salida 4 corresponde a vaciar el intervalo.
5. Se intenta la prueba rápida para filas en todo el intervalo de anchos.
6. Se prueba ancho por ancho, omitiendo los que no permiten $x\ge2$ y aplicando el caso rápido de (6) para los demás.
7. En cada ancho que lo requiere se recorren los segundos cortes de (5) con los ajustes de $A$. Se admiten los dos órdenes en (6). Para cada opción de los datos debe funcionar al menos un orden o quedar demostrada la imposibilidad de la opción.

El programa recuerda los resultados para argumentos repetidos de (6). Se reproduce el [registro](filas_con_dos_cortes.log) con

~~~sh
clang++ -std=c++17 -O3 control_filas_con_dos_cortes.cpp -o filas
./filas | diff - filas_con_dos_cortes.log
~~~

Se recorrieron 207 038 perfiles y 3 724 452 refinamientos. Para los 215 200 refinamientos que quedaron abiertos tras BT se probaron 330 062 valores de $\tau$. Hubo 6 153 formas de (6) calculadas. Los recuentos por salida fueron

| Salida | Cantidad |
|---:|---:|
| 0 | 90 155 |
| 1 | 172 312 |
| 2 | 2 |
| 3 | 64 182 |
| 4 | 0 |
| 5 | 108 |
| 6 | 904 |
| 7 | 2 399 |

No quedó ningún caso pendiente del tramo $35\le u\le47$. Esto completa la prueba candidata. $\square$
