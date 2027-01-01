# Dos sectores y la masa media por centro

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado para pesos distintos en ambos conjuntos

Sea $N$ simple de rango tres con pesos enteros positivos. Partimos los puntos en una base $Q$ y un conjunto de centros $T$, ambos no vacíos. Ninguna recta contiene tres centros. Para cada centro los puntos de $Q$ se reparten según las rectas que determinan con él. Incluimos los grupos de una letra. Sea $K$ la mayor masa de uno de esos grupos en todas las listas.

Ordenamos los centros por peso no decreciente salvo el último, de peso libre. Si hay al menos dos centros, sean $B$ el peso mínimo y $\Delta$ la diferencia entre el mayor y el menor peso entre los centros **excluido el último**.

**Teorema.** Supongamos
$$
 B\ \ge\ 28\Delta +84K. \tag{1}
$$
Si la base $Q$ es uniforme y los grupos de su lista con el primer centro tienen a lo sumo dos puntos cada uno, el vector $h$ del dual de la expansión es una O-sucesión pura. En general basta que la base admita la proyección para algún orden de su lista con el primer centro, en el sentido de §2. Con un solo centro basta esa entrada.

En particular se admiten todas las ternas mixtas compatibles con la geometría, en una base uniforme de pesos arbitrarios, sin condición de coloración ni de grado en el grafo de centros. Si el máximo peso de la base es $u$, basta en este caso $B\ge28\Delta+168u$. Se admiten también rectas mixtas con cualquier cantidad de puntos de $Q$ bajo la hipótesis de entrada y usando el $K$ definido arriba.

La prueba es a mano. Para una base de peso común véanse [Dos órdenes de centros](DOS_ORDENES_CENTROS.md) y [Franja fija](FRANJA_FIJA_CENTROS.md). Para la idea de alternar dos sectores se ha usado también la investigación de [Franjas de centros](FRANJAS_CENTROS.md). Aquí los pesos de la base no necesitan estar en una franja de ancho pequeño, y el ancho permitido entre los pesos de los centros crece con el mínimo de esos pesos.

## 2. Palabras y coordenadas

En el resto de la prueba dividimos las masas por $K$. Escribimos
$$
 b=B/K,\quad \sigma=\Delta/K,\quad d=4\sigma+12,\quad p=2\sigma+3,\quad D=w(Q)/K.
$$
Así $b\ge7d$ y $p\le d/2$. Las letras de centro que aparecen en las palabras pesan entre $b$ y $b+\sigma$.

La fila $m$ pertenece al centro que tiene $m$ centros anteriores, con $m$ desde cero. Su palabra tiene $m$ bloques que contienen un centro cada uno. Cada uno consiste en su centro individual o en ese centro junto con el grupo de $Q$ en la misma recta con el centro de la fila. En este segundo caso lo llamaremos mixto. Los otros grupos de $Q$ son los bloques ordinarios de la fila. Estas son exactamente las masas de los rayos de la contracción en los puntos presentes. Podemos ordenar libremente los bloques.

La condición de entrada es la existencia de un ideal puro para la serie del dual de la expansión de $Q$, de grado máximo $w(Q)-3$, cuya proyección en dos coordenadas esté en la escalera de los cortes de la fila cero, para algún orden que tenga en un extremo el grupo de la recta con el segundo centro si lo hay. Se usan aquí los pesos originales y en rango inferior a tres se toma el vacío. Si $Q$ es uniforme y los grupos iniciales son de uno o dos puntos, sirven las cajas de tres segmentos de [Reducción de pesos, §5](REDUCCION_PESOS.md) en el orden abierto de los puntos. Dados dos cortes internos distintos de la lista abierta, sobrevive al menos uno de los cortes entre ellos, extremos incluidos, pues no se borran dos consecutivos. Esto cubre la proyección de cada caja.

Denotemos por $S_m$ la masa de la palabra, por $\mu_m$ el promedio de los pesos de sus $m$ centros para $m\ge1$, y por $W$ el peso de la letra de centro que entra de la fila $m-1$ a la $m$. Entonces
$$
 S_m=m\mu_m+D=S_{m-1}+W,\qquad
 0\le k(\mu_m-\mu_{m-1})\le\sigma
 \quad(m\ge2,\ 0\le k\le m).
