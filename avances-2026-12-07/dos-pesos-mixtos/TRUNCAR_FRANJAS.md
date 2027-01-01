# Dos cotas de masa para centros en franjas sucesivas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Umbral para una franja

Partimos de la geometría y la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. En un matroide simple de rango tres con pesos enteros positivos, separamos la base no vacía $Q$ y los centros $T$, sin tres centros colineales. Se ordenan los centros por peso no decreciente salvo un último de peso libre. La entrada exige la proyección del ideal de la base en la escalera de la lista del primer centro, con la reserva extrema de la recta por los dos primeros si existe. Es automática si la base es uniforme y los grupos de la primera lista tienen a lo sumo dos puntos. Para un solo centro basta esa entrada.

En lo que sigue hay al menos dos centros. Sean $B$ el mínimo y $\Delta$ el máximo menos el mínimo de los pesos de los centros salvo el último. Acotamos las masas de los grupos de $Q$ sobre las rectas por cada centro mediante dos números no negativos.

- $A$ acota la masa de cualquier grupo que aparezca como bloque ordinario de una fila.
- $K$ acota la masa de $Q$ en cualquier recta por dos centros.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura si
$$
 B\ge 2A+26(\Delta+K).                                           \tag{1}
$$
Se puede dejar en un extremo de la última palabra cualquier bloque ordinario prescrito de masa a lo sumo $K$. No se prescribe cuál extremo.

En una aplicación sucesiva los centros de las franjas anteriores se incorporan como puntos de la base. Pueden aumentar $A$ y no aumentan $K$ si no hay tres centros colineales en toda la lista. Así el factor que multiplica la masa anterior baja a dos. El redondeo en sentidos opuestos, propuesto por la instancia revisora de Codex, permite este factor. La prueba adapta MC con el cambio de régimen en una fila par y conserva en la comparación final el aporte de la base al promedio.

## 2. Notación y ventanas

La fila $m$ pertenece al centro de índice $m+1$ en el orden de inserción. Cada bloque contiene un centro anterior con su grupo de $Q$ o un grupo ordinario de $Q$ sin ningún centro anterior. Incluimos los bloques sin aporte de $Q$ y las sueltas. El orden de los bloques de cada fila es libre. Entre filas $m-1,m$ se incorpora el centro de índice $m$, de peso $W$. Un bloque de masa $v$ en la nueva palabra, con inicio $s$, solo prohíbe cortes antiguos en $(s,s+v-W)$. Podemos invertir ambas palabras en una comparación. El corte total antiguo está siempre servido por el nuevo total. Son las ventanas de MC, §2.

Si $K=0$, todos los bloques nuevos pesan a lo sumo $W$ por (1) y por el orden. Basta cualquier sucesión de palabras con la entrada indicada. En adelante dividimos las masas por $K$ y escribimos
$$
 a=A/K,\qquad b=B/K,\qquad \sigma=\Delta/K,\qquad D=w(Q)/K,
 \qquad d=2\sigma+2,\qquad P=5d.
$$
Así $b\ge2a+13d$. Solo los bloques mixtos pueden tener zona prohibida y su longitud es a lo sumo uno. El aporte de $Q$ al bloque del centro que se incorpora es la masa $r_{m-1}$ del grupo en la recta por los centros de filas $m-1,m$. Dicha recta no contiene otro centro, de modo que el grupo era ordinario en la fila anterior y se puede reservar como primer bloque. Tomamos $r_m=0$ si no hay tal grupo. En la fila final se permite tomar como $r_m$ el bloque ordinario prescrito si se pidió y cero en otro caso. Siempre $0\le r_m\le1$.

Para $m\ge1$ denotamos por $\mu_m$ la media de los pesos de los $m$ centros presentes y ponemos
$$
 S_m=m\mu_m+D,\qquad x_m=(S_m-r_m)/m .
$$
Se tiene $b\le\mu_m\le b+\sigma$ y $0\le k(\mu_m-\mu_{m-1})\le\sigma$ para $m\ge2,0\le k\le m$, pues el nuevo centro es máximo.

## 3. Dos sectores al principio

Sea $m_0$ el mayor entero positivo **par** que verifica $dm_0+P\le D$, o cero si no existe. Se lo calcula aunque supere la cantidad de filas disponibles. En $1\le m\le m_0$ usamos un sector bajo de $\lceil m/2\rceil$ centros y uno alto de $\lfloor m/2\rfloor$, leyendo cada uno desde su propio borde exterior. Los lados intercambian nombres a cada paso. La nueva letra de centro entra en el borde bajo, por fuera de todas las demás. Cada letra de centro anterior se conserva en el mismo lado físico y en el mismo orden desde ese lado. El primer borde bajo se elige en el extremo con $r_0$ si existe.

