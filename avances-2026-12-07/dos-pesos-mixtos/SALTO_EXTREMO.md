# Dos centros con un salto ascendente en un extremo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean $p,q$ puntos de pesos enteros positivos arbitrarios en un matroide simple $N$ de rango tres. Los $n$ puntos de $Q=N-\{p,q\}$ tienen peso entero positivo común. Si $Q$ es colineal sirve [CUBO](../h-salto/CUBO.md). Suponemos que $Q$ tiene rango tres.

Escribimos $d=|Q\cap pq|$. Las rectas por $p$ reparten a $Q$ en rayos. Sean $A$ el tamaño de un rayo mayor, contando el común si $d>0$, y $K$ el de una recta máxima de $Q$. Ordenamos los dos centros para que $A$ sea al menos el mayor tamaño análogo para $q$. Si $A=K$, elegimos el rayo mayor de $p$ como recta final $L_0$ de la pila. Si $A<K$, elegimos cualquier recta máxima como $L_0$. En este último caso evita ambos centros. Ponemos $k=n-K$.

Formamos una lista $\mathcal D$ de rectas de $Q$.

- Si $A=K$ son todas las rectas que evitan $p$.
- Si $A<K$ son todas las que evitan $p$ salvo $L_0$. Añadimos el rayo mayor de $p$ si $A\ge2$.

Definimos
$$
 D_i=\sum_{F\in\mathcal D}(|F|-1-i)^+,\qquad i\ge1.
$$

**Teorema.** Si $D_2<k$, vale Stanley para el dual de la expansión. Se admiten rayos de cualquier tamaño en ambos centros. No hay condición adicional sobre $d$.

Es el caso de prefijo inicial de hasta un nivel en el tablero de referencia de [TERNAS_H](TERNAS_H.md). El orden de los valores del extremo de $q$ será distinto del de la primera cadena de ese tablero. El salto ascendente permite colocar después las partes que dificultarían las esquinas de la torre. Usamos las parejas independientes de [PAREJAS_TARDIAS, §2](PAREJAS_TARDIAS.md).

## 2. Las dos listas de la parte opuesta

Si $K\le4$ usamos [CUATRO_BORDES](CUATRO_BORDES.md). Trabajamos con $K\ge5$ y peso uno en $Q$ hasta el pegado. Para $p$ elegimos como rayo final el de tamaño $A$. Si hay empate usamos el mismo en la pared y en la definición de $\mathcal D$. Para $q$ elegimos el común de tamaño $d$, incluida la convención de [DOS_BORDES, §3](DOS_BORDES.md) para $d=0$.

Sean $P$ los tamaños de los rayos de $p$ sin su final. Sean $S$ los tamaños de los rayos de $q$ fuera del común. Cada miembro de $S$ de tamaño al menos dos es una recta de $\mathcal D$. Quitamos esos miembros de $\mathcal D$ para formar una tercera lista $Y$ de tamaños. Usamos multiplicidades y escribimos
$$
 z_i(F)=\sum_{t\in F}(t-i)^+ .
$$
Las demandas de todas las rectas de $Q$ excepto $L_0$ son
$$
 R_i=z_{i+1}(P)+D_i,\qquad D_i=z_{i+1}(S)+z_{i+1}(Y).
$$
Ponemos $b=1$ si $D_1\ge k$ y $b=0$ en otro caso. Sea $a=b+2$, de modo que $D_{b+1}<k$.

En el piso $s$, $1\le s\le k$, de masa $n-s$ colocaremos partes extremas de tamaños $u_s,v_s$.

- Para $u_s$ ponemos, en orden decreciente amplio, todos los valores de $2$ a $t-1$ por cada $t\in P$. Completamos con unos.
- Para $v_s$ ponemos, en orden decreciente amplio, todos los valores de $a$ a $t-1$ por cada $t\in S$. A continuación ponemos, de nuevo en orden decreciente amplio, los de $a$ a $t-1$ por cada $t\in Y$. Completamos con $a-1$.

La primera lista antes del relleno mide $z_2(P)\le k$. Si $A=K$ basta que $P$ sume $k$. Si $A<K$ hay al menos $K$ rayos por $p$ al considerar $L_0$. Se tiene $z_2(P)\le z_1(P)\le n-A-(K-1)\le k$. Los dos tramos de la segunda lista suman $D_{b+1}<k$. Dentro de cada tramo no vacío aparecen todos los tamaños desde su mínimo hasta su máximo. Por tanto
$$
 u_{s+1}\ge u_s-1,\qquad v_{s+1}\ge v_s-1 .
$$
El paso del tramo de $S$ al de $Y$ puede subir.

## 3. Ventana y capacidad

