# Usar una recta con una marca para pasar de una secante a otra

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos los datos de [CONTINUACION_CADENAS](CONTINUACION_CADENAS.md). En un matroide simple de rango tres hay un número fijo $r$ de marcas, de rango tres y pesos enteros positivos $a_v$. Su masa total es $A$. Los $n$ ordinarios tienen peso común entero positivo $w$. Llamamos $K$ al máximo número de ordinarios en cualquier recta, $e$ a la cantidad de rectas sin marcas y $g_F$ al número de ordinarios sobre la recta $F$. La masa de $F$ es
$$
 m_F=g_Fw+\sum_{v\in F\text{ marcado}}a_v .
$$

Las secantes tienen al menos dos marcas y un ordinario. Sea $s$ su cantidad y sea $b$ la cantidad de ellas con $m_F<A$. Se puede usar como **puente** una recta con a lo sumo una marca y masa de al menos $A$. Pedimos que los puentes elegidos sean distintos.

**Teorema.** Supongamos $s\ge1$. Elegimos
$$
 h=\max(1,b)
$$
puentes y distinguimos uno como final. Para el conjunto de las marcas suponemos que hay un ideal puro con la serie del dual de su expansión y con proyección en la escalera de algún orden de sus pesos. Si el puente final tiene una marca, exigimos que ese orden empiece por ella.

En una sucesión con $n\to\infty$ basta
$$
 K=o(n),\qquad e=\Theta(n^2),\qquad
 K\left(\sum_{F\text{ secante}}g_F+\sum_{M\text{ puente}}g_M\right)=o(n)
 \tag{1}
$$
para que valga Stanley para el dual de la expansión completa desde cierto índice. La prueba es a mano. Si $s=0$ no hace falta ningún puente, por [EXTENSION_CENTROS](EXTENSION_CENTROS.md) cuando se tiene la hipótesis de proyección para todo orden, o por CONTINUACION_CADENAS con prefijo vacío bajo las dos primeras condiciones de (1).

En particular, para cuatro marcas cualesquiera de rango tres, la hipótesis de proyección vale en cualquier orden por EXTENSION_CENTROS, §3. Si $K=o(\sqrt n)$ basta $e=\Theta(n^2)$ y la existencia de los $h$ puentes, porque $s,h$ son acotados. Para cuatro marcas colineales se dispone de [CENTROS_FIJOS](CENTROS_FIJOS.md).

Un caso concreto es $b\le1$ con una marca $p$ que tiene un grupo de $g$ ordinarios en una recta sin otras marcas y $gw\ge A-a_p$. Con esa recta como puente final no hace falta que haya una recta sin marcas de masa comparable con $A$. Si además todas las secantes salvo a lo sumo una contienen a $p$, y las que lo contienen ya tienen masa al menos $A$, se puede aumentar su peso arbitrariamente conservando esas desigualdades.

## 2. Orden

Si $b>0$, ponemos primero una de las $b$ secantes de masa menor que $A$ y destinamos un puente no final a cada una de las otras $b-1$. Si $b=0$ empezamos con una secante cualquiera. Las secantes de masa al menos $A$ se pueden poner en cualquier lugar entre las demás. Se coloca cada puente no final inmediatamente antes de la secante a la que se destinó. El puente final se reserva para la salida después de todas las secantes.

Usamos pisos de espesor $w$. Desde el primero hasta el último del prefijo cada piso tendrá a lo sumo $O_r(K)$ unidades comprometidas en incrementos, partes ordinarias no unitarias o reservas para el paso siguiente. Hay espacio porque el número de pisos es a lo sumo la suma entre paréntesis de (1), que es $o(n/K)$.

## 3. Tramo de una secante

En una secante $F$ usamos $g_F$ pisos consecutivos. Las marcas de $F$ forman una sola parte con su masa más $jw$ para $j=g_F-1,\ldots,0$. Las otras marcas van sueltas. Fijamos cualquier orden de esos bloques para todo el tramo. Después van solo unidades ordinarias. Cada paso interno conserva los cortes anteriores al bloque que se acorta y mueve los posteriores $w$ a la izquierda.

La última composición del tramo tiene un corte en $A$ y todos los cortes siguientes en progresión de paso $w$. Por tanto se puede iniciar el tramo siguiente si su primera parte mide por lo menos $A-w$. En efecto, para un corte nuevo $l$ entre $A-w$ y $A$ sirve $A$. Para $l>A$ sirve el primer punto de la progresión que no es menor que $l$. Es propio pues el total anterior supera en $w$ al nuevo.

En particular, toda secante de masa al menos $A$ que siga directamente a otra secante se inicia con su bloque conjunto en primer lugar. La primera parte mide $m_F-w$.

## 4. Puentes no finales