Para un centro con $k$ centros antes desde su borde, el objetivo de inicio es
$$
 k(\mu_m+d)\quad\text{en el bajo},\qquad P+k(\mu_m+d)\quad\text{en el alto}.
$$
En el sector bajo usamos el objetivo o un valor inferior a distancia a lo sumo $a$. En el alto usamos el objetivo o un valor superior a distancia a lo sumo $a$. El primer inicio bajo es cero. Se reserva $r_m$ para el comienzo del sector alto cuando existe. El salto de objetivos supera el bloque interpuesto en al menos $d-\sigma-1>0$. Las necesidades acumuladas de ordinarios crecen en cada lado. Para dos sectores no vacíos la suma de los últimos objetivos y sus respectivos bloques es a lo sumo
$$
 (m-2)(\mu_m+d)+P+2(b+\sigma+1)\le m\mu_m+md+P\le S_m .
$$
Hay por tanto relleno suficiente, incluida la reserva alta que cabe en $P$. Se llena primero el sector bajo sin exceder las metas, apartando la reserva del sector alto. El error es a lo sumo $a$ porque esa es la masa máxima de un bloque ordinario. Al sector alto le queda al menos la necesidad total exacta de su último objetivo, contando la reserva. Se empieza con ella cuando existe y se agregan ordinarios hasta alcanzar o superar cada objetivo. Si por el exceso anterior ya se ha llegado al nuevo objetivo, no se agrega nada. El exceso permanece a lo sumo $a$ porque las necesidades acumuladas crecen. Siempre alcanza el relleno restante para llegar a cada meta, ya que la necesidad acumulada de esa meta no supera la de la última y el exceso pagado previamente ya cuenta para alcanzarla. Los sobrantes se ponen en el medio. Para $m=1$ basta el bloque de centro seguido de todos los ordinarios y con la reserva en el extremo libre.

La zona del primer bloque bajo está servida por la reserva de la fila anterior. De bajo a alto el inicio avanza entre $P$ y $P+2a+\sigma$. La zona de longitud a lo sumo uno cabe dentro del bloque antiguo de masa al menos $b$. De alto a bajo se agrega un centro en el recuento desde el borde y el inicio avanza entre
$$
 b+d-P-2a\quad\text{y}\quad b+d+2\sigma-P .
$$
Son valores positivos y el segundo es a lo sumo $b-1$. De nuevo la zona queda dentro del antiguo bloque. Si la lista termina aquí se ha satisfecho también la eventual reserva final.

## 4. El último par y los cortes que se necesitan

Si $m_0>0$ y quedan filas, leemos la palabra de $m=m_0$ desde el extremo alto. En adelante alternamos el sentido de lectura. Para cada corte $t$ salvo el origen, con $k$ centros incluidos en esa lectura, buscamos
$$
 0\le t-r_m-kx_m\le R,\qquad R=a+9d+3\sigma .                  \tag{2}
$$

En esta fila par, $D=md+\tau$ con $P\le\tau<P+2d$. Escribimos $u=\mu_m+d$, de modo que $x_m=u+(\tau-r_m)/m$. Cada lado tiene $m/2$ centros.

Si $0<k\le m/2$, el último centro incluido da
$$
 t\ge P+ku-d-\sigma\ge r_m+kx_m .
$$
En efecto $P-d-\sigma\ge1+(P+2d)/2$ por $d=2\sigma+2$. Para $k=0$ basta la reserva. Si $k<m/2$, el siguiente inicio alto da $t\le P+a+ku$, suficiente para la otra cota.

Si $k\ge m/2$, sea $l=m-k$. Cuando $k>m/2$, el siguiente inicio desde el extremo bajo da $S_m-t\le lu$, suficiente para la cota inferior en (2). Cuando $l>0$, el último centro incluido desde abajo da $S_m-t\ge lu-a-d-\sigma$. Por tanto
$$
 t-r_m-kx_m\le a+d+\sigma+l(\tau-r_m)/m
 \le a+d+\sigma+(P+2d)/2\le a+P.
$$
Para $l=0$ sirve el total. Se obtuvo (2) con margen, también entre ambos sectores.

## 5. Filas posteriores

Cuando $m>m_0$ tenemos $D<md+P+d$. Si $m=1$ ponemos los ordinarios con $r_1$ primero si existe y al final el bloque del centro, haciendo coincidir ese extremo con $r_0$ de la fila cero cuando corresponda. La ventana se cumple por la reserva y vale (2) porque $D<P+2d$.

Para $m\ge2$ ponemos
$$
 \lambda=\max\{x_m,\ x_{m-1}-r_m/(m-1)\}.
