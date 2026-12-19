# La pared lateral de la pila exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Se puede cambiar de eje

Sea $T$ una recta completa de pesos arbitrarios en un matroide simple de rango tres. Los $n$ puntos de $Q$ fuera de ella tienen un peso común $w$. Todos los pesos son enteros positivos. Borramos de $T$ una lista no vacía de puntos con a lo sumo un rayo no unitario cada uno. Llamamos $s_i$ a su tamaño, tomando uno cuando todos son unitarios. Los borramos en orden no decreciente de $s_i$. Sea $s$ el máximo.

**Lema.** Dejemos al menos dos puntos en la recta, de masa total $D$. Supongamos que el núcleo restante admite un ideal puro de la serie pedida apilado en $z$ con $n$ escaleras anidadas. Sus masas son $D+rw$ para $r=n-1,\ldots,0$, todas con espesor $w$. Sea $p_r$ la primera parte efectiva de la escalera de índice $r$ en el eje $x$. Entonces podemos reinsertar todos los puntos por el eje $x$ si
$$
 p_{n-1}\ge(s-1)w.
$$
Para la disposición de la prueba esta condición es también necesaria. No se pide ninguna cota sobre $D$.

*Prueba.* En la cara $x=0$, la altura en $y$ del piso $r$ es
$$
 H_r=D+rw-p_r,\qquad (n-1-r)w\le z<(n-r)w.
$$
Por anidamiento, la mayor altura es la inicial $H_{n-1}$.

La primera reinserción corresponde al último punto borrado. Su contracción tiene en el plano $(z,y)$ partes $(sw,w,\ldots,w,D)$ con $n-s$ partes intermedias. Para $0\le z<sw$ su altura es $D+(n-s)w$. La primera parte de la pared del núcleo cabe exactamente si $H_{n-1}\le D+(n-s)w$. Entonces cabe todo ese tramo. Para $z\ge sw$, el piso de índice $r$ encuentra una altura de $D+rw$, que siempre alcanza.

El [pegado W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) permite reinsertar el punto, cualquiera sea su peso. La cara nueva es toda la escalera de su contracción. En las reinserciones siguientes solo disminuye o se mantiene el tamaño $s_i$ y aumenta la masa de la última parte. Se conservan todos los cortes previos y sus alturas no bajan. W1 se aplica en cada paso. $\square$

**Aplicación.** En una [tabla por columnas](COLUMNAS_RAYOS.md), la primera columna tiene incrementos entre filas de cero o uno por (P). Alcanza su máximo $h$ en $r=n-1$. Si $s>1$ y $h\ge s-1$ la parte inicial mide al menos $hw$ aunque la base sea cero. Si $s=1$ no hay restricción. También sirve la última columna, pues sus incrementos se obtienen restando del salto total el del penúltimo prefijo. En ese caso intercambiamos $x,y$ en el núcleo.

Así la primera tabla de [PIVOTES_NUEVE, §3](PIVOTES_NUEVE.md) sirve para todos los pesos. La condición sobre la suma de dos pesos en esa nota provenía de pegar sobre el eje de la pila.

## 2. Varios rayos en el último pivote

Si el último centro borrado tiene composición de rayos $(u_1,\ldots,u_m)$ en unidades de $w$, mantenemos la última parte $D$. Al comienzo del bloque $i$ de esa composición sea $c=\sum_{b<i}u_b$. La altura de la contracción sobre ese bloque es $D+(n-c-u_i)w$. El máximo de la pared allí es $H_{n-c-1}$. La condición necesaria y suficiente de inclusión es entonces
$$
 p_{n-c-1}\ge(u_i-1)w \qquad\text{para cada bloque}.
$$
En los pasos siguientes alcanza con verificar que las escaleras de las contracciones están anidadas. Lo garantiza, por ejemplo, un refinamiento en cada reinserción, dejando la masa de la recta al final. Falta encontrar tales órdenes en general.

**Revisiones.** [Prueba y control de doce ideales completos](REVISION_PARED_LATERAL.md) con 50.825 monomios. [Segunda revisión y extensión a varios rayos](REVISION_PARED_VARIOS_RAYOS.md). La prueba es a mano.
