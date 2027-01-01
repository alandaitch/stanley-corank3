# Dos centros con rectas de hasta cuatro fuera de ambos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

**Teorema.** Sean $p,q$ dos puntos de pesos enteros positivos propios en un matroide simple $N$ de rango tres. Los $n$ puntos de $Q=N-\{p,q\}$ tienen un peso entero positivo común $w$. Si cada recta que evita ambos centros contiene a lo sumo cuatro puntos, vale Stanley para el dual de la expansión.

No se acota ninguna recta que pase por un centro. La prueba es a mano. En particular se evita el cálculo de [DOS_BORDES](DOS_BORDES.md) para las restantes de hasta tres. Tomamos de esa nota solo la construcción de los extremos y las paredes.

Si $Q$ es colineal basta [CUBO](../h-salto/CUBO.md). Sea $d=|Q\cap pq|$. Ordenamos los centros para que los mayores rayos fuera de $pq$ midan $A\ge B$, respectivamente. Los tamaños cuentan solo puntos de $Q$. Si $B\le2$ usamos §7. En §§2 a 5 suponemos $B\ge3$.

Llamamos restantes a las rectas que evitan ambos centros. Para distinguirlas, llamamos exteriores de $p$ a todas las rectas que evitan $p$. Incluyen los rayos de $q$ fuera de $pq$ de tamaño al menos dos, vistos en $Q$. Escribimos $e$ para el número de estas exteriores en $Q$. Sean $r_3,r_4$ los números de restantes de tamaño tres y cuatro.

## 2. Tablero con un solo extremo reservado

Los tres rayos mayores de $p$ en $Q$, incluyendo el común si existe, miden $L\ge U\ge C$. Hay al menos tres, pues los puntos de un rayo de $q$ fuera del común quedan en rayos diferentes de $p$. Usamos $L=\max(A,d)$ como rayo final y ponemos
$$
 k=n-L,\qquad h=U-1,\qquad J=\max(B,4\,\mathbf1_{r_4>0})-2 .
$$
El tablero de [CREDITO_RAYOS](CREDITO_RAYOS.md) pide, con $i\ge1$,
$$
 D_i=z_{i+1}+(r_3+2r_4)\mathbf1_{i=1}+r_4\mathbf1_{i=2},
 \qquad z_j=\sum_{t\in S}(t-j)^+ ,
$$
donde $S$ es la lista de tamaños de rayos de $q$ fuera de $pq$. Son las demandas de las exteriores de $p$. Las filas miden $k$ con multiplicidad $L$ y de $1$ a $k-1$ una vez, salvo los $h$ huecos producidos por los rayos no finales de $p$. Los $z_j$ de esta nota son de $q$ y **no** son esos huecos.

Hay $J$ niveles. Las primeras $J+1$ filas miden $k$ porque $L\ge J+1$. Por tanto la primera cadena del algoritmo de crédito tiene etiquetas
$$
 c_i=\min(k,D_i),\qquad i=1,\ldots,J .
$$
Vale $z_1\le k$. Si $L=d$ es inmediato. Si $L=A$, hay al menos $A$ grupos en $S$ y suman $n-d$. En particular el prefijo inicial de pagos iguales a $k$ tiene longitud $b\le2$.

## 3. Presupuesto cuando $J\ge2$

Si $b=0$ basta la primera ronda. En los demás casos aplicamos el argumento de [SALIDAS_H, §§3 y 4](SALIDAS_H.md) al rayo **mayor** con las siguientes precisiones. No usamos la reducción de su §2. Aquí $b\le2$ por la forma de $D_i$.

Sea $Z(j)$ la cantidad máxima de huecos en un intervalo de $[1,k-1]$ con a lo sumo $j$ largos no huecos. La prueba por cargos de SALIDAS_H da la siguiente condición suficiente.
$$
 e\ \ge\ R+P+bJ-\binom{b+1}2+\sum_{j=0}^{J-1}Z(j). \tag{1}
$$
Aquí $R$ acota el número de rondas regulares con $f_0>f_1$, las dos filas mayores disponibles. $P$ cubre el coste regular debido a huecos. Recordamos la cuenta. Las primeras $J-b$ salidas dejan reservas y cuestan a lo sumo los primeros $J-b$ términos de la suma de $Z$. Después hay a lo sumo $b$ niveles. Cada una de esas reservas cobra a lo sumo $b$ veces más. Las restantes reservas cuestan entre sí y contra las filas finales a lo sumo $\binom b2$ tras compensar el área libre como en SALIDAS_H, §3. Los huecos para las salidas posteriores y las filas finales usan los últimos $b$ términos de $Z$. Esto da $(J-b)b+\binom b2=bJ-\binom{b+1}2$. Los créditos, el descenso de los restos positivos y la cuenta del área en un primer fallo son los de [CREDITO_RAYOS, §§2 y 3](CREDITO_RAYOS.md). Nada de esto requiere $b\le J-2$.