$$
Usamos primero la reserva $r_m$ si existe. Si $\lambda>x_m$ apartamos para el final el bloque del nuevo centro, de masa $W+r_{m-1}$. En los bloques restantes restamos $\lambda$ por centro incluido. Las masas centradas suman cero, pues con bloque final apartado la masa a repartir es $S_{m-1}-r_{m-1}-r_m=(m-1)\lambda$, y sin él es $S_m-r_m$.

Los valores centrados están entre $-(\lambda-b)$ y $a+\sigma+1$. Por la regla de MC, §4, se ordenan con sumas parciales entre cero y $\lambda-b+a+\sigma+1$. Basta tomar un positivo si el acumulado es menor que $\lambda-b$ y uno negativo en otro caso, agotando monótonamente la lista si se termina un signo. Así para los cortes intermedios
$$
 0\le t-r_m-k\lambda\le a+2\sigma+1+D/(m-1),                         \tag{3}
$$
pues $b\le\lambda\le b+\sigma+D/(m-1)$.

La cota inferior de (2) se sigue de $\lambda\ge x_m$ hasta el eventual bloque apartado, con igualdad en el total. Para la superior, si $m=2,3$ se usa directamente
$$
 t-r_m-kx_m\le D+m\sigma<md+P+d+m\sigma\le R.
$$
Con $m\ge4$, si no se apartó bloque basta (3) y $1/(m-1)\le2/m$. Si se apartó, para $k\le m-2$ sumamos al error de (3) a lo sumo
$$
 \frac{m-2}{m-1}\left(\sigma+\frac Dm\right)
$$
porque $(m-1)(\lambda-x_m)=x_m-W-r_{m-1}$. Resulta en ambos casos un error de a lo sumo
$$
 a+3\sigma+1+2D/m < a+3\sigma+1+2d+2(P+d)/m \le R.
$$
Si se apartó bloque y $k=m-1$, basta el último corte de ese recuento, justo antes del bloque apartado, donde la suma centrada es cero. El exceso es entonces a lo sumo $\sigma+D/m$. El total da exceso cero. Esto prueba (2).

## 6. Ventanas y aplicación sucesiva

Para $m>m_0$, $m\ge2$, en la lectura nueva, inversa de la anterior, cada corte antiguo salvo el total con $j$ centros queda entre $jx_{m-1}-R$ y $jx_{m-1}$ por (2). Si un mixto nuevo empieza en $s$ con $k$ centros antes, (3) da
$$
 0\le s-kx_{m-1}\le a+3\sigma+3+D/(m-1).                         \tag{4}
$$
En efecto $k\le m-1$ y $\lambda\ge x_{m-1}-r_m/(m-1)$. Por arriba usamos $m(x_m-x_{m-1})=W+r_{m-1}-r_m-x_{m-1}\le\sigma+1$. Se incluye el inicio del eventual bloque apartado. Para $s=0$ la desigualdad es inmediata.

Con $j\le k$ el corte antiguo no supera $s$. Con $j>k$ excede o iguala $s+1$, puesto que
$$
 x_{m-1}-R-a-3\sigma-3-D/(m-1)
 \ge b-R-a-3\sigma-4
 \ge 4d-6\sigma-4\ge1 .
$$
Aquí es esencial conservar $D/(m-1)$ en $x_{m-1}$. Esto verifica todas las ventanas reales. La entrada, la proyección y la cuenta de serie y pureza de MC concluyen la prueba de (1). $\square$

**Corolario.** Supongamos que los centros salvo el último se reparten en franjas sucesivas no vacías con pesos no decrecientes. Sean $B_i,\Delta_i$ el mínimo y la dispersión en la franja $i$. Sea $K_0$ una cota para la masa de cualquier grupo de la base original por un centro de la lista. Es suficiente
$$
 B_i\ge 2M_{i-1}+26\Delta_i+28K_0,
$$
donde $M_{i-1}$ es el máximo de los pesos de todas las franjas anteriores o cero para la primera. Se mantienen las hipótesis geométricas del teorema sobre la lista completa y la entrada original.

En efecto, usamos cada franja con el primer centro de la siguiente como último libre, o con el último libre original al terminar. Las franjas ya tratadas forman parte de la nueva base. Cada grupo ordinario sobre una recta por un centro pesa a lo sumo $A=M_{i-1}+K_0$ por ausencia de tres centros colineales. En la recta por dos centros de la aplicación se pueden agregar solo puntos de la base original, luego sirve $K=K_0$. La reserva requerida en la última palabra para el comienzo de la aplicación siguiente es también de masa a lo sumo $K_0$ y pertenece a un bloque ordinario por la misma razón. Así el enlace de [Franjas sucesivas](FRANJAS_SUCESIVAS.md) conserva el ideal previo y la primera palabra del siguiente paso sin insertar dos veces la misma letra.

[Revisión independiente](REVISION_TRUNCAR_FRANJAS.md).
