# Cuatro marcas y una terna con dos pesos altos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Teorema en todo tamaño con una pareja pesada

Sea $N$ simple de rango tres, con cuatro marcas y $n$ ordinarios. Los ordinarios tienen peso común $w$ y las marcas pesos propios. Todos los pesos son enteros positivos. Toda recta tiene a lo sumo tres puntos.

**Teorema.** Si una terna contiene un ordinario y dos marcas de pesos al menos $w$, el vector $h$ del dual de la expansión es una O-sucesión pura. No hay hipótesis sobre las demás ternas. La prueba es a mano.

**Consecuencia asintótica sin condición de pesos.** Existe $n_0$ absoluto tal que para $n\ge n_0$ se admiten pesos arbitrarios en las cuatro marcas. En efecto, si no se aplica el teorema, toda secante de [SECANTES_LOCALES](SECANTES_LOCALES.md) contiene solo dos marcas y alguna pesa menos que $w$. Se cumplen las condiciones de esa nota pues $K\le3$, $S\le6$ y la proyección existe para cuatro marcas. Las cuatro marcas tienen rango tres.

## 2. El núcleo de dos marcas

Llamamos $u,v$ a las dos marcas de la terna elegida y $a,b$ a sus pesos. Sean $p,q$ las otras. El núcleo $Q$ al retirar $p,q$ tiene masa $W=nw+a+b$. Construimos un ideal puro $G$ de la serie del dual del núcleo con pisos en $z$. Se usarán las paredes de $p$ en $y,z$ y de $q$ en $x,z$ según [CUBO](../h-salto/CUBO.md).

Sea $H_u$ la cantidad de ternas de $Q$ con $u$ y dos ordinarios, y $H_v$ la análoga. Sea $V$ la cantidad de ternas enteramente ordinarias. Por disjunción de pares y por el ordinario ya comprometido en $uv$,
$$
 H_u,H_v\le\lfloor(n-1)/2\rfloor,\qquad
 3V\le F=\binom n2-H_u-H_v .
$$

En los pisos $s=1,\ldots,n-1$ de espesor $w$ y masa $W-sw$ ponemos como primera y última parte
$$
 a+w\mathbf1_{s\le H_u},\qquad b+w\mathbf1_{s\le H_v}.
$$
En medio se usan
$$
 c_s=n-s-\mathbf1_{s\le H_u}-\mathbf1_{s\le H_v}
$$
unidades de ancho $w$. Son cantidades no negativas. Si ambas indicadoras valen uno, entonces $n\ge3$ y $n-s\ge2$. Con una sola basta $s\le n-1$. El piso formal $s=n$ consta de la única parte $a+b$ y su escalera es vacía.

Podemos fusionar $V$ parejas de unidades consecutivas, sin solapamiento dentro de cada piso. Para verlo, $\sum c_s=F$. Los valores se reparten en a lo sumo tres tramos de enteros consecutivos descendentes. Hay a lo sumo $(n+2)/2$ impares. Para $n\ge7$ tenemos $F\ge (n-1)(n-2)/2\ge3(n+2)/2$. Así
$$
 \sum_s\lfloor c_s/2\rfloor\ge F/3 .
$$
Para $2\le n\le6$ damos el mínimo de $\sum_s\lfloor c_s/2\rfloor-\lfloor F/3\rfloor$ al variar las dos indicadoras dentro de las cotas indicadas. Basta sustituir $H_u=0,\ldots,\lfloor(n-1)/2\rfloor$ y $H_v=0,\ldots,H_u$ por simetría.

| $n$ | Pares de parámetros | Mínimo |
|---|---:|---:|
| 2 | 1 | 0 |
| 3 | 3 | 0 |
| 4 | 3 | 0 |
| 5 | 6 | 0 |
| 6 | 6 | 0 |

Para $n=1$ el núcleo es una recta. Se toma $G$ vacío.

### Ventana y serie

