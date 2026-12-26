# Reservar unidades antes de que suba cada centro

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Mantenemos los datos de [CUATRO_TIEMPOS](CUATRO_TIEMPOS.md). Los centros de una recta completa tienen pesos enteros positivos arbitrarios. Hay $n$ exteriores con un peso común entero positivo $w$. Cada recta distinta de la de los centros contiene a lo sumo tres exteriores. En el perfil $(t,s)$, $t$ cuenta los rayos con tres exteriores y $s$ cuenta los que tienen dos o tres.

Escribimos $p$ para la cantidad de centros con $t\ge1$ y $s\ge2$. Sea $V$ la cantidad de ternas enteramente exteriores más la cantidad de centros de perfil $(1,1)$.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura bajo cualquiera de estas dos condiciones.

- $n\ge4p+12$.
- $n\ge3p+9$ y $V\le n^2/36$.

La prueba es a mano. Permite repetir cualquier cantidad de veces los mismos dos saltos, dentro de la cota sobre $p$. En §5 damos un criterio para rayos de más de tres exteriores.

Como en CUATRO_TIEMPOS podemos suponer $p\ge2$. Retiramos los centros binarios y los de perfil $(1,1)$. En el núcleo quedan $p$ centros y $V$ ternas sin centro. El resto de las rectas sin centro son pares.

## 2. Reservar por anticipado

Numeramos los centros del núcleo en cualquier orden. En la fila $r=0,\ldots,n-1$ queremos dar al centro $i$ su masa propia más $w$ veces el número de sus dos tiempos
$$
 d_{i,1}=n-t_i-s_i,\qquad d_{i,2}=n-t_i
$$
que ya se alcanzaron, es decir, los que son a lo sumo $r$. Así hay $t_i$ doses y $s_i$ unos. Llamamos vencimientos a estos tiempos. En un mismo centro son distintos. Se cumple
$$
 d_{i,1}\ge n/3,\qquad d_{i,2}\ge2n/3,
$$
por $t_i\le s_i$ y $2s_i+t_i\le n$.

Asignamos a cada vencimiento $d$ una reserva en un instante $u$ de $[4,d]$. Todos los $u$ serán distintos. En un instante con vencimientos, la reserva es para el último centro del orden que tenga un vencimiento allí.

Recorremos los instantes de $n-1$ hasta cuatro en orden decreciente. Si hay vencimientos en el instante actual, hacemos la reserva indicada para el último de sus centros. En otro caso, si hay algún vencimiento posterior todavía pendiente, asignamos el instante a uno cualquiera de ellos. Si no lo hay, dejamos el instante libre.

Esto da todas las reservas si para cada $l\ge4$ hay a lo sumo $l-3$ vencimientos de valor hasta $l$. En efecto, si al llegar al final faltara alguno, miramos el bloque de reservas consecutivas que comienza en cuatro. Si termina en $l$, todos los vencimientos reservados en él y todos los pendientes valen a lo sumo $l$. De lo contrario el instante $l+1$ no habría quedado libre. Si $l=n-1$ la afirmación es inmediata. Habría más de $l-3$ vencimientos de valor hasta $l$, imposible.

La condición se cumple por $n\ge3p+9$. Hasta antes de $n/3$ no hay vencimientos. Entre $n/3$ y antes de $2n/3$ hay a lo sumo $p$. Desde $2n/3$ hay a lo sumo $2p$.

## 3. La ventana

Cada reserva agrega una unidad de masa $w$ a la fila desde su instante en adelante. La unidad se coloca justo después de su centro. A partir del vencimiento se incorpora al centro. En los instantes libres agregamos unidades sueltas permanentes. La de tiempo uno se coloca antes de todos los centros. Todas las demás van al final, después de cualquier reserva pendiente. En particular las de tiempos dos y tres quedan allí.

Al pasar de una fila a la siguiente con $r$ creciente, se crea exactamente una unidad. La masa es por tanto la suma de los pesos propios más $rw$ en cada fila. Antes de hacer otras fusiones, las partes de los centros tienen las alturas pedidas y el resto son unidades.

Para el centro $i$ los números de unidades acumuladas desde la izquierda, inmediatamente antes y después de su parte, son
$$
 A_i(r)=\mathbf1_{r\ge1}+\#\{\text{reservas de centros anteriores con }u\le r\},
 \qquad
 B_i(r)=A_i(r)+\#\{j:d_{i,j}\le r\}.
$$
Cada $A_i$ sube en cero o uno. Cada $B_i$ también, porque si vence un pedido de $i$ la reserva de ese instante pertenece a $i$ o a un centro posterior. Este es el motivo de la elección del último centro en §2.

Los cortes de un tramo de unidades entre centros consecutivos corresponden a todos los enteros entre $B_i$ y $A_{i+1}$, multiplicados por $w$ y sumados a una misma masa de centros. Para los extremos ponemos $B_0=0$ y $A_{p+1}=r$. Para un índice de corte $l$ de la fila menor hay en la mayor un índice igual o una unidad más grande, pues ambos extremos del intervalo suben en cero o uno. Por tanto cada corte propio se apoya exactamente en él mismo o en el corte situado $w$ más adelante. Los dos índices posibles son propios.

Esto da la ventana en la pila desde $r=n-1$ hasta cero. Podemos fusionar parejas disjuntas de unidades dentro de cada fila por [CUATRO_TIEMPOS, §4](CUATRO_TIEMPOS.md). Si se borrara un testigo por una pareja, el extremo correspondiente de esa pareja sería el otro testigo posible. No se requiere que las masas propias sean múltiplos de $w$.