**Filas menores aún libres.** Los $J-b$ pedidos de salida iniciales son distintos y menores que $k$. Si hay huecos, el mayor está a lo sumo en $k-J-1$ porque hay al menos $J+2$ rayos por $p$. Por tanto los últimos $J$ largos menores que $k$ están libres al pagar esas salidas. Son suficientes por ser los pedidos distintos. La regla de la menor fila suficiente también los coloca por debajo de $k$. Desde la segunda ronda quedan a lo sumo $k-1-h-(J-b)$ filas de largos menores que $k$. Al comenzar la primera ronda con $f_0>f_1$ queda a lo sumo una copia de $k$. Cada ronda regular retira al menos dos filas. Podemos usar
$$
 R=(k-h-J+b)/2 .
$$

**Huecos regulares.** Los $U-C$ huecos inferiores son $1,\ldots,U-C$. No separan filas libres. De los restantes hay $C-1$. Por la fórmula $\Phi_b$ de CREDITO_RAYOS, con $b\le2$, podemos tomar
$$
 P=\max(C-1,\,2C-6).
$$
En efecto, un hueco en la primera frontera cuesta uno. Si se concentran los $C-1$ huecos en la segunda, el crédito dos deja coste $2(C-3)^+$. Basta el máximo por convexidad.

**Ahorro en las salidas.** Después de los $U-C$ huecos iniciales las separaciones son de al menos dos. Por tanto $Z(j)\le h-(C-2-j)^+$. Con solo $j=0,1$ ahorramos $(C-2)^++(C-3)^+\ge P-1$. En (1) basta entonces
$$
 e-k/2\ \ge\ (J-1/2)h+3J/2-1. \tag{2}
$$
Aquí usamos $b\le2$ y $J\ge2$.

## 4. Las incidencias pagan (2)

Siempre tenemos
$$
 e\ge L(h+1),\qquad e\ge (L-1)(J+1).
$$
La primera cota cuenta pares entre los dos mayores rayos de $p$. La segunda cruza el mayor con una exterior de tamaño $J+2$. Quitamos la posible intersección de ambos.

Si $L\ge J+2$, cada punto fuera del rayo final da al menos $L-1$ pares hacia él en rectas restantes. Puede perder uno por el rayo hacia $q$. Cada restante cubre a lo sumo tres de esos pares. Así $3e\ge(L-1)k$ y
$$
 e-k/2\ge \left(1-\frac{3}{2(J+1)}\right)
 \max\{(J+2)(h+1),(J+1)^2\}.
$$
Para $h=J$ el primer término da en (2) margen $J/2$. Para $h>J$ el margen crece, pues $(J+2)(1-3/(2(J+1)))>J-1/2$. Para $h=J-1$ el segundo término da margen $J/2$, que crece al disminuir $h$.

Solo puede quedar $L=3$, $B=3$, $J=2$. Ahora todas las exteriores de $p$ tienen hasta cuatro puntos y al menos una tiene tres, por el rayo de $q$ de tamaño $B$. Contando todos los $3k$ pares hacia el rayo final se tiene $3k\le3e-1$. Por tanto $e-k/2\ge(e+1)/2\ge3h/2+2$, justo (2).

Si $J=1$, solo hay un nivel de demanda. Podemos usar (B) del Lema 7 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md). En efecto, el conteo de todos los pares hacia el rayo final da $2e\ge Lk$. Tenemos $k\ge U$ y $L\ge3$, luego $e\ge k/2+U$.

## 5. La torre opuesta

Reponemos los huecos de $p$ con la cadena forzada de [PARED_H, §1](PARED_H.md). En el otro extremo colocamos la primera cadena ordinaria, con las etiquetas $c_i$ de §2. El orden se conserva mientras cada una vive por [DOS_BORDES, §2](DOS_BORDES.md). La pared de $p$ es la torre mixta de umbral dos. La pieza de $Q$ tiene la serie y pureza pedidas. Si $L=3$ y $J=2$ es posible que el último piso tenga una sola parte de tamaño tres. Da la escalera vacía y el balance del Lema 0 de RY sigue siendo válido. Las partes forzadas de $p$ miden a lo sumo $U-1<L$.

Para $q$ elegimos el final común de tamaño $d$, incluso con $d=0$ como en DOS_BORDES. La parte opuesta mide
$$
 \lambda_s=1+\#\{i:c_i\ge s\}
$$
mientras $\lambda_s\ge2$. Después mide al menos uno. Buscamos los valores $j_s$ de la torre de $q$ de manera que $j_s\le\lambda_s$ en $s\le k$ y toda esquina defectuosa esté en $s\le k$ con $j_s=\lambda_s\ge2$. Usamos estos pasos.

