# Continuar después de usar cadenas ordinarias enteras

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Datos y resultado

Usamos el balance de [MARCAS_LIVIANAS, §2](MARCAS_LIVIANAS.md). Un número fijo $r$ de marcas de rango tres tiene pesos propios positivos $a_v$, de suma $A$. Los otros $n$ puntos son ordinarios de peso común $w$. Todos los pesos son enteros. Una secante tiene al menos dos marcas y un ordinario. Las restantes son las rectas que evitan todas las marcas. Su cantidad es $e$. Sea $K$ el máximo número de ordinarios en cualquier recta.

Supongamos que se han preparado $t$ pisos iniciales con toda la demanda de las secantes. Llamamos $U$ al número de unidades ordinarias sueltas en esos pisos. Se permiten estos pagos adicionales.

- Para cualquier sublista de las restantes, todas sus partes de tamaño al menos dos en unidades de $w$. Una recta de tamaño $g$ paga $g-1,g-2,\ldots,2$.
- Para cada marca $v$, cualquier sublista de sus grupos sobre rectas que contienen una sola marca puede haber pagado todos sus incrementos positivos $g-1,\ldots,1$. Se admite quitar además entradas de incremento cero, siempre con el balance siguiente.

Ponemos $k=n-t$. Para la marca $v$ sea $F_v$ la lista de tamaños de sus grupos aún no pagados. Las entradas pendientes de la marca deben ser los incrementos $g-1,\ldots,1$ por cada $g\in F_v$ y ceros hasta llegar a $k$ entradas. Definimos
$$
 z_i(v)=\sum_{g\in F_v}(g-i)^+ .
$$
Sea $Z_1\ge\cdots\ge Z_r$ la lista ordenada de los $z_1(v)$.

**Lema.** En cualquier sucesión con $n\to\infty$ basta que
$$
 K=o(n),\qquad e-U=\Omega(n^2),\qquad Z_i\le k-i \quad(1\le i\le r)
 \tag{1}
$$
para poder realizar desde cierto índice todas las frecuencias pendientes en los $k$ pisos finales, con su ventana interior. Las torres empiezan juntas en el orden prescrito, antes de toda parte ordinaria y con su máximo incremento pendiente cada una. Terminan en ese mismo orden con sus pesos propios. No se impone ninguna cota sobre los pesos en este lema.

El paso desde el prefijo a la primera composición de la continuación se comprueba aparte. También la proyección del ideal de las marcas en la escalera final si se usa el pegado de MARCAS_LIVIANAS.

**Caso inmediato.** Si $e=\Theta(n^2)$ y $t=o(n/K)$, las dos últimas condiciones de (1) se cumplen automáticamente. En efecto, $U\le nt=o(n^2)$. Además, los grupos de cada $F_v$ son disjuntos sobre los ordinarios y tienen tamaño a lo sumo $K$. Por tanto $z_1(v)\le n(1-1/K)$ y $k-z_1(v)\ge n/K-t\to\infty$. Esto admite $t=O_r(K)$ cuando $K=o(\sqrt n)$.

## 2. Reservar las partes grandes

Ordenamos los incrementos pendientes de cada torre de mayor a menor. La altura $j_s(v)$ en el piso local $s$ es el número de índices $i\ge1$ con $z_i(v)\ge s$. Mientras son positivos, los $z_i(v)$ decrecen estrictamente. Por eso cada altura baja a lo sumo una unidad por paso.

Sea $\mathcal L$ la lista de restantes que todavía no pagaron sus partes no unitarias. El margen de masa es
$$
 \binom k2-\sum_{s,v}j_s(v)
 -\sum_{M\in\mathcal L}\left(\binom{|M|}2-1\right)=e-U .
 \tag{2}
$$
Es el balance de pares de MARCAS_LIVIANAS, §5. Cada recta con una o más marcas y $g$ ordinarios usa $\binom g2$ incrementos unitarios. Cada restante usa todos sus pares menos uno en partes no unitarias. De las $e$ unidades que sobran ya se consumieron $U$. En particular $k=\Theta(n)$ por (1).

Tomemos $m=\lceil 4\sqrt n\rceil$. La suma de tamaños de las rectas de $\mathcal L$ con al menos $m$ puntos es a lo sumo $2n$. En efecto, si son $f$ y tienen $I$ incidencias, $I^2\le n(I+f^2)$ y $f\le I/m$ por las intersecciones y Cauchy. Como cada tamaño es $o(k)$, se pueden repartir en un número acotado de sublistas, cada una de suma a lo sumo $k/2$. Basta cerrar cada sublista al no entrar la recta siguiente. Cada una salvo la última queda con más de $k/3$ desde cierto índice. Repartimos luego entre ellas las demás rectas de $\mathcal L$, sin limitar las sumas después de este paso. Si no había sublistas creamos una. Sea $b$ una cota entera fija para su cantidad en la sucesión.

Fijamos un entero $C\ge 8(b+r+1)$. En cada sublista hacemos una sola cadena. Para esa sublista definimos
$$
 D_i=\sum_M(|M|-1-i)^+,\qquad q_i=\min(D_i,k-C(i+1))