## 4. El coste de las reservas

Escribimos
$$
 D=\sum (d-u),\qquad E=\sum_i(2t_i+s_i),\qquad F=\binom n2-E .
$$
Aquí $D$ es el número total de unidades en espera, sumado sobre las filas. Hay $F$ unidades que no están dentro de los centros. En el tramo de unidades permanentes a la derecha quedan $F-D-(n-1)$, al descontar la columna inicial. En ese solo tramo se pueden hacer al menos
$$
 \frac{F-D-2(n-1)}2
 \tag{1}
$$
parejas, descontando una unidad por paridad en cada fila positiva.

**Lema.** Se tiene $3D+E\le 3p^2-3p+np$.

*Prueba.* En cada bloque maximal de reservas consecutivas, digamos $[a,b]$, todo vencimiento asignado al bloque es a lo sumo $b$. Esto se prueba como en §2 usando que $b+1$ quedó libre si existe. Por tanto, si el bloque tiene longitud $l$, la suma de los retrasos $d-u$ es a lo sumo $\binom l2$. En esa cota se ha sustituido cada $d$ por $b$.

Para un centro cuyos dos vencimientos quedaron asignados al mismo bloque, la sustitución de su primer vencimiento por $b$ pierde al menos $s_i=d_{i,2}-d_{i,1}$ unidades. Como $2t_i+s_i\le3s_i$, esto cubre su contribución a $E$ al triplicar la cota de $D$.

Si hay $c$ centros con sus reservas en bloques distintos, sus contribuciones a $E$ suman a lo sumo $nc$. Cada bloque tiene longitud a lo sumo $2p-c$, pues de esos $c$ centros puede recibir a lo sumo una reserva por centro. Las longitudes suman $2p$. Así la suma de los $\binom l2$ se maximiza, bajo esas dos restricciones, con longitudes $2p-c,c$. Basta transferir lugares de los bloques menores a los mayores hasta llenar el tope. En consecuencia
$$
 3D+E\le3\binom{2p-c}2+3\binom c2+nc .
$$
La cota es convexa en $c$ entre cero y $p$. En cero vale $6p^2-3p$ y en $p$ vale $3p^2-3p+np$. El segundo valor es mayor o igual porque $n\ge3p$. Esto demuestra el lema. $\square$

Si $n\ge4p+12$ el lema da
$$
 3D+E+6(n-1)\le\binom n2 .
$$
En efecto la diferencia entre el lado derecho y la cota del izquierdo vale $p^2+13p$ en $n=4p+12$ y es creciente a partir de allí. Resulta $D+2(n-1)\le F/3$. La capacidad de (1) alcanza $F/3\ge V$ porque cada terna sin centro cuenta tres pares.

Para la segunda condición usamos también $E\le np$. Así $D+E\le p^2-p+np$. Sustituyendo $p\le(n-9)/3$ resulta
$$
 F-D-2(n-1)\ge n^2/18+17n/6-10\ge n^2/18 .
$$
También alcanza (1).

Hacemos exactamente $V$ parejas. Si se retiraron centros de perfil $(1,1)$, reservamos entre ellas la última pareja de la fila $n-1$. Es posible sin reducir la capacidad emparejando en esa fila desde la derecha. Las columnas permanentes de tiempos dos y tres aportan al menos dos unidades allí. Se obtiene la serie del núcleo por el balance de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md). La primera parte mide al menos $w$ en todas las filas positivas. La reinserción de las dos listas es la de CUATRO_TIEMPOS, §5. Esto concluye el teorema. $\square$

## 5. Otros tamaños de rayos

Si las rectas enteramente exteriores tienen a lo sumo tres puntos, se puede aplicar el siguiente criterio aunque los rayos sean mayores. Retiramos todos los centros binarios y los de único grupo no unitario de tamaño tres. Suponemos que quedan al menos dos centros y $n\ge4$. Para cada centro conservado $i$ y cada nivel positivo $j$ hasta su máximo $g_{\max}-1$, usamos como vencimiento
$$
 d_{i,j}=n-\sum_g(g-j)^+ .
$$
La suma recorre los grupos de ese centro. Estos enteros son estrictamente crecientes dentro de cada centro. Las alturas de §2 dan exactamente las multiplicidades requeridas.

Pedimos que todos los vencimientos sean de al menos cuatro, y que para cada $l\ge4$ haya a lo sumo $l-3$ vencimientos de valor hasta $l$. Formamos las reservas como en §2. Para $E$ usamos $\sum_{i,j}(n-d_{i,j})$ y mantenemos $D,F$ y $V$ con sus definiciones anteriores. Si $F-D-2(n-1)\ge2V$, la misma prueba de §§2 y 3 y la capacidad de (1) dan el ideal puro. No hace falta el lema de coste. Los rayos mayores pueden aparecer en cualquier cantidad de centros que pasen el criterio.

**Obstrucción restante.** Con reservas anteriores o simultáneas a cada vencimiento, toda parte de centro sigue la lista no decreciente de sus alturas. Cuando hay más vencimientos que posiciones disponibles hasta un instante dado, la asignación es imposible. Esto descarta el uso directo de estas reservas. No descarta una tabla con alturas que bajen en algunas filas.

[Revisión independiente](REVISION_RESERVAS_CENTROS.md).
