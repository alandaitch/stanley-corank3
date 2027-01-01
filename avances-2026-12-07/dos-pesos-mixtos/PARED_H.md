# Una pared de H y una segunda lista de centros

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. La cara que deja H

Sea $Q$ simple de rango tres, con $n$ puntos. Agregamos un centro $p$ en una extensión simple del mismo rango. Los rayos de $p$ son los grupos en que las rectas por $p$ reparten $Q$. Sea $A$ el mayor tamaño de esos rayos. Sea $H$ el tamaño máximo de las rectas de $Q$ que no son rayos. Usamos primero peso uno en $Q$.

**Lema.** En los ejes $x,y,z$ se pueden elegir dos ideales.

- $G$ es puro de grado $n-3$ y tiene la serie del dual de $Q$.
- $B_p$ está en $y,z$ y tiene la serie del dual de la contracción del centro en $Q\cup\{p\}$.

La proyección de $G$ en $y,z$ está contenida en $B_p$. Cada maximal de $B_p$ de grado menor que $n-2$ pertenece a esa proyección. En una de las direcciones $y,z$ el largo de $B_p$ es a lo sumo $n-A$. Además se puede conseguir al menos una de las siguientes cotas en $G$.
$$
 z<n-H\qquad\text{o bien}\qquad x<n-H. \tag{1}
$$

*Prueba.* Seguimos [CIERRE_H](CIERRE_H.md), [UMBRAL_H](UMBRAL_H.md), [EXTERIOR_H](EXTERIOR_H.md) y [SALIDAS_H](SALIDAS_H.md). En todos los casos $B_p$ usa una torre del [Lema 15 de RY](../../avances-2026-11-29/rayos/RESULTADO.md), con $z$ como eje de las posiciones. Sus longitudes en $z,y$ son $n-g_f$ y $n-1-j_1$, respectivamente. Aquí $f$ es el rayo final y $j_1$ es el máximo de $g_i-1$ para $i\ne f$, por el orden de la torre mixta. Si el mayor rayo es el final, sirve el largo en $z$. En otro caso sirve el de $y$.

**Pegado de RY.** Para $H\ge3$, en los Corolarios 18 y 19 de RY, la pila de $Q$ se construye con una recta máxima. Por tanto $z<n-\max(A,H)$. Las condiciones de proyección y de maximales son las del Teorema 17 de RY.

**Tablero con exterior final.** En EXTERIOR_H, también con la variante de la fila duplicada de CIERRE_H, se tienen esas mismas condiciones y la pila satisface $z<n-H$.

**Tablero ordinario.** En los usos de [FINAL_RAYOS](FINAL_RAYOS.md) la construcción directa puede dar una pila del matroide que ya contiene el centro. Necesitamos extraer la pila de $Q$. Sean $k=n-g_f$, $z_i=\sum_{j\ne f}(g_j-i)^+$ y $E_i$ las demandas de las exteriores. Reponemos los huecos $z_i$ positivos. Forzamos al extremo final la cadena de etiquetas positivas $z_2,z_3,\ldots$. El primer pago usa las filas $z_2,z_1$. Si $z_2=0$, no hay cadena forzada y se descarta $z_1$ si es positivo. Las demás cadenas son las que resolvieron el tablero. Las demandas totales son
$$
 E_i+z_{i+1}=\sum_{F\subset Q,\ F\ne f}(|F|-1-i)^+,
$$
donde se suman rectas de $Q$ y se omite $f$ solo si es recta. Es el balance del Lema 0 de RY para $Q$ con $k$ pisos. Con $g_f=1$ no se omite ninguna recta y el término $[n-k=\mu]$ es cero para $\mu\ge3$.