$$
La última comparación usa que $W$ es máximo. Un corte viejo necesita un corte nuevo con avance en $[0,W]$. Por el [lema de zonas](G2_CON_PESOS.md), solo los bloques mixtos pueden impedirlo. Para un mixto de masa $a$ e inicio $s$ basta evitar los cortes antiguos en $(s,s+a-W)$, intervalo de longitud a lo sumo uno. Se puede leer desde cualquiera de los extremos, pues invertir ambas palabras cambia el avance de $v$ a $W-v$. El corte total antiguo nunca queda prohibido porque $s+a-W\le S_{m-1}$.

Sea $r_m$ la masa del grupo ordinario de la fila $m$ en la recta con el centro de la fila siguiente, o cero si no hay grupo o fila siguiente. En esa recta no hay otro centro. Al pasar de $m-1$ a $m$ el bloque del nuevo centro individual o mezclado tiene masa **exactamente** $W+r_{m-1}$. Si $r_m>0$ su grupo es un bloque ordinario distinto de éste. Todas las $r_m$ están entre cero y uno.

## 3. Filas iniciales con mucha masa de base

Definimos
$$
 m_0=\max(0,\lfloor(D-p)/d\rfloor).
$$
Para $1\le m\le m_0$ usamos dos sectores desde los bordes exteriores. Llamamos bajo al que tiene $\lceil m/2\rceil$ centros y alto al que tiene $\lfloor m/2\rfloor$. Se elige un lado para el bajo en la primera fila y se intercambian los lados en cada paso. Ponemos el bloque del centro que acaba de entrar en el borde exterior bajo y repartimos los demás libremente con esos tamaños.

En cada sector se mide desde su propio borde exterior y se numera desde cero. El comienzo del bloque de centro de índice $j$ estará entre el valor indicado y ese valor menos dos.
$$
 \begin{array}{c|c}
 \text{bajo}&j(\mu_m+d)\\
 \text{alto}&2d+j(\mu_m+d)
 \end{array} \tag{2}
$$
El primer bloque del sector bajo comienza exactamente en cero. Rellenamos con bloques ordinarios hasta donde se pueda sin superar cada objetivo, en cualquier orden. Si $r_m>0$, reservamos ese bloque en el borde exterior del sector alto, como primer bloque ordinario. Si el sector alto está vacío, lo dejamos en ese borde al final del relleno.

Para comprobar la disponibilidad, el incremento entre objetivos es al menos $d-\sigma-1>0$ mayor que la masa del bloque de centro interpuesto. Para dos sectores no vacíos la suma de los últimos objetivos más los dos bloques de centro finales es a lo sumo
$$
 (m-2)\mu_m+md+2(b+\sigma+1)
 \le m\mu_m+md+2\sigma+2 < S_m.
$$
Aquí $D\ge md+p$. Esta cuenta sirve incluso sin redondear hacia abajo. En efecto restando los pesos de todos los bloques de centro se obtienen los rellenos totales necesitados y disponibles. En cada sector la necesidad acumulada crece hasta su último objetivo. La reserva de masa a lo sumo uno en el borde alto cabe antes de su primer objetivo. Por tanto se pueden llenar sucesivamente los dos lados y el error de cada inicio es menor o igual que la separación máxima de los cortes de relleno, que es uno. Hemos dejado dos unidades de margen en (2). Para $m=1$ basta el primer bloque bajo seguido de los ordinarios. Los sobrantes se ponen entre ambos sectores.

**Ventanas.** En la fila uno el único bloque de centro está al principio en su lectura. Si es mixto su zona mide a lo sumo la masa de su grupo con la base. Para que no haya cortes antiguos en ella, en la fila cero debe quedar en ese mismo extremo una primera parte de masa al menos $r_0$ si $r_0>0$. Elegimos el lado bajo de la fila uno para que coincida con el extremo de la fila cero en que está el grupo de masa $r_0$ si lo hay.

