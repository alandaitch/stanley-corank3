# Cruces por bloques en una segunda recta larga

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres. Los puntos de una recta $L$ tienen pesos enteros positivos arbitrarios. Los demás tienen un peso común entero positivo $w$. Sean $K$ la cantidad de puntos fuera de $L$ que están sobre otra recta $M$ y $t$ la cantidad fuera de ambas.

**Teorema.** Para $t$ suficientemente grande, basta
$$
 K\ \ge\ \frac{10^7 t^2}{(\log t)^3}
 \tag{1}
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura. Usamos el logaritmo natural.

La prueba es a mano y el umbral para $t$ es independiente de los pesos y de la cantidad de puntos de $L$. La mejora frente a [TRANSVERSAL_SIMULTANEA](TRANSVERSAL_SIMULTANEA.md), abreviada TS, es asintótica. Para $t$ pequeño sigue sirviendo la cota de esa nota. Usamos también [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md), abreviada RT.

En el tramo de masa constante de TS hay $t$ unidades, además de las masas propias de los centros en ese tramo. Hay que hacer pasarlas de derecha a izquierda por los centros. El tiempo de TS crece con la suma de los máximos de los centros. Ahora agrupamos las unidades en bloques. La mayoría pasa por un centro sin perder tiempo o con demora de un solo paso. Esto permite acercarse al tiempo que se obtendría dividiendo la demanda de pisos positivos de los centros por $t$.

## 2. Retirar una lista que dé margen

Si $M$ corta a $L$ conservamos su centro $v_0$, que recibirá la parte inicial de RT. Las sumas de este apartado se toman sobre los demás centros, o sobre todos si no hay $v_0$. Para cada centro miramos los grupos de tamaños $g$ de su partición de los $K+t$ puntos exteriores a $L$. Ponemos
$$
 h_v=\max_g(g-1),\qquad
 m_v=\sum_g(g-1),\qquad C_v=\sum_g\binom{g-1}2 .
$$
Se tiene
$$
 m_v\le t,\qquad \sum_v C_v\le\binom t2,\qquad
 \sum_v (m_v+C_v)\le Kt+\binom t2.
 \tag{2}
$$
En efecto, cada grupo contiene a lo sumo un exterior sobre $M$. Sus otros puntos permiten elegir $g-1$ fuera de ambas rectas. Sus pares no se repiten entre grupos. Para la última cuenta usamos todos los pares del grupo, ninguno con ambos puntos en $M$.

Llamamos forma de un centro al multiconjunto de valores $g-1\ge2$. Dos centros con la misma forma difieren en la lista de tamaños de grupos solo por las cantidades de pares y unitarios. Esto incluye la forma vacía.

**Cuenta de formas.** Para $X\ge1$ el número de formas con $C_v\le X$ es a lo sumo $\exp(7 X^{1/3})$. Para $\lambda>0$, cada forma contada aporta al menos $e^{-\lambda X}$ al producto
$$
 \prod_{u\ge2}\frac1{1-\exp(-\lambda\binom u2)}.
$$
El logaritmo del producto se acota por
$$
 \sum_{a\ge1}\frac1a\sum_{u\ge2}e^{-\lambda a u^2/4}
 \le\sum_{a\ge1}\frac1a\int_0^\infty e^{-\lambda a x^2/4}\,dx
 \le 6/\sqrt\lambda .
$$
Usamos $\binom u2\ge u^2/4$ y $\sum_{a\ge1}a^{-3/2}\le3$. Basta $\lambda=X^{-2/3}$.

Tomamos $X=(\log t/100)^3$. Hay a lo sumo $t^{7/100}$ formas con $C_v\le X$. Los demás centros tienen suma de $m_v$ a lo sumo $t^3/(2X)\le Kt/20$ por (1) y (2).

Si $\sum_v m_v\le Kt/2$ no retiramos nada. En otro caso hay una forma con suma de $m_v$ de al menos $Kt/(3t^{7/100})$. Retiramos sus centros, salvo los que hagan falta para conservar al menos dos en $L$, contando $v_0$ si existe. Al conservar esos testigos dejamos de retirar como máximo $2t$. Las rectas que pierden su centro y conservan al menos dos exteriores se vuelven ordinarias. Las listas de los centros conservados no cambian.

Por tanto en el núcleo tenemos
$$
 \frac1t\sum_{v\text{ conservado},\ v\ne v_0}m_v
 \le K-\frac{K}{5t^{7/100}}
 \tag{3}
$$
para $t$ suficientemente grande. En efecto, en el caso de retiro, a la cota $K+(t-1)/2$ de (2) se le resta al menos $K/(3t^{7/100})-2$. El margen ganado domina a $t$ por (1).

## 3. Criterio para pasar por varios centros

Trabajamos en el núcleo. En los primeros $K-1$ pisos si no hay $v_0$, o $K$ si lo hay, a la derecha de la primera parte queda el tramo de masa constante de RT. Primero hacemos las tandas de RT, §3, para las rectas ordinarias distintas de $M,L$. Duran a lo sumo $5t$ pisos y dejan las $t$ unidades sueltas a la derecha de todos los centros del tramo.

