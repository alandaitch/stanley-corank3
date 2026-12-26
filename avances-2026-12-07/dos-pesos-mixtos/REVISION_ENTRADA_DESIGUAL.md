# Revisión de la entrada con paridades distintas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una falla en el lema de [Entrada desigual](ENTRADA_DESIGUAL.md) ni en las tablas de la versión con el ejemplo de cinco índices de $B$ y $k=3$. Revisé los argumentos de forma independiente, sin consultar el código del autor. La pérdida posible de una pareja $CC$ en §4 está cubierta por el recuento de pares cuando $Z>0$. La alternativa para tres $B$ garantiza exactamente el contacto anunciado. En una [nota separada](TRIPLE_DESIGUAL.md) propongo un refuerzo fuera de la forma de palabras inferiores usada en este lema.

## 1. Ejemplo y alcance

En la primera ronda objeté el ejemplo $b=5,c=4,s=2,k=4$. Si $k$ se elige por minimalidad, se necesitaría $H>5\cdot3-6=9$ y a la vez $H\le4\lfloor5/2\rfloor=8$. La versión actual lo reemplaza por $k=3$.

Verifiqué las ternas $C_i B_{i-j} B_{i+j}$ para $0\le i\le3$, $j=1,2$, con índices de $B$ módulo cinco. Cada par de $B$ determina su punto medio $i$, y para un mismo $i$ los extremos de los dos pares son disjuntos y distintos de $B_i$. Los cuatro $A_{i\bmod2}B_i C_i$ no repiten ningún par previo ni entre sí. Las ternas restantes son bases de un matroide simple de rango tres. En efecto, para el intercambio de una base con otra, fijadas las dos letras que se conservan, se excluye a lo sumo una completación. Si hay una sola opción es la otra base. Además cada par está en alguna base.

Con $H=8$ y $Z=4$ se tiene $7<8\le9$ y $k=3$. La forma inferior del lema obliga a las dos primeras mixtas al principio aun si hay una $C$ antes de la última mixta. Con $\beta=4,\gamma=3$ el corte 14 no alcanza el siguiente corte 19 de $LBXXS$ ni de $BLXXS$. Para los órdenes invertidos el 7 no alcanza el 13. El ejemplo ataca la restricción concreta de la palabra inferior, sin demostrar imposibilidad en otras familias.

## 2. Comparación de todos los índices

Hice una cuenta propia a partir de las tablas escritas. Para cada letra o bloque tomé el vector de multiplicidades de $B,C$. Comparé inventarios, números de mixtas, parejas superiores y todos los índices dados. En las dos tablas del §3 el inventario de $P/R$ es $(u+p,u+q)/(u+p-1,u+q)$ para los valores de la columna. En la tabla del §4 sustituí $Y$ por una y dos mixtas, verificando una letra $B$ adicional arriba, el mismo número de letras $C$ y $j$ mixtas adicionales abajo.

Para que la comparación pueda repetirse a mano, doy los avances de los índices en el orden de las tablas. Cada carácter corresponde a un corte inferior no inicial. Uso $0$ para cero, $b$ para $\beta$, $c$ para $\gamma$ y $d$ para $\beta-\gamma$. Son las cuatro diferencias permitidas por el criterio de coeficientes del lema.

| §3, $p$ par | $(0,1)$ | $(0,3)$ | $(2,1)$ | $(2,3)$ |
|---|---|---|---|---|
| $(1,0)$ | bd | bddb | b0bd | b0bddb |
| $(2,0)$ | c0bd | c0bddb | b0c0bd | b0c0bddb |
| $(3,0)$ | bdb00b | bdb00c0b | b0bdb00b | b0bdb00c0b |
| $(2,1)$ | 0bd | 0bddb | db0bd | db0bddb |
| $(3,1)$ | bb00b | bb00c0b | b0c0b0b | bc00c0b0b |

| §3, $p$ impar | $(1,0)$ | $(1,2)$ | $(3,0)$ | $(3,2)$ |
|---|---|---|---|---|
| $(1,0)$ | 0b | 0bdb | b00b | b00bdb |
| $(2,0)$ | 0c0b | 0c0bdb | b00c0b | b00c0bdb |
| $(3,0)$ | 0c0c0b | 0c0c0c0b | b00c0c0b | b00c0c0c0b |
| $(2,1)$ | ddb | ddbdb | bb00b | cc0b00b |

| §4 | $j$ | $P$ | $t=1$ | $t=2$ |
|---|---|---|---|---|
| par | 0 | LYC | dbd | ddbd |
| par | 1 | LYC | dd | ddd |
| par | 2 | LYCSL | ddd0b | dddd0b |
| par | 3 | LYCSL | ddcb | dddcb |
| impar | 0 | BY | b | bb |
| impar | 0 | YLB | 0b0 | 00b0 |
| impar | 0 | YSLB | 0c0b0 | 00c0b0 |
| impar | 1 | BYSL | bd0b | bbd0b |
| impar | 1 | YSLB | 0cb0 | 00cb0 |
| impar | 2 | BYSL | bcb | bbcb |
| impar | 2 | LBSY | dbb | dbbb |

