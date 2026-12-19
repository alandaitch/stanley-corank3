# Pila de ternas arcoíris con un tablero hasta masa dos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos las clases $U,V,Q$ y los pesos $a\le b,A$ de [PILA_ARCOIRIS](PILA_ARCOIRIS.md). Las únicas rectas largas mixtas son ternas arcoíris. No imponemos condiciones sobre las geometrías internas de $U,Q$. Sean $n=|V|$, $m=|U|$, $K$ el tamaño de una recta máxima en $V$, y $k=n-K$. Para $n=1$ usamos $K=1$. Ponemos
$$
 t=1+2\lfloor b/a\rfloor.
$$

**Teorema.** Basta cualquiera de las siguientes condiciones para realizar la serie del dual de la expansión mediante un ideal puro en tres variables.

- $K\le t+1$.
- $V$ tiene rango tres y $k<K$.
- $K>1$ y $m\le t(n-1)/(K-1)$.

La primera condición admite hasta $2+2\lfloor b/a\rfloor$ puntos por recta interna de $V$. El peso $A$ puede ser arbitrario.

La novedad es que, cuando $k\ge K$, podemos omitir el último piso de masa uno y construir todas las demás composiciones sin reservar la recta máxima para los últimos pisos. Esto evita reunir las cadenas persistentes.

## 2. Recta máxima con pocos exteriores