En cada fase podemos trabajar solo con algunos centros consecutivos. Las unidades empiezan a su derecha y deben terminar a su izquierda. Los otros centros tienen sus masas propias y no se mueven en coordenadas locales. Por eso se pueden concatenar fases de derecha a izquierda.

Numeramos los centros de la fase de derecha a izquierda. Para cada instante entero $s$ usamos la notación de TS. Las cantidades $A_i(s)$ y $B_i(s)$ cuentan las unidades a la izquierda del centro $i$ sin incluirlo e incluyéndolo, respectivamente. Las unidades incorporadas a un centro también cuentan. Pedimos
$$
 A_i\le B_i=A_i+j_i\le A_{i-1},\qquad A_0=t .
 \tag{4}
$$
El centro recibe la masa propia más $wj_i$. El resto de las unidades queda suelto. Para la ventana basta que $A_i$ suba en cero o uno y $B_i$ sea no decreciente. En efecto, por TS, §3, para un índice $u$ del hueco $[B_i,A_{i-1}]$ usamos el índice anterior $\min(u,A_{i-1}^{\rm anterior})$. Los dos huecos extremos usan la misma regla. El origen local baja en $w$ por piso.

Sea $H=\lfloor t^{2/5}\rfloor$. Ponemos primero a la derecha los centros conservados con $C_v>H$. Para ellos usamos exactamente el cruce de TS. Dura a lo sumo
$$
 t+1+\sum_{C_v>H} h_v = O(t^{9/5}).
$$
En efecto $h_v\le 2\sqrt{C_v}$ para $h_v\ge2$ y $\sum C_v\le\binom t2$. Si no hay tales centros omitimos esta fase.

## 4. Tiempos para los centros con $C_v\le H$

En esta segunda fase renumeramos sus centros desde uno, de derecha a izquierda. Demostraremos que basta
$$
 \frac1t\sum_i m_{v_i}+O(t^{9/5})
 \tag{5}
$$
pisos. Las constantes no dependen de cuántos centros tengan $C_v=0$.

Partimos las posiciones $1,\ldots,t$ en bloques consecutivos de tamaños $2H$ o $2H+1$. Es posible para $t$ grande, pues $\lfloor t/(2H)\rfloor\ge2H$. Sea $D=3H+10$. Numeramos los bloques desde cero. Para cada centro $i$ especificaremos $t$ tiempos enteros estrictamente crecientes
$$
 \tau_{i,r}=r+D l+Z_{i,r}\qquad (r\text{ en el bloque }l).
$$
Definimos $A_i(s)$ como el número de esos tiempos a lo sumo $s$. Usamos $\tau_{0,r}=r+D l$ como llegadas ficticias al primer centro. El número de llegadas ficticias nunca supera el valor real $A_0=t$. Inicialmente $Z_{0,r}=0$.

De un centro al siguiente los $Z$ no bajan en cada posición. Dentro de un bloque los mantendremos no decrecientes y con diferencia entre máximo y mínimo a lo sumo uno. Globalmente mantendremos esa diferencia a lo sumo $H+2$.

### 4.1. Regla de actualización

Fijamos el centro $i$ y escribimos $h=h_{v_i}$, $m=m_{v_i}$. Los valores positivos de su torre aportados por grupos de $g\ge3$ son a lo sumo $2H$ en cantidad, pues $g-1\le2\binom{g-1}2$. Los otros valores positivos son unos aportados por pares.

Si $h\ge2$, elegimos un bloque que contenga un mínimo global de los $Z$ anteriores. Sea $b$ su tamaño y $V$ su máximo anterior. Le asignamos $\min(m,b)$ valores positivos, incluyendo los de todos los grupos de tamaño al menos tres. Completamos con unos de pares. Cambiamos todas sus entradas $Z$ a $V+h$. Llamaremos especial a este bloque. Si $h\le1$ no elegimos bloque especial.

Quedan solo unos. Asignamos uno por posición, entre las posiciones de los otros bloques de menor $Z$ anterior. En empates preferimos índices $r$ mayores. Para cada elegida subimos el $Z$ en uno. Las demás posiciones no cambian. Hay suficientes porque $m\le t$.

**Control de diferencias.** En los bloques no especiales subir primero los valores menores y resolver empates desde la derecha mantiene el orden y la diferencia de a lo sumo uno. En el especial todos quedan iguales. Si $z$ era el mínimo global, su nuevo valor común es a lo sumo $z+1+h\le z+H+2$, pues $h-1\le C_{v_i}\le H$. Así el límite global solo podría fallar si una posición ordinaria que valía $z+H+2$ sube y alguna queda en $z$. Pero entonces todas las ordinarias de valor $z$ suben antes. Si había especial, su valor también subió por encima de $z$. Esto prueba el control. En particular los tiempos $\tau_{i,r}$ son estrictamente crecientes, aun entre bloques.

### 4.2. Valores efectivos de la torre