Siempre $u_s,v_s\le K-1$. Mientras $v_s\ge a$, su tramo todavía debe contener todos los valores menores hasta $a$, así que
$$
 v_s\le D_{b+1}-s+a\le k-s+2.
$$
La última cota vale también después. Por tanto $u_s+v_s\le n-s$ si $u_s\le K-2$. En el caso $u_s=K-1$ existe un rayo de tamaño $K$ en $P$ y $A=K$. Tenemos $s\le z_{K-1}(P)\le k-K+1$. Así $n-s\ge2K-1$ y también caben ambas partes.

Llenamos con unidades el espacio intermedio. Los cortes son exactamente los enteros del intervalo
$$
 [u_s,\ n-s-v_s].
$$
Para cada corte $c$ del piso siguiente se tiene $c\ge u_s-1$ y $c\le n-s-v_s$. Luego $c$ o $c+1$ pertenece al intervalo anterior, incluso cuando $v_{s+1}$ aumenta. Esto verifica la ventana de [RY, Lema 4](../../avances-2026-11-29/rayos/RESULTADO.md). Cada piso tiene al menos dos partes.

Por construcción, para $i\ge2$ se obtienen en toda la pila exactamente $R_i$ partes de tamaño al menos $i+1$. Para $i=1$ ya hay $z_2(P)+\min(D_1,k)$ partes de al menos dos. Si $b=0$ el balance es completo. Si $b=1$ quedan por formar $r=D_1-k$ parejas.

## 4. Las parejas alcanzan

Supongamos $b=1$. Solo hay que preservar $u_s$ mientras mide al menos dos. Después su unidad también puede participar en una pareja. En cada piso hay una corrida de
$$
 U_s=n-s-u_s\mathbf1_{u_s\ge2}-v_s
$$
unidades disponibles. Se pueden usar de cero a $\lfloor U_s/2\rfloor$ parejas disjuntas por piso. Se conserva la ventana por PAREJAS_TARDIAS. En efecto, un corte eliminado tenía un vecino de cada lado donde esos índices son interiores. Dos cortes consecutivos no pueden desaparecer. Las parejas solo añaden partes de tamaño dos y no tocan los extremos de tamaño al menos dos.

Sea $E$ el número de rectas de $Q$ distintas de $L_0$. El balance de pares de D′ da
$$
 \sum_{s=1}^k(n-s)=2R_1+R_2+\cdots+E .
$$
La suma de los tamaños de todas las partes de al menos dos ya formadas es $2(R_1-r)+R_2+\cdots$. Luego
$$
 \sum_{s=1}^k U_s=2r+E .
$$
Se tiene $E\ge n-1\ge k$ por el Lema 1 de [D′](../../continuacion-2026-11-27/informe.md). Al dividir por dos y redondear hacia abajo se pierde a lo sumo media unidad por piso. En consecuencia $\sum_s\lfloor U_s/2\rfloor\ge r$. Elegimos exactamente $r$ parejas. Incluso tras el cambio no puede quedar una sola parte, pues ninguna parte nueva mide más de dos y cada masa es al menos cinco.

El Lema 0 de RY da la serie del dual de $Q$ por el balance de todos los niveles. Los pisos no vacíos tienen sus maximales en grado $n-3$ y la ventana da el anidamiento. Así la pila es un ideal puro.

## 5. Paredes y alcance

Usamos las torres mixtas de [RY, §10](../../avances-2026-11-29/rayos/RESULTADO.md) de umbral dos para $P$ y umbral $a$ para $S$. Sus largos formales son $n-A$ y $n-d$, respectivamente. En sus partes altas coinciden exactamente con $u_s$ y $v_s$. Todas las esquinas defectuosas caen en esos tramos y allí las partes extremas tienen tamaño al menos dos, sin cambios por las parejas. En la parte baja de la primera torre los valores son a lo sumo uno. Los de la segunda son a lo sumo $a-1$, que no supera $v_s$. Esto cubre las proyecciones y los maximales deficientes. Para $d=0$ se omiten las columnas vacías finales de la segunda pared. Si $d>0$ esa pared alcanza toda la arista. Se dilata por el peso común y se aplica CUBO como en DOS_BORDES. $\square$

Si se ordenaran juntos los valores de $S$ y $Y$, una parte de $Y$ mayor que las primeras de $S$ podría impedir una coincidencia en una esquina defectuosa. La ventana permite el salto ascendente que separa esas dos listas. Con $D_2\ge k$ pueden faltar también partes de tamaño tres o más. El argumento de las parejas disjuntas no se extiende de inmediato a ellas. Al crear una parte de tres se borran dos cortes consecutivos y puede perderse el único testigo de un corte posterior.

[Revisión independiente](REVISION_SALTO_EXTREMO.md).