Sea $M$ el puente que se destina a la secante $F$. Prepararemos en él la primera composición del tramo de $F$ usando marcas individuales y reservas de unidades. La preparación de un bloque de $F$ consiste en colocar sus marcas consecutivas, con $g_F-1$ unidades inmediatamente después de la última. En la entrada a $F$ se fusionan todas esas partes. El resto de marcas van sueltas en su posición prevista.

### Sin marcas en el puente

Ponemos primero el bloque de $M$ de tamaño $(g_M-1)w$ y lo reducimos hasta $w$ en $g_M-1$ pisos. Detrás van la preparación de $F$, en el orden deseado, y las unidades sobrantes. La primera parte al comenzar mide $m_M-w\ge A-w$. Los cortes internos se desplazan $w$ a la izquierda por paso. En la entrada al tramo de $F$ se quita la unidad inicial y se hace la fusión prevista, como en CONTINUACION_CADENAS, §5.

### Con una marca en el puente

Sea $p$ esa marca. La primera parte recorre
$$
 a_p+(g_M-1)w,\quad \ldots,\quad a_p+w,\quad a_p
$$
en $g_M$ pisos, con solo el último valor cuando $g_M=1$. La primera parte al comenzar mide también $m_M-w\ge A-w$. El orden de la preparación de $F$ se elige de la siguiente manera.

- Si $p$ pertenece a $F$, ponemos después de $p$ las demás marcas de $F$, luego las $g_F-1$ unidades y a continuación las marcas ajenas a $F$.
- Si $p$ no pertenece a $F$, elegimos $p$ como **primera marca suelta** de todo el tramo de $F$. Siguen las marcas del bloque de $F$, sus $g_F-1$ unidades y las restantes marcas.

Detrás van todas las unidades sobrantes. El orden después de la primera parte se conserva. Las transiciones internas desplazan todos los cortes $w$ a la izquierda. En la última composición del puente la primera parte ya mide $a_p$. Para entrar a $F$ se borra una unidad sobrante **del final** y se hace la fusión preparada. Cada corte propio conservado permanece en su sitio. En particular $p$ no necesita saltar a una posición posterior. En este tramo no hay condición sobre el orden al terminar, pues el siguiente paso desde una secante solo usa el corte en $A$ y las unidades siguientes.

## 5. El puente final y la continuación

Si el puente final es una restante, usamos su cadena completa hasta $w$, con las marcas detrás en el orden prescrito por la proyección. Después de cada marca reservamos tantas unidades como indique su máximo incremento pendiente en la continuación. Se quita la unidad inicial y se hacen las fusiones en las torres y luego en las partes ordinarias.

Si el puente final lleva una marca $p$, **no gastamos su grupo en el prefijo**. La primera torre de la continuación es la de $p$. Tiene como primer incremento al menos $g_M-1$ porque no se ha utilizado esa recta. Así, la primera parte de la continuación mide al menos $m_M-w\ge A-w$. La última composición de la secante previa sirve por §3 para todos sus cortes, sin reservas previas y sin cambiar el orden de las torres.

Falta comprobar que se obtiene esa continuación. Todas las secantes ya se pagaron. Cada puente ordinario usado pagó su cadena entera y cada puente con una marca usado pagó la lista completa de incrementos positivos de un solo grupo propio. En los demás lugares de cada marca, fuera de sus secantes y esos incrementos positivos, se usó un cero. Hay suficientes. Antes de empezar, una marca tiene al menos $(n-\sum_{F\text{ secante}}g_F)/K$ grupos de ordinarios en sus rectas de una sola marca. Ese número excede la longitud del prefijo por (1) desde cierto índice. La lista pendiente de cada marca consta por tanto de todas las entradas positivas de sus grupos no usados y ceros hasta el largo requerido.

Se aplica el caso inmediato de [CONTINUACION_CADENAS, §1](CONTINUACION_CADENAS.md). La continuación empieza con los máximos pendientes en el orden previsto y termina en ese mismo orden con los pesos individuales. Se agrega el ideal de las marcas y se usa el balance de [MARCAS_LIVIANAS, §2](MARCAS_LIVIANAS.md). Esto prueba el teorema. $\square$

## 6. Límites del ordenamiento

Un puente con una marca no se puede tratar igual que uno sin marcas al preparar la salida. El último término de su cadena es el peso propio de la marca. Eliminarlo como si fuera una unidad cambiaría las frecuencias. Para los pasos intermedios se elige el orden de la secante receptora, conservando esa marca al frente o dentro del primer bloque. Para el paso final se exige un orden de proyección que empiece por esa marca y se reserva su grupo sin usar.

La hipótesis de masa del puente se usa para cubrir todos los cortes sin mirar dentro de la última secante. Puede haber otros pasos válidos gracias a cortes interiores entre bloques distintos. El conteo de puentes no pretende ser necesario.

[Revisión independiente](REVISION_PUENTES_MARCAS.md).