1. Ponemos en orden decreciente amplio los valores de al menos tres. Ocupan $z_3$ posiciones. Allí coinciden con $\lambda_s$ salvo por el aporte de $r_4$ en el nivel dos, que no cambia nada donde $s\le z_3$. En efecto, para $i\ge3$ se tiene $c_i=z_{i+1}$, completando con ceros.
2. Hay $m=z_2-z_3$ copias del valor dos. Ponemos
$$
 t=\min(m,\lceil r_4/3\rceil)
$$
descensos completos $2,1,0$.
3. A partir de la posición $z_3+3t+1$ colocamos tantas copias consecutivas del dos como queden y quepan hasta $k$. Si se puso alguna, seguimos con $1,0$. Las copias restantes van en descensos completos $2,1,0$. Cerramos con los $1,0$ y ceros sueltos que falten.

Alcanza el multiconjunto porque hay al menos $m$ unos y otros tantos ceros. Se baja de a lo sumo uno y se termina en cero. Todas las posiciones con dos llegan como máximo hasta $z_2+2t$ si contamos solo los primeros $t$ descensos y la meseta de §5, paso 3. En efecto, el último dos de esos descensos está en $z_3+3t-2$. Tenemos $2t\le2r_4+r_3$, de modo que esas posiciones hasta $k$ están cubiertas por $c_1$. Los descensos adicionales con dos comienzan después de $k$.

Si queda algún dos para la meseta, entonces $t=\lceil r_4/3\rceil$ y ésta comienza después de $c_2=\min(k,z_3+r_4)$. Allí $\lambda_s=2$. Por consiguiente, toda esquina defectuosa está cubierta con igualdad. Los pisos de coincidencia tienen al menos dos partes porque el extremo allí mide dos o, si mide más, está en $s\le z_3$ y $s\le z_{\lambda_s}\le n-d-\lambda_s$ con desigualdad estricta para $d=0$.

Las paredes tienen largos $n-L$ y $n-d$ en el eje común, con posibles columnas vacías en la segunda si $d=0$. La dilatación por $w$ y el pegado de [CUBO](../h-salto/CUBO.md) concluyen. $\square$

## 6. Por qué se intercalan los descensos

Si se pusieran todos los doses seguidos inmediatamente después de los valores altos, con $r_4>0$ y $m\ge2$, el primer dos sería una esquina defectuosa frente a una parte de tamaño al menos tres. Faltaría cubrir su maximal. Los descensos iniciales evitan esa esquina.

Con una única restante de tamaño cinco y ninguna de cuatro, la misma maniobra en el nivel tres puede consumir demasiado. Un descenso $3,2,1,0$ antes de la meseta desplaza el último tres en tres posiciones. La demanda adicional de nivel dos es solo dos. Si la meseta no alcanza el final del tablero y se necesita repetir el tres, queda una posición sin justificar. Es un límite de esta construcción.

## 7. El caso $B\le2$ sin el cómputo de H

Sea $L=\max(A,d)$. En la pared de $q$ ponemos el final común de tamaño $d$. Para $d=0$ usamos la convención de [DOS_BORDES, §3](DOS_BORDES.md). Los demás rayos dan descensos $1,0$ y ceros. Esta pared no tiene esquinas defectuosas. Cubre por grado la proyección de cualquier pila de $Q$ con a lo sumo $n-d$ pisos. La arista queda cubierta si $d>0$.

Si $L\le2$, usamos también esa pared para $p$ con final común. Sirve la pila de [D′](../../continuacion-2026-11-27/informe.md) con recta máxima de $Q$, pues su tamaño es al menos $d$. Supongamos $L\ge3$. Elegimos el rayo mayor como final de la pared de $p$, así que su largo es $k=n-L\le n-d$. Las exteriores de $p$ miden a lo sumo cuatro. Sea $H$ su máximo y $D_1$ la suma de sus tamaños menos dos por cada una.

Si $D_1<k$, todas las demandas positivas se pagan en la primera ronda del tablero de $p$. Hay a lo sumo dos niveles y al menos tres copias de $k$. No hay pagos si $H=2$. Reponemos la cadena de $p$ como en §5. Todos los pisos con el extremo forzado de tamaño al menos dos tienen cortes. Una eventual parte única de tamaño tres no deja una esquina deficiente sin cubrir.

Si $D_1\ge k$, entonces $H\ge3$. Tomamos una recta máxima de $Q$. Para $L\ge H$ usamos como tal el rayo final y aplicamos el Corolario 18 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md). El único índice que podría requerir control es $i=1$ para $H=4$. La demanda allí es al menos $D_1\ge k$. Si $L<H$ tenemos $L=3,H=4$. Usamos la exterior máxima y el Corolario 19 de RY con umbral tres y final de tamaño $L$. La demanda en $i=1$ es al menos $D_1-2+1\ge n-4$. Así se obtiene en ambos casos la pared de $p$ con la proyección y la cobertura de esquinas pedidas. Hay a lo sumo $k$ pisos. La dilatación y [CUBO](../h-salto/CUBO.md) concluyen también en este caso.

[Revisión independiente](REVISION_CUATRO_BORDES.md).