$$
en sus niveles positivos. Fuera de esos niveles ponemos $q_i=0$. Hasta un nivel después del último positivo el tope lineal es positivo porque $K=o(k)$. Las etiquetas positivas $q_i$ son estrictamente decrecientes. La cadena en el piso $s$ mide uno más la cantidad de etiquetas de al menos $s$, o cero si ninguna alcanza $s$. Así baja a lo sumo de uno en uno hasta llegar a dos y luego desaparece. Su altura mientras vive es a lo sumo $(k-s)/C$.

Como en [MT_COMPARABLE, §2](MT_COMPARABLE.md), los restos $R_i=D_i-q_i$ son convexos y no crecientes. En efecto, son la parte positiva de una sucesión convexa hasta el primer cero posterior a los niveles de demanda y se continúan con ceros. Para $i\ge m$ toda recta activa está en la cuenta de tamaños grandes de la sublista, luego $D_i\le k/2$. El tope está por encima de esa cantidad hasta el último nivel. Así $R_i=0$ para $i\ge m$. Para cada tamaño exacto $j\ge2$ quedan $R_{j-1}-R_j$ partes, en cantidades no crecientes. Al sumar todas las sublistas se mantienen estas propiedades.

## 3. Espacio en cada piso

Para $s\le k/2$ la suma de las alturas de las torres es a lo sumo $rK=o(k)$. Para $s>k/2$ y una altura $j=j_s(v)>0$ se cumple
$$
 z_1(v)-s\ge z_1(v)-z_j(v)\ge (j-1)s/K .
$$
En efecto, hay al menos $s/K$ grupos de tamaño mayor que $j$ por $z_j(v)\ge s$, y cada uno aporta $j-1$ a la diferencia. En particular $j\le1+2K(k-s)/k$.

Si $k-s\ge4r$ y $s>k/2$, las torres suman a lo sumo $(k-s)/2$ desde cierto índice. En los pisos anteriores sirve la misma cota por $rK=o(k)$. Las cadenas ordinarias suman a lo sumo $b(k-s)/C$. Cuando $k-s<4r$ ya no queda ninguna cadena ordinaria y cada altura positiva de torre mide uno, por la cota sobre $j$. Hay a lo sumo $k-s$ alturas positivas. En efecto, para tener $i$ de ellas hace falta $s\le Z_i\le k-i$. Esto prueba en todo piso la capacidad de $k-s$ unidades además de los pesos propios.

Colocamos las torres y cadenas con las unidades libres según [MT_COMPARABLE, §5](MT_COMPARABLE.md). La regla de MT respeta la ventana y conserva el orden de las torres. El número de tramos de unidades entre partes, incluidos los extremos, es acotado. Se conserva un separador de ancho cero donde muere una cadena.

## 4. Completar las partes pequeñas

Antes del relleno hay tantas unidades libres como $e-U$ más la suma de los tamaños de las partes faltantes, por (2). Se omite el primer piso para el relleno a coste $O(n)$. Usamos franjas de $\lfloor k^{3/4}\rfloor$ pisos, con la construcción de [MT_COMPARABLE, §§5 y 6](MT_COMPARABLE.md). Cada tramo cambia por sus extremos y las unidades persistentes se trasladan juntas cero o una unidad a la izquierda. Hay a lo sumo $r+b+1$ tramos y un número acotado de cambios en cada paso.

La parte de tamaño $j\le m$ se hace en un intervalo persistente de ese ancho. Se repite hasta el límite permitido por la franja o hasta agotar el tamaño. Se acorta luego una unidad por piso hasta soltar las últimas dos unidades. Los tamaños se tratan en orden decreciente y las cantidades no crecientes aseguran que las partes originadas por estos acortamientos no excedan lo pedido. El margen necesario para pérdidas por persistencia, redondeo y ancho sobrante queda en
$$
 O_{r,b}(k^{7/4}+k^{3/4}m^2+km)=o(n^2).
$$
Esto basta por (1). Al final solo quedan las torres sin incrementos, en el orden prescrito. Se prueba el lema. $\square$

Al quitar solo los tamaños pequeños de una cadena ordinaria ya no se puede aplicar sin más la convexidad de §2. Por ejemplo, si de una sola recta restante de tamaño cinco ya se pagaron las partes dos y tres, quedan cero partes de tamaño tres y una de tamaño cuatro. La lista no es no creciente. El lema pide cadenas enteras para conservar esa propiedad.

## 5. Aplicación a las secantes

**Corolario.** En las hipótesis iniciales de §1 sea $\mathcal S$ la lista de secantes. Para cada $F\in\mathcal S$ con $g_F$ ordinarios elegimos una restante $M_F$ de longitud $\ell_F$. Las elegidas son distintas. Pedimos
$$
 \ell_F w\ge A,\qquad
 t=\sum_{F\in\mathcal S}(g_F+\ell_F-1)=o(n/K).
 \tag{3}
