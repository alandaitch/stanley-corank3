# Una recta de centros y una segunda recta con muchos ordinarios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean $r\ge2$ centros de una recta $L$ de un matroide simple de rango tres. Cada uno tiene un peso entero positivo propio. Los demás puntos, llamados ordinarios, tienen un peso entero positivo común $w$. Sea $M\ne L$ una recta con $K$ ordinarios. Sea $t$ el número de ordinarios fuera de $M$, incluidos los que estén sobre $L$.

**Teorema.** Basta
$$
 K\ge (2r+6)t+2
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura. No se restringe la cantidad de centros fuera de $M$ salvo por esa desigualdad. La prueba es a mano.

Usamos la cuenta de [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md) en su [versión de peso común](../h-salto/MT_DENSO.md). Hay $d$ ordinarios sobre $L$ y $k=K+t-d$ fuera. Cada piso $s=1,\ldots,k$ tiene espesor $w$. Se colocan partes de centro $a_v+w j_s(v)$ y partes ordinarias de tamaño múltiplo de $w$. Llamamos unidad a una parte ordinaria de tamaño $w$.

Recordemos qué se necesita para el balance.

- En el piso $s$ la masa por encima de la suma de los $a_v$ debe ser $(K+t-s)w$.
- Por cada centro $v$, sus rayos fuera de $L$ reparten los $k$ puntos en grupos de tamaños $g$. Los $j_s(v)$ deben recorrer en total una vez $0,\ldots,g-1$ por grupo.
- Por cada recta distinta de $L$ sin centros, de tamaño $\ell$, se necesitan en el conjunto de los pisos las partes ordinarias de tamaños $2w,3w,\ldots,(\ell-1)w$, una de cada tamaño. El resto de las partes ordinarias serán unidades.

En efecto, es la telescopía de MT para las torres y para las partes mayores que una unidad. La masa fija el número total de unidades. Se puede comparar con los pisos reales que eliminan sucesivamente los $k$ puntos hasta $L$. En ellos cada grupo de tamaño $g$ deja exactamente esa lista en el centro y cada recta sin centros deja esas partes no unitarias. La fórmula de serie de [pilas con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md) depende solo de las frecuencias globales para espesor constante. Siempre hay al menos dos partes por los centros.

Solo falta respetar la ventana. Para un corte propio $l$ del piso siguiente se necesita uno anterior en $[l,l+w]$.

## 2. Un tramo de masa constante

Si $M$ contiene un centro $v_0$, lo ponemos primero. En los $K$ primeros pisos su parte mide $a_{v_0}+(K-s)w$. Si $M$ no contiene centro, ponemos primero $(K-s)w$ mientras $s\le K-1$. Una parte final de tamaño $w$ aquí es solo una unidad. Como $d\le t+1$, se tiene $k\ge K-1$. Si hay $v_0$ se tiene $d\le t$ y $k\ge K$.

Durante esos pisos la primera parte disminuye en $w$ por paso. El tramo a su derecha tiene masa constante. Lo forman las masas propias de los demás centros y exactamente $t$ unidades, que usaremos también para agrandar las partes de los centros o para formar partes ordinarias. Un corte interno de este tramo en posición $l$ medida desde su izquierda puede apoyarse en la posición anterior $l$ o $l-w$ del tramo. También sirve su origen, porque es el extremo de la primera parte.

Empezamos con los demás centros en un orden cualquiera, seguidos de las $t$ unidades. En el primer intervalo de pisos usaremos solo esas unidades para las rectas sin centros distintas de $M,L$. En el segundo, un centro por vez podrá tomar unidades de su derecha. Al terminar estarán las $t$ unidades juntas al principio del tramo.

## 3. Rectas ordinarias

Para cada recta sin centros distinta de $M,L$ de tamaño $\ell\ge3$ escribimos $u=\ell-1$. Tiene al menos $u$ puntos fuera de $M$, luego
$$
 u\le t,\qquad \sum \binom u2\le\binom t2,\qquad \sum u^2\le 2t(t-1).
$$
Formamos tandas en orden no creciente de $u$. Seguimos agregando al final de la tanda hasta que el siguiente ancho no quepa en $t$. Entonces empezamos otra. La duración de cada tanda es su mayor ancho $b$. Usamos en paralelo intervalos disjuntos de $u$ unidades. Dentro de cada uno colocamos primero una sola parte de tamaño $uw$. Luego la acortamos en $w$ por paso dejando a su izquierda una unidad más. Al llegar a una unidad quedan todas sueltas. Así se realizan exactamente los tamaños pedidos. Las particiones nuevas de cada intervalo solo agregan un corte una unidad después del comienzo anterior de la parte que se acorta. La ventana vale también de una tanda a la siguiente porque cada una termina en unidades.