Supongamos que $V$ tiene rango tres y $k<K$. Escribimos $J,B,R_i$ para el máximo del tamaño menos dos, la cantidad de rectas y las demandas de las secundarias de $V$ después de excluir una recta máxima, como en [ARCOIRIS_DOBLE](ARCOIRIS_DOBLE.md). Si $R_1<k$ sirve [GIRO_EXTERIORES, §2](GIRO_EXTERIORES.md#2-una-pila-con-el-primer-piso-libre).

En otro caso $k\ge3$ por (3) de ARCOIRIS_DOBLE y $J\le k-2$. En efecto, una secundaria de tamaño $k+1$ contendría todos los exteriores y ninguna otra secundaria podría contener dos. Esto daría $R_1=k-1$.

Aplicamos D′ con las mismas demandas al tablero de $K$ filas mayores de longitud $k-1$ y una fila de cada longitud menor positiva. El margen entre área y demanda ponderada es $B-(n-1)$. Por (2) y (3) de ARCOIRIS_DOBLE se tiene
$$
 B-(n-1)\ge(k-1)(K-1-k/2)\ge\binom k2.
$$
Esto supera o iguala $\lfloor(k-1)/2\rfloor+\binom{J+1}2$. Son exactamente las hipótesis de conteo del [Lema 2 de D′](../../continuacion-2026-11-27/informe.md), incluido $J\le(k-1)-1$.

Para el Lema 3 de D′, si $i\ge2$ está activo y $\beta_i$ cuenta las secundarias con aporte positivo al nivel $i$, la desigualdad (1) del Lema 1 de D′ da
$$
 R_i-(k-1)\le\binom{\beta_i}2-i\beta_i+1\le\binom{\beta_i}2.
$$
La primera ronda todavía ofrece $k-1$ a todos los niveles porque $K\ge J+2$. Así la misma prueba de los Lemas 2 y 3 y la Proposición 4 de D′ construye las cadenas. Se antepone un piso de unidades como en GIRO_EXTERIORES. El argumento también da un criterio para otros tamaños si $J\le k-2$ y
$$
 B-(n-1)\ge\lfloor(k-1)/2\rfloor+\binom{J+1}2.
 \tag{1}
$$

## 3. Tablero hasta masa dos

Supongamos $k\ge K$. Tenemos $n\ge2K$ y $K\ge2$. Tomamos **todas** las rectas internas de $V$. Escribimos $B_0$ para su cantidad y ahora usamos
$$
 J_0=K-2,\qquad R_i^0=\sum_{F}(|F|-1-i)^+.
$$
El tablero tiene dos filas de longitud $h=n-2$ y una de cada longitud positiva menor. Su área vale $\binom n2-1$. La demanda ponderada vale $\binom n2-B_0$ por el conteo de pares. El margen es $B_0-1$. No hace falta encontrar una recta real de dos puntos.

### 3.1. Margen

Se cumple
$$
 B_0-1\ge\lfloor(n-2)/2\rfloor+\binom{K-1}2.
 \tag{2}
$$
Si $n\ge(K-1)(K-2)$, basta $B_0\ge n$, como en el Lema 1 de D′. Supongamos $2K\le n\le(K-1)(K-2)$. Para cada secundaria $F$ que corta a la recta máxima sea $u_F$ el número de sus puntos exteriores. Se tiene $\sum u_F=Kk$ y $\sum u_F(u_F-1)\le k(k-1)$. Por Cauchy,
$$
 B_0-1\ge\frac{K^2 k}{K+k-1}.
$$
Esta última cota menos $(n-2)/2+\binom{K-1}2$ es cóncava en $n$. Basta comparar los extremos. En $n=2K$ la cota supera $K^2/2$ y el objetivo es $K(K-1)/2$. En $n=(K-1)(K-2)$ el objetivo es $n-1$. Para este extremo la cota es al menos $n-1$ si $K^2(n-K)\ge(n-1)^2$.

En efecto, la diferencia es $K^2(2K-9)+6K-1>0$, pues el intervalo no vacío exige $K\ge5$. Queda probado (2). Como $J_0\le h-1$, el Lema 2 de D′ garantiza las filas necesarias.

### 3.2. Demanda de dos niveles consecutivos

En el Lema 3 de D′ cambia la primera oferta. Para $i\ge2$ esa oferta vale ahora $n-1-i$. En efecto, si $p=J_0\ge i$, la fila de índice $p$ desde cero mide $n-1-p$. El valor $n-1-i$ es menor que $h$.

Sea $\beta_i^0$ la cantidad de rectas con aporte positivo en $R_i^0$. Por el conteo de repeticiones de puntos en esas rectas,
$$
 R_i^0\le n+\binom{\beta_i^0}2-(i+1)\beta_i^0.
 \tag{3}
$$
En cada punto común a $v$ de esas rectas se cuentan $v-1\le\binom v2$ repeticiones. Cada par de rectas aporta a lo sumo una.

Si el nivel $i$ aún tiene demanda positiva, todos sus pagos anteriores y los del nivel $i-1$ fueron regulares. Sea $c$ el número de esos pagos en el nivel $i$ con oferta menor que $h$. Siempre que hubo pagos, el primero es uno de ellos. Cada pago contado salvo el primero usa la cota del Lema 3 de D′. Si quedan $d$ pagos contados, incluido el actual, hay al menos $(i+1)d$ filas libres. La oferta $u_i<h$ implica que quedan a lo sumo $i+u_i$ filas, pues por debajo de la fila $p$ no se repiten longitudes. Luego $u_i\ge1+(i+1)(d-1)$.

Si $c\ge\beta_i^0=:b_0\ge1$, se habría pagado al menos
$$
 n-1-i+(b_0-1)+(i+1)\binom{b_0-1}2.
$$
Esta cantidad es al menos el lado derecho de (3). La diferencia vale $(i+1)(b_0-1)+i\binom{b_0-1}2$. Contradice que quede demanda positiva. Por eso $c<\beta_i^0\le\beta_{i-1}^0$. La diferencia de demandas adyacentes empezó en $\beta_{i-1}^0$ y bajó a lo sumo $c$ veces en una unidad. Sigue estrictamente positiva, como requiere el Lema 3. La Proposición 4 de D′ ya da todas las cadenas.

### 3.3. Composiciones y serie

Usamos las composiciones de [D′, §4](../../continuacion-2026-11-27/informe.md) de masas $n-1,\ldots,2$. Puede haber pisos de una sola parte. Su escalera es vacía y todos los pisos posteriores también tienen escalera vacía por anidamiento. Esto no cambia ni la fórmula de la escalera ni la pureza de los pisos no vacíos.

En el conjunto de los pisos, para $i\ge1$, se cuentan $R_i^0$ partes de tamaño al menos $i+1$. Por diferencia, la cantidad de partes de tamaño $j\ge2$ es la cantidad de rectas de tamaño al menos $j+1$. El cálculo del numerador en D′ da así el coeficiente correcto en grado $n-l$ para $l\ge3$. En efecto, el término de cierre de la suma de los pisos está en grado $n-2$ y no interviene en esos coeficientes. Esto determina la serie completa porque el ideal y el vector del dual tienen grado a lo sumo $n-3$. Añadimos el piso de masa uno con una sola parte y el de masa cero vacío. Ambos dan escalera vacía.

## 4. Intercalación

En el tablero de §3 cada parte del primer piso mide a lo sumo $K-1$. Tomamos cada parte como un bloque distinto. Hasta la masa dos usamos las reglas de intercalación de [PILA_ARCOIRIS, §3](PILA_ARCOIRIS.md#3-los-bloques-que-no-se-separan). Al pasar de masa dos a masa uno basta borrar una unidad de $V$, dentro de la parte de tamaño dos si la hay. El corte que sigue al borrado se desplaza en $b$ y los anteriores no cambian. No hay que juntar varias cadenas persistentes. Al pasar a masa cero borramos la última letra de $V$.

Si los bloques iniciales tienen tamaños $l_i$, su suma es $n-1$ y la capacidad de [PILA_ARCOIRIS, §5](PILA_ARCOIRIS.md#5-criterio-más-amplio-y-límites) satisface
$$
 \sum_i\min(l_i,t)\ge(n-1)\min\left(1,\frac{t}{K-1}\right).
$$
Las condiciones primera o tercera del teorema garantizan capacidad al menos $\min(m,n-1)$. Se aplica el resto de PILA_ARCOIRIS.

Si $V$ es colineal, el único bloque mide $n-1=K-1$ y se tiene la misma conclusión directamente. Para $n=1$ no se necesitan bloques. Si $V$ tiene rango tres y $k<K$, ya se aplicó §2. Esto termina la prueba.

## 5. Límites

La aplicación literal del Lema 3 de D′ al tablero de masa dos falla en la primera ronda. Apenas hay dos filas máximas. Cuando $K\ge4$ la oferta del segundo nivel es $n-3$, inferior a $n-2$. La cuenta (3) usa todas las rectas y compensa esa pérdida.

El criterio de capacidad no cubre por sí solo $K>t+1$ y $m>t(n-1)/(K-1)$. En ese rango se pueden seguir usando los tamaños reales de los bloques, (1) o [GIRO_EXTERIORES](GIRO_EXTERIORES.md). No se concluye aquí el caso general.

[Revisión independiente](REVISION_TABLERO_DOS.md).