En cada posición no especial elegida, ponemos un uno en el instante $s=\tau_{i-1,r}$. Se tiene $\tau_{i,r}=s+1$. En una posición no elegida coinciden los dos tiempos y no se usa ningún valor positivo.

En el bloque especial, si lo hay, escribimos $r_0+1,\ldots,r_0+b$ para sus posiciones y ponemos $s_0=r_0+D l+V+h$. En los instantes $s_0,\ldots,s_0+b-1$ ponemos los valores asignados en orden no creciente, completando con ceros al final. Llamemos $j(d)$ a los valores así obtenidos, para $1\le d\le b$. Se cumple
$$
 0\le j(d)\le\min(h,b-d+1)
$$
porque cada valor de un grupo tiene tras él los valores positivos menores de ese grupo. Además baja en a lo sumo uno por paso, incluso al pasar al cero después de la lista.

Las instrucciones de bloques distintos no se solapan. En efecto, todos los tiempos de llegada y salida del bloque $l$ están entre $r_0+1+D l+z$ y $r_0+b+D l+z+H+3$. Lo mismo ocurre con sus instantes positivos. Estos intervalos son disjuntos para bloques consecutivos por la elección de $D$. Dentro de un bloque no especial las llegadas son estrictamente crecientes. Definimos $j_i(s)$ por estas instrucciones, con cero en los demás instantes.

Verificamos (4). En una posición no especial que recibe un uno, su llegada ya se contó y su salida todavía no. En el bloque especial al instante $s_0+d-1$ se contaron $d-1$ salidas y al menos $\min(b,h+d-1)$ llegadas. La diferencia alcanza para $j(d)$. En los otros instantes basta que ninguna salida sea anterior a su llegada. Para el centro inicial las llegadas ficticias dan una cota inferior de las disponibles.

Por los tiempos estrictamente crecientes cada $A_i$ sube en cero o uno. Cuando $j_i$ baja en uno, hay una salida en ese instante. En una posición ordinaria es la del uno usado en el paso anterior. En el bloque especial hay una salida en cada instante desde $s_0+1$ hasta $s_0+b$. Así $B_i=A_i+j_i$ nunca baja. La ventana de §3 se cumple y se usan todos los valores positivos pedidos con sus multiplicidades.

### 4.3. Duración

Las últimas salidas son las del centro de más a la izquierda. Al terminar, todos los $A_i$ valen $t$ y todos los $j_i$ son cero. Para acotar el mayor tiempo contamos los aumentos de los $Z$. Las posiciones no especiales agregan a lo sumo $m_{v_i}$ en el paso del centro $i$. El bloque especial agrega a lo sumo $(2H+1)(H+2)$. Hay a lo sumo $\binom t2$ centros con bloque especial por (2). La media final de los $Z$ no supera
$$
 \frac1t\sum_i m_{v_i}+ O(tH^2).
$$
El máximo difiere de la media en a lo sumo $H+2$. Además $r+D l=O(t)$. Como $tH^2\le t^{9/5}$, obtenemos (5). Si no hay centros en esta fase no se precisa ningún paso.

## 5. Conclusión

Por (3) y (5) las dos fases y las tandas iniciales usan a lo sumo
$$
 K-\frac{K}{5t^{7/100}}+O(t^{9/5})
$$
pisos. Por (1) el término que se resta dividido por $t^{9/5}$ tiende a infinito. Por tanto alcanzan $K-1$ pisos. Mantenemos las unidades a la izquierda de todos los centros del tramo en los pisos sobrantes. Aplicamos la salida de RT, §5, con $d=0$. Las fases solo cambiaron el orden de los valores de cada torre. En los demás pisos llevan los ceros que faltan y todos los centros conservan su masa propia. El balance de RT da la serie del núcleo.

Si hubo retiro, los centros retirados tienen la misma forma. En sus contracciones ponemos primero los grupos de tamaño al menos tres en un orden común, luego los pares y después los unitarios. Al final está la masa del resto de la recta. Reinsertamos por la pared de la primera parte en orden no creciente de cantidad de pares. Para el primero, los grupos no unitarios suman en tamaños a lo sumo $2m_v\le2t$. Cada uno mide a lo sumo $t+1$. En los primeros $2t$ pisos la parte de $M$ mide al menos $(K-2t)w\ge tw$ por (1) para $t$ grande. Esto verifica cada comienzo de bloque de [PARED_LATERAL, §2](PARED_LATERAL.md). En los siguientes pasos solo se refinan pares en unidades y aumenta la masa final. Así se obtiene el ideal puro de la serie pedida. $\square$

**Límites.** Hacer pasar todas las unidades por cada centro con una demora global $h_v$ puede exigir del orden de $t^2$ pasos aunque cada $m_v$ sea pequeño. Los bloques evitan ese coste, pero todavía cobran $O(H^2)$ por cada centro con algún grupo de tamaño al menos tres en la segunda fase. La cuenta de formas se usa para ganar un margen superior a ese error. Con $K$ solo de orden $t$, esta comparación no está justificada.

[Revisión independiente](REVISION_TRANSVERSAL_BLOQUES.md).