Para $2\le m\le m_0$ un bloque alto de índice $j$ tiene enfrente el bloque bajo anterior del mismo índice. El inicio nuevo está más adelante en al menos $2d-2$ y a lo sumo $2d+\sigma+2$. Luego la zona abierta, aun extendida a una unidad, cabe dentro del bloque antiguo de masa al menos $b$.

Un bloque bajo de índice $j\ge1$ tiene enfrente el alto anterior de índice $j-1$. Su inicio menos el anterior está entre $b-d-2$ y $b+2\sigma-d+2$. De nuevo la zona está dentro de ese bloque antiguo. Para $j=0$ el bloque bajo empieza en cero. Desde ese extremo la fila antigua era alta y podía tener primero bloques ordinarios de masa menor que uno. Pero el bloque bajo inicial es el de la letra que entra. Su zona tiene longitud $r_{m-1}$ y la reserva del borde alto anterior tiene precisamente esa masa si es positiva.

## 4. Filas posteriores por un promedio ajustado

Para $m\ge1$ ponemos
$$
 x_m=(S_m-r_m)/m.
$$
La palabra de la fila $m_0$ si es positiva se lee ahora desde el extremo alto. Después se alterna la lectura en cada fila. Si $m_0=0$ se elige el sentido de la fila uno para que el final de esa lectura corresponda al extremo de la fila cero en que está el grupo de masa $r_0$ si lo hay.

Para cada fila de $m>m_0$ construiremos en su propia lectura las siguientes desigualdades. Un corte $t$ después de $k$ centros, salvo el origen, debe satisfacer
$$
 r_m+kx_m\ \le t\le\ r_m+kx_m+4d. \tag{3}
$$
Para el inicio $s$ de cada mixto con $k$ centros antes, si $m\ge2$, pedimos además
$$
 kx_{m-1}\le s\le kx_{m-1}+3d-1 . \tag{4}
$$

Estas desigualdades son suficientes. En efecto, en el sentido de lectura nuevo, que es el inverso del viejo, (3) para la fila anterior implica para todo corte antiguo salvo el total
$$
 kx_{m-1}-4d\le t\le kx_{m-1}
$$
si ese corte incluye $k$ centros en esta lectura. Así todo corte con el recuento del inicio del mixto o menor queda antes o en $s$. Todo corte con un centro más o posterior queda a partir de $s+1$, pues $x_{m-1}\ge b\ge7d$. El corte total está exento.

**Construcción.** Si $m=1>m_0$ ponemos los ordinarios y al final el bloque del centro. Si existe, $r_1$ va primero. Para $m\ge2$ escribimos
$$
 \lambda=\max\left\{x_m,\ x_{m-1}-\frac{r_m}{m-1}\right\}.
$$
Ponemos de entrada el bloque de masa $r_m$ si existe. Si el segundo término supera al primero, reservamos el bloque de masa $W+r_{m-1}$ para el final. A cada bloque restante se le resta $\lambda$ por centro que contenga. Los resultados suman cero. En efecto, con reserva la masa restante es $S_{m-1}-r_{m-1}-r_m$ y hay $m-1$ centros. Sin reserva se usa la definición de $x_m$.

Se cumple $D/m<d+p/m\le 3d/2$ para $m>m_0$, y para $m\ge2$,
$$
 b\le\lambda\le b+\sigma+D/(m-1).
$$
Los valores centrados positivos son a lo sumo $\sigma+1$. Los bloques ordinarios pesan a lo sumo uno. Una lista de suma cero con términos en $[-A,C]$ puede ordenarse con sumas parciales en $[0,A+C]$. Cuando el acumulado es menor que $A$ se toma uno positivo, en otro caso uno negativo. Si se agota un signo, los términos restantes llevan monótonamente a cero. Los ceros se ponen libremente. Aplicamos esta regla con $A=\lambda-b$ y $C=\sigma+1$. Los cortes intermedios quedan en
$$
 [r_m+k\lambda,\ r_m+k\lambda+A+C].
$$

## 5. Cotas y enlace

**Filas posteriores.** Para $m=1>m_0$, se cumple (3) a la vista de $D<d+p$. La zona de la última parte en esta fila solo pide que el grupo $r_0$, si existe, esté en el mismo extremo de la fila cero.