La duración total no excede $5t$. Para $t=0$ es inmediato. La primera tanda dura a lo sumo $t$. Si una tanda posterior comienza con $b\le t/2$, la anterior tiene ancho total mayor que $t/2$ y todos sus anchos son al menos $b$. La suma de cuadrados de la anterior es al menos $bt/2$. Si $b>t/2$ basta su primer ancho, al menos $b$, en la tanda anterior. Cobrando cada duración a la tanda anterior obtenemos la cota $t+(2/t)\sum u^2\le5t$.

## 4. Hacer pasar las unidades por los centros

Procesamos los centros del tramo de derecha a izquierda. Al llegar a uno, todas las unidades están juntas a su derecha inmediata. Cada grupo de este centro contiene a lo sumo un punto de $M$. Por ello
$$
 \sum_g(g-1)\le t,\qquad \max(g-1)\le t .
$$
Ordenamos de mayor a menor todos los valores positivos de $j_s(v)$ de esos grupos. Los usamos en pisos sucesivos. Volvemos después al valor cero. De un valor positivo al siguiente se baja en cero o uno, incluido el último paso hasta cero. Sea $b=\max(g-1)$. En el primer piso con valor positivo unimos al centro las primeras $b$ unidades a su derecha. El salto inicial solo quita cortes. En cada descenso de una unidad dejamos la unidad liberada a la izquierda del centro. Su extremo derecho se conserva y el nuevo comienzo está $w$ a la derecha del anterior. Por tanto el corte nuevo se apoya en el comienzo anterior. Al volver a cero ya han pasado $b$ unidades a la izquierda del centro.

Para dejar las unidades disponibles al centro anterior hacemos los $t-b$ pasos restantes. En cada uno una unidad pasa de la derecha inmediata a la izquierda inmediata del centro ya procesado, que ha vuelto a su masa propia. El único corte nuevo está $w$ a la derecha del comienzo anterior de ese centro. Tiene el apoyo requerido, cualquiera sea $a_v$. Los ceros de los pisos ajenos al centro se cuentan entre sus valores en la torre. Como el número de valores positivos es precisamente $\sum(g-1)$ y el total de pisos es $k$, los ceros tienen la multiplicidad correcta.

Para un centro con $m>0$ valores positivos, usamos $m$ pisos positivos, uno para volver a cero y $t-b$ pisos para los traslados restantes. Son $m+1+t-b\le2t$ pisos porque $b\ge1$. Para un centro sin valores positivos usamos $t$ pisos de traslado. Con $t=0$ no hay trabajo. Por tanto todo el proceso de §§3 y 4 entra en $(5+2r)t$ pisos. Sobran pisos para mantener el tramo con unidades al principio hasta que termine la primera parte.

## 5. Salida

Si $M$ no contiene centro, al llegar a $s=K-1$ la primera parte es una unidad. En cada piso posterior eliminamos una unidad inicial. Es posible mientras quede un piso pues $k\le K+t$. Cada corte nuevo se apoya una unidad a la derecha. Se conserva la masa y en el último piso quedan $d$ unidades sueltas.

Si $M$ contiene $v_0$, quedan después del piso $K$ exactamente $k-K=t-d$ pisos para sus otros grupos. En ellos ordenamos los valores de estos grupos en sentido no creciente, incluidos sus ceros. Escribimos $j$ para el valor en el paso $i$, $1\le i\le t-d$. La parte inicial mide $a_{v_0}+wj$. Le siguen $t-i-j$ unidades sueltas y los demás centros. La cantidad es no negativa, pues detrás del valor $j$ quedan al menos $j$ valores menores en el mismo grupo. La suma de la parte y de las unidades disminuye en $w$ por paso. Cada corte nuevo de ese segmento se apoya $w$ más a la derecha en el anterior por el descenso de a lo sumo uno. Esto incluye el primer paso desde el valor cero del piso $K$. Los cortes de los demás centros también se desplazan en $w$ hacia la izquierda.

Hemos verificado el balance y la ventana. Esto prueba el teorema. $\square$

**Obstrucción al intento simultáneo.** Si se agrandaran todos los centros en el primer piso, se requeriría la suma de sus máximos. Los grupos de centros diferentes pueden cortarse. La cota individual de $t$ para cada uno no da la cota conjunta de $t$. El traslado de las unidades evita sumar esos máximos. No da en cambio espacio suficiente si la recta $M$ es demasiado corta para los pasos indicados.

**Signo de la ventana.** En un primer intento las unidades liberadas quedaban a la derecha de la parte que se acortaba. Eso movía el nuevo corte local a la izquierda. El anterior quedaba $w$ más a la derecha, fuera de $[l-w,l]$. Por eso en el tramo de masa constante se libera a la izquierda. La salida de §5 usa en cambio el origen global fijo.

[Revisión independiente](REVISION_RECTA_TRANSVERSAL.md).