El tablero repuesto tiene $g_f$ filas de largo $k$ y una de cada largo menor. Las cadenas dan por tanto composiciones de masa $n-s$ en cada piso $s$. Usamos la regla de transición del Lema 4 de RY. Si un piso tiene una sola parte, no tiene cortes y es vacío como escalera. Los siguientes tampoco tienen cortes por la ventana. El cálculo de serie del Lema 0 sigue siendo válido, pues la fórmula de la escalera da cero en una sola parte. Se conservan las composiciones vacías de cortes en la cuenta. La pureza se comprueba en los pisos no vacíos. Hay al menos uno por la serie.

En la torre mixta de umbral dos se usan los mismos argumentos de EXTERIOR_H. Hasta $s=z_2$ la última parte mide $j_s\ge2$. Estos pisos tienen dos partes como mínimo, pues $s\le z_{j_s}\le n-g_f-j_s$. Todas las esquinas defectuosas están allí. Después vale $j_s\le1$. Basta que la última parte mida al menos uno o que el piso sea vacío. Esto da las dos condiciones de cara.

Si $H\ge3$, la demanda $E_{H-2}$ es positiva. Una cadena ordinaria alcanza ese nivel. Su ladrillo inicial mide al menos $H-1$. Podemos colocarlo primero, opuesto al forzado, pues la regla de transición permite elegir el orden inicial. Con la convención $[0,n-s-l)\times[0,l)$ en $x,y$ para un corte $l$, esto da $x<n-H$ en el primer piso. Por anidamiento vale en todos. Para $H=2$ usamos este tablero ordinario con cero niveles exteriores. La cota $z<n-2$ se sigue del grado. Esto prueba (1). $\square$

Al dilatar por el peso común $w$ cada celda se vuelve un bloque de lado $w$. El grado de un maximal en dos dimensiones pasa de $g$ a $wg+2(w-1)$. En particular, los maximales de grado menor que $nw-2$ siguen en la proyección dilatada. Usamos la [dilatación de ASINTOTICO](../h-salto/ASINTOTICO.md).

## 2. Dos excepciones, una de ellas con rayos de hasta dos fuera de su recta común

**Teorema.** Sean $p,q$ dos puntos de pesos enteros positivos arbitrarios. Los demás puntos tienen un peso entero positivo común $w$. Supongamos que cada recta por $q$ distinta de $pq$ contiene a lo sumo dos puntos ordinarios. Vale Stanley para el dual de la expansión. No hay cota sobre los rayos de $p$, ni sobre las rectas por los ordinarios de $pq$.

*Prueba.* Sea $Q=N-\{p,q\}$, $n=|Q|$, $d=|Q\cap pq|$. Si $Q$ tiene rango a lo sumo dos, basta el caso de una recta con hasta dos exteriores de [CUBO](../h-salto/CUBO.md), completando la recta si hace falta.

En rango tres usamos el lema de §1. Elegimos como eje común de ambas paredes la dirección de $B_p$ con largo a lo sumo $n-A\le n-d$. Puede ser $y$ o $z$. En las unidades sin dilatar ponemos la pared de $q$ en ese eje y en $x$. Si $d>0$, su última clase sobre el eje común es la de $pq$, de longitud $d$. Si $d=0$, usamos cualquier orden. Su proyección sobre el eje común alcanza $n-d$ si $d>0$ y queda dentro de $[0,n)$ si $d=0$.

La cara de $G$ está dentro de esa nueva pared. En efecto, la coordenada común $j$ cumple $j<n-d$. Para la parte que contiene $j$, su extremo derecho $e(j)$ cumple $e(j)\le j+2$ cuando $d=0$ o $j<n-d$. Por grado se tiene $x+1\le n-2-j\le n-e(j)$. La pared de $q$ es pura. Tras dilatar por $w$, el criterio de dos paredes de CUBO se aplica con arista de largo $w(n-d)$. Los maximales deficientes de $B_p$ ya estaban cubiertos. $\square$

## 3. Muchos pesos en una recta completa