Sea $m\ge2$, $m>m_0$. Tenemos $D<md+p$. Entonces
$$
 A+C\le 2\sigma+1+D/(m-1) < 3d-4
$$
porque $D/(m-1)<2d+p\le5d/2$ y $2\sigma+1=d/2-5$. Si $\lambda=x_m$, vale (3) incluso en el extremo. Además
$$
 m(x_m-x_{m-1})=W+r_{m-1}-r_m-x_{m-1}\le\sigma+1.
$$
En este caso $A+C\le 2\sigma+1+D/m<2d$. El excedente sobre $kx_{m-1}$ en (4) es a lo sumo $1+\sigma+1+2d\le3d-1$. La cota inferior se sigue de $r_m+k\lambda\ge kx_{m-1}$.

Si se reservó el bloque final, $0\le r_m+k(\lambda-x_{m-1})\le1$ para $k\le m-1$, lo que da (4) directamente. Para (3) usamos
$$
 (m-1)(\lambda-x_m)=x_m-W-r_{m-1}\le\sigma+D/m.
$$
Cuando $k\le m-2$, el exceso sobre $r_m+kx_m$ es a lo sumo
$$
 2\sigma+1+\frac{D}{m-1}
 +\frac{m-2}{m-1}\left(\sigma+\frac Dm\right)
 \le 3\sigma+1+\frac{2D}m <4d.
$$
Con $k=m-1$ los cortes intermedios de ese recuento terminan justo antes del bloque reservado. En ese último corte el acumulado centrado es cero, así que por monotonía del corte el exceso es a lo sumo $\sigma+D/m$. El extremo final tiene exceso cero respecto de (3). La cota inferior en (3) usa $\lambda\ge x_m$ hasta el bloque reservado y la masa total al terminar. Quedan verificadas ambas condiciones.

**Última fila inicial.** Falta (3) para $m=m_0\ge1$, en la lectura desde el sector alto. Escribimos
$$
 D=md+\tau,\quad p\le\tau<d+p,\qquad
 x_m=\mu_m+d+\frac{\tau-r_m}{m}.
$$
Pongamos $H=\lfloor m/2\rfloor$ y $L=\lceil m/2\rceil$. Sea $t>0$ un corte con $k$ centros desde el extremo alto.

- Si $k<H$, por el próximo inicio de (2), $t\le 2d+k(\mu_m+d)$. Para $k=0$ la reserva garantiza $t\ge r_m$. Para $1\le k<H$ y también para $k=H>0$, por el final del centro precedente se cumple
$$
 t\ge2d+(k-1)(\mu_m+d)-2+b
 \ge k(\mu_m+d)+d-\sigma-2
 \ge r_m+kx_m .
$$
Aquí $k/m\le1/2$ y $d-\sigma-2\ge1+(d+p)/2$.
- Para $k\ge H$, en el otro sentido hay $l=m-k\le L$ centros hasta el mismo corte. Cuando $l<L$ se tiene $S_m-t\le l(\mu_m+d)$ por el siguiente inicio bajo, lo que da $t\ge r_m+kx_m$. Para $l=L$ esa cota sobre $t$ se acaba de probar por el sector alto si $H>0$, y si $H=0$ basta la reserva para $k=0$. Para $1\le l\le L$ el último centro bajo incluido da
$$
 S_m-t\ge(l-1)(\mu_m+d)-2+b
 \ge lx_m-(d+\sigma+2+\tau)\ge lx_m-4d.
$$
Para $l=0$ la cota es inmediata. Así se obtiene también la cota superior de (3).

La comparación de §4 enlaza las dos partes. Si se agotan las filas antes del cambio, basta §3. Todas las ventanas han sido verificadas sin cambiar los pesos de los rayos. La entrada de §2 y el [Teorema 1 de la raíz](../../RESULTADO.md) dan el ideal puro y su serie. $\square$

[Primera revisión independiente](REVISION_MEDIA_POR_CENTRO.md) y [segunda](REVISION_MEDIA_POR_CENTRO_B.md). [Control independiente](rev_media_por_centro.py) y [registro](rev_media_por_centro.log) de ventanas en ejemplos.