Son 58 comparaciones de palabras y 297 cortes, con 94 ceros, 110 avances $\beta$, 34 avances $\gamma$ y 59 avances $\beta-\gamma$. La cuenta es simbólica y admite igualdad de los pesos.

## 3. Extensiones y contactos

En §3 la cantidad de mixtas pendientes arriba tras el prefijo es $s-k-(u-v)$. Es par no negativa en cada rama, incluidas $s=1$ y $k=0$. Los añadidos $XX/BBCC$ preservan la ventaja final de $\beta$ y agregan parejas de ambos colores a la cola inferior. Elegir las columnas mayores admisibles garantiza que toda pareja exigida junto a la suelta ya esté incluida en el núcleo. Las casillas $XCXXL$ y $XSCXXL$ requieren reflexión para $p$ par. Para $p$ impar la reflexión de $XXBL$ y $SXXBL$ da $LBXX$ y $LBXXS$. En todos los casos de §3 con $p\ge3$ se obtiene simultáneamente la terna contigua y el contacto con las mixtas.

En §4 quedan tras los prefijos $p'=p-l+j$ y $q'=q-l+j$. Para $p$ par, cuando $j=0,1$ se tiene $p'\ge2,q'\ge1$ y si se necesita $S$ se agrega inmediatamente. Cuando $j=2,3$ se tiene $p'\ge4,q'\ge3$. Para $p$ impar con $j>0$, $p'\ge3,q'\ge2$. Con $j=0$, la opción $BY$ admite $S$ inmediata si se requiere. Con $p\ge3$, $YLB$ o $YSLB$ aseguran las tres $B$. Para $j=1,2$ la primera opción da el contacto $BY S$ y la segunda da $YS$ junto a tres $B$ contiguas en otra posición. En la última fila se invierte $LBSY$ para obtener $YSBL$. La reflexión de la pila completa conserva la ventana porque las dos masas totales difieren en su anchura. Se conserva igualmente el primer piso de $B$ con unos y doses en unidades de $\gamma$.

Las aperturas de parejas puras de $P$ solo agregan posibles testigos. Los cierres de parejas puras en $R$ quitan obligaciones. El contacto se entiende antes de las aperturas, pudiéndose conservar cerrada la pareja que se desee.

## 4. Cola y posible pérdida de una pareja pura

El calendario de [Dos primeras, §1](DOS_PRIMERAS.md) usa, si $k>0$,
$$
 h_r=\min(r,k-1)+\mathbf1_{r\ge b-u},\qquad
 u=H-\left(b(k-1)-\binom{k}{2}\right).
$$
Para $k=0$ no hay bajadas y las sueltas de $C$ pueden estar en cualquier parte. Para $k>0$, fuera de la excepción indicada en el lema, los núcleos tienen las mixtas al principio, con una posible $C$ adyacente antes de la última. Una suelta de $C$ al principio de la cola o en ese lugar excepcional encuentra la liberada de la primera bajada. La existencia de una $B$ suelta además de la $C$ excepcional en algunas casillas no impide el argumento de Cinco tipos sin cota. Cuando no baja $h_r$ se puede retirar primero esa $B$ o, si no existe, una de cualquier pareja libre. Cuando vuelve a bajar $h_r$ después de la primera vez, ya no hay ninguna $B$ fuera de las mixtas. Los pares puros añadidos al final conservan todas estas propiedades. En la fila $(2,0)$ con $p$ par y $q$ impar, reponer un prefijo no vacío sería peligroso por la posición de la $C$ sobrante. El uso de $(3,1)$ evita ese problema.

En $l=0$, $p$ par, la cola empieza por $BC$ y sigue con parejas completas. Si la primera retirada mantiene $k$, se suprime esa $B$ y queda la $C$ al principio. Si baja de inmediato, quedan dos grupos impares de $C$ separados por la $B$, con una sola pareja perdida. Hay al menos una $B$ fuera de mixtas porque $p\ge2$. En la siguiente retirada el número de mixtas se mantiene en $k-1$ por $b-3\ge k-1$. Se quita la $B$ intermedia y las dos sueltas de $C$ vuelven a poder emparejarse. Esta retirada es posible hasta en $p=2$. No se pierde ninguna oportunidad de $BB$.

Con $c$ par la capacidad normal de $CC$ es al menos $bc/2-H$. El límite $2(H+V)+Z\le bc$, con $Z>0$, deja una unidad entera de margen. Si $c$ es impar, necesariamente $k=s$ es par positivo por $q$ impar, de modo que $H>b-1$ y $b\ge k+2\ge4$. Hay $b-1$ valores positivos de $h_r$. La pérdida normal respecto de $b\lfloor c/2\rfloor$ es $\sum_r\lfloor h_r/2\rfloor\le H-(b-1)$. La oferta normal supera o iguala $bc/2-H+b/2-1$, que cubre $V+1$. Las capacidades puras inferiores se pueden utilizar conjuntamente, de modo que el descuento verificado basta para el empalme completo.