Antes de las fusiones, los cortes medidos sobre $x$ son todos los de la progresión de paso $w$ entre el final de la primera parte y el inicio de la última, incluidos ambos. Los dos extremos se mueven cero o $w$ a la izquierda por paso. Cada nuevo corte $l$ tiene testigo anterior en $l$ o $l+w$. Si se borra ese testigo por una fusión, el otro candidato está en el extremo de la pareja y se conserva. Los dos candidatos son interiores a la masa anterior. El último piso formal no pide cortes.

Al borrar los ordinarios hasta dejar $u,v$, la terna que contiene ambas marcas da una vez la parte $a+b$. En los demás pisos reales aparecen ambas marcas por separado. En todo el recorrido se aumenta la de $u$ en $w$ exactamente $H_u$ veces y la de $v$ exactamente $H_v$ veces. Cada terna ordinaria da una única parte de ancho $2w$. Las unidades sueltas se fijan por la masa. Por el [balance de las composiciones](MARCAS_LIVIANAS.md), válido aquí con pieza final de rango dos vacía, se obtiene la serie requerida. Las esquinas al final de cada espesor tienen grado $W-3$. La primera y la última parte dan en cada piso no vacío
$$
 z<sw,\qquad y<W-sw-a,\qquad x<W-sw-b . \tag{1}
$$

## 3. Las dos paredes

Escribimos $d$ para la masa de $Q$ sobre la recta $pq$. En la contracción de $p$ sobre $Q$, la clase correspondiente a esa recta, si existe, va al final. Medimos los cortes en $z$. Un corte $L$ da el rectángulo $z<L$, $y<W-L$ en la pared. La pared de $q$ usa $x$ en vez de $y$.

### Caso en que $pq$ no contiene a $u$ ni a $v$

Se tiene $d=\delta w$, con $\delta=0$ o $1$. En la pared de $p$, las clases de $u,v$ miden $a+iw,b+jw$ respectivamente, con $i,j\in\{0,1\}$. Son distintas porque $uv$ ya contiene su ordinario. Ponemos primero las clases puramente ordinarias distintas de la de $pq$. Miden una o dos unidades. Siguen la de $u$, la de $v$ y la de $pq$ si existe.

Hasta $s=n-\delta-i-j$ hay un corte en $sw$ o $(s+1)w$ por los saltos de una o dos unidades. Es propio porque faltan las dos marcas. Basta (1) y $a\ge w$. Para
$$
 n-\delta-i-j<s\le n-1
$$
usamos el corte tras $u$,
$$
 L=(n-\delta-j)w+a.
$$
Es propio por $v$. Se cumple $L\ge(n-1)w$ porque $\delta+j\le2$ y $a\ge w$. Además $L-sw\le a+(i-1)w\le a$. Esto da la inclusión en toda la pared. En la de $q$ se intercambian $u,v$ y se usa $b\ge w$.

### Caso en que $pq$ contiene una marca

Sea $u$ esa marca, intercambiando los nombres si es preciso. Tenemos $d=a$. En cada pared ponemos al final la clase de $u$. Antes de ella va la de $v$, que mide $b$ o $b+w$. Las primeras clases son puramente ordinarias y cubren al menos $n-1$ unidades. Por tanto para cada piso no vacío hay un corte propio en $sw$ o $(s+1)w$. De nuevo basta (1).

En ambos casos cada pared es una escalera pura de su contracción. Si $d>0$, las dos proyecciones sobre $z$ tienen longitud $W-d$ por la clase final. Si $d=0$ basta la cota $W$. Las inclusiones son vacías para $n=1$, con $p,q$ exteriores a la recta del núcleo. Se aplican las dos paredes de CUBO con los pesos de $p,q$ libres. Esto prueba el teorema. $\square$

## 4. Límite del argumento

La terna que contiene a $u,v$ elimina el piso de índice $n$. Si se lo necesitara, el corte $L$ de §3 con $\delta=j=1$ exigiría $a\ge2w$ para llegar hasta $nw$. Asimismo, si $a<w$, los saltos de dos unidades en la pared pueden sobrepasar el margen de la primera parte del piso. El resultado en todo tamaño de §1 exige la pareja pesada.

[Revisión independiente](REVISION_CUATRO_TERNAS.md).