**Teorema.** Sea $T$ una recta completa de un matroide simple de rango tres. Los $n$ puntos de $Q=N\setminus T$ tienen peso común $w$. Todos los puntos de $T$ admiten pesos propios. Elegimos $p\in T$ sin restricción sobre sus rayos. Para cada otro centro $q\in T$ suponemos que hay a lo sumo un rayo de tres o más puntos de $Q$. Sea $s_q$ el tamaño de ese rayo, o cero si no lo hay, y $b_q$ la cantidad de rayos de tamaño dos.

Basta que los perfiles $(s_q,s_q+2b_q)$ de los centros distintos de $p$ se ordenen de modo no decreciente en las dos coordenadas. También basta, sin ordenar esos perfiles, que cada uno de esos centros pese al menos $w$.

Esto incluye las siguientes situaciones con pesos arbitrarios en $T$.

- Todos los centros salvo $p$ tienen solo rayos de tamaño uno o dos.
- Cada centro salvo $p$ tiene a lo sumo un rayo no unitario.
- $T=\{p,q\}$ y $q$ tiene un solo rayo de tres o más puntos, o ninguno.

*Prueba.* Usamos la construcción de dos listas de [RECTA_PERFILES, §3](RECTA_PERFILES.md). La primera lista consta solo de $p$. La segunda contiene los demás centros. Si $Q$ tiene rango menor que tres usamos la primera pared ordinaria en cualquier orden y la pieza del núcleo vacía. En rango tres elegimos $G$ y $B_p$ como en §1. El eje común es $z$. Las paredes ordinarias de la segunda lista usan $z,x$.

Para el último centro $q$ de la segunda lista ponemos su rayo largo al final si $G$ cumple $z<n-H$, y al principio si cumple $x<n-H$. En efecto, ese rayo es una recta de $Q$ que evita $p$, luego $s_q\le H$. En la primera orientación $G$ no entra en el tramo final de tamaño $s_q$. En la segunda, dentro de ese tramo inicial, se cumple $x<n-H\le n-s_q$. En los demás tramos alcanza la cota de grado, como en §2.

Bajo la hipótesis de los perfiles, elegimos las composiciones hacia atrás por el refinamiento de [SUFIJO_RAYOS, §2](SUFIJO_RAYOS.md). Bajo la hipótesis de los pesos, ordenamos por $s_q$ no decreciente y mantenemos la orientación elegida para todos los rayos largos. Al pasar de una composición a la siguiente, en el tramo largo de salida el extremo de llegada es igual o mayor. En los otros tramos el extremo de salida excede al de llegada en a lo sumo uno. Se cumple la desigualdad de saltos de RECTA_PERFILES en ambos casos.

Tras la dilatación usamos $B_p$ en lugar de la escalera ordinaria de la primera lista. Su serie es la misma. Los descensos desde el núcleo quedan en las dos paredes. Los descensos desde la primera pared hacia la caja común caben por $z<nw$ después de dilatar. Como esa lista tiene un solo centro, no hay comparación con otra composición. Los maximales de grado bajo de $B_p$ están cubiertos por el núcleo y por tanto no dan maximales en la unión. Los demás conservan el grado requerido. El cálculo de la serie por soportes de RECTA_PERFILES se aplica sin cambios. $\square$

## 4. Obstrucción al paso siguiente

El argumento de §2 usa que $e(j)\le j+2$ antes de la última clase. Con otro rayo de tamaño $s\ge3$, su primer índice $j$ tiene $e(j)=j+s$. La cota de grado deja $s-2$ unidades sin justificar en esa columna. En §3 se pudieron evitar gracias a (1), pues en la recta completa la caja solo pide $z<n$. En §2, si $d>0$, una de las dos paredes debe además alcanzar la arista $n-d$. Las dos elecciones de extremo no se pueden prescribir por separado. No se deduce el caso general de dos excepciones.

[Revisión independiente del pegado](REVISION_PARED_H.md).