$$
Suponemos $K=o(n)$ y $e=\Theta(n^2)$. Para las marcas pedimos un ideal puro de la serie del dual de su expansión con proyección contenida en la escalera de algún orden de sus pesos. Entonces vale Stanley para el dual de la expansión completa desde cierto índice.

En particular basta $K=o(\sqrt n)$ y una elección de una restante distinta por secante de tamaño al menos $\max(2,\lceil A/w\rceil)$. En efecto, $t=O_r(K)$ porque hay a lo sumo $\binom r2$ secantes. Para cuatro marcas no se requiere hipótesis adicional sobre su geometría interna, por [MARCAS_LIVIANAS, §1](MARCAS_LIVIANAS.md). Si están alineadas se aplica directamente [CENTROS_FIJOS](CENTROS_FIJOS.md).

### Tramos de secantes

Ordenamos las secantes y usamos un tramo por cada una. En sus primeros $g_F$ pisos van al principio los pesos de las marcas que no están en $F$, individualmente y en cualquier orden fijo. Sigue una parte de masa
$$
 \sum_{v\in F\text{ marcado}}a_v+jw,\qquad j=g_F-1,\ldots,0 .
$$
El resto del piso son unidades de masa $w$. En cada paso interno disminuye la parte de la secante en $w$ y los cortes posteriores se mueven $w$ a la izquierda. El piso final tiene una frontera de masa $A$ y a partir de allí unidades.

### Tramos de las restantes elegidas

Inmediatamente después del tramo de $F$ hacemos $\ell_F-1$ pisos. Su primera parte recorre los tamaños en unidades
$$
 \ell_F-1,\ \ell_F-2,\ \ldots,\ 1 .
$$
Detrás se ponen las marcas individuales con unidades intercaladas y luego todas las unidades sobrantes. El orden y la cantidad de unidades intercaladas se preparan para el tramo siguiente.

- Si queda otra secante, se pone primero la lista de las marcas que no están en ella. Luego van las marcas de esa próxima secante, en cualquier orden y sin unidades intercaladas.
- Si es el último tramo, se ponen las marcas en el orden requerido por la proyección de su ideal. Después de cada marca se colocan tantas unidades como su máximo incremento pendiente en el lema de §1. Si no hay incrementos positivos no se necesita ninguna.

La cantidad de unidades de preparación es a lo sumo $rK$. Hay suficientes porque $t=o(n)$ y $K=o(n)$. La masa ordinaria del primer bloque de este tramo está incluida también dentro de la capacidad $n-s$ del piso absoluto $s$. En efecto ese bloque mide a lo sumo $K$ unidades y $n-s\sim n$.

### Ventana

En la primera transición desde el tramo de $F$, todo corte propio nuevo $l$ cumple
$$
 l\ge(\ell_F-1)w\ge A-w .
$$
Si $l\le A$, sirve el corte anterior $A$. Si $l>A$, sirve el primer corte de la progresión $A+jw$ que no sea menor que $l$. Es propio, pues la masa anterior supera a la nueva en $w$. Esto permite reordenar todas las marcas. No hace falta que $\ell_F-1$ alcance $A/w$.

En los pasos internos del tramo de la restante se acorta la primera parte en $w$. Todo corte se desplaza $w$ a la izquierda. Al acabar se elimina la unidad inicial. Así queda un piso en el que todos los cortes están respaldados por los desplazados en $w$ del piso anterior. Para iniciar la próxima secante se fusionan sus marcas y $g_{F'}-1$ de las unidades siguientes, donde $F'$ es esa secante. Para iniciar la continuación se fusiona cada marca con las unidades preparadas a su derecha y se forman las partes ordinarias prescritas más allá de todas las marcas. Todas las fusiones solo quitan cortes.

### Balance

Cada restante elegida ya pagó toda su cadena, incluida como unidad la primera parte de su último piso. Por cada marca ajena a la secante del piso se usó un incremento cero. En los tramos de las restantes elegidas todas las marcas usaron incremento cero. Hay suficientes ceros porque fuera de las secantes cada marca reparte al menos $n-t$ ordinarios en grupos de tamaño a lo sumo $K$, y $(n-t)/K\gg t$ si $t>0$. Aquí $\gg$ indica que el cociente tiende a infinito. Todos los incrementos positivos de los grupos de una sola marca quedaron para la continuación, que existe por el caso inmediato de §1. Para $t=0$ se usa directamente esa continuación.

El último piso da la composición prescrita sobre las marcas. El pegado y la cuenta de la serie de MARCAS_LIVIANAS, §2, completan la prueba. $\square$

El traslado exige una restante disponible cada vez que se usa. Si su tamaño no llega a la cota de (3), la frontera $A$ puede quedar más de $w$ por delante del primer corte nuevo. Los cortes interiores de la parte de la secante no están disponibles. Este corolario no cubre pesos arbitrariamente grandes respecto de las longitudes ordinarias.

[Revisión independiente](REVISION_CONTINUACION_CADENAS.md).
