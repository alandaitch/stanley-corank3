# Activación por la derecha sin salvedad

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Resultado

En [Sitios superiores, §6](SITIOS_SUPERIORES.md) puede quitarse la salvedad de activación por la derecha. Se mantienen la condición de entrada, las cotas de capacidad y las demás hipótesis. En particular no se cambia la disposición de grupos ni qué grupos se activan en cada paso.

Escribimos las palabras de un grupo de dos sitios de la derecha en **orden invertido**. En esta orientación todos los avances locales que necesitamos están entre cero y $w$, el peso de la letra que entra en el paso. En efecto, cuando el grupo gana esa letra, la inversión vuelve a convertir $v$ en $w-v$. Si no la gana, el grupo ya activado está en el orden físico después de la inserción y las diferencias locales requeridas están entre $-w$ y cero. Esto vale también cuando solo el primero de los dos sitios tiene superior. Los índices posteriores se insertan por dentro del primero y el segundo sitio es la única inserción pendiente dentro del grupo. Las posiciones sin sitio entre ambos índices requieren un cuidado que se detalla en §5.

Llamamos $U,V$ a los dos superiores de los sitios en orden cronológico, con pesos $u,v$. El segundo sitio puede ser auxiliar y entonces $V$ nunca llega. Cada comparación que los usa tiene $w\ge u$ y también $w\ge v$ si $V$ ya figura en el destino. Esto incluye el caso de un último centro de peso libre, pues su peso no determina ninguna de estas ventanas.

Usamos $X=[BC]$ y decimos que un superior exige $Y$ si en la fila considerada tiene obligación de emparejarse con una $B$. En un sitio directo normal el primer par de letras tiene una de las formas
$$
 P_U=X,\quad [UB],\quad [UC]
$$
y la tercera letra completa $U,B,C$. El símbolo $X$ admite apertura en el orden $B\,C$ cuando se necesite. Lo mismo vale para $V$. En el sitio de $V$ aún ausente solo figuran $X$ o $B\,C$.

## 2. Entrada en el estado excepcional

El caso pendiente es la activación de un grupo derecho cuya palabra invertida vieja es $SL$, con $S=[CC]$, $L=[BB]$, y en que $U$ exige $Y$ en su primera aparición. Cuando se activa se inserta precisamente $U$.

En las notaciones de Sitios, la aparición de $LS$ en el orden físico del grupo que se activa significa $v_i=0$. En efecto se activa el primer paquete de la numeración y $H_i\ge1$. De aquí resulta $D_i\le a(i)+1$. Como se inserta por la derecha, $D_{i+1}\le D_i$, y entonces
$$
 x_{i+1}\le a(i)+1-e_{i+1}.
$$
Una de las $e_{i+1}$ obligaciones es la de $U$ y todas las demás se satisfacen en los sitios ya activos, de los que quedan libres exactamente $a(i)+1-e_{i+1}$. Las $X$ de la fila caben enteramente en esos sitios. Es por tanto posible no pedir ninguna $X$ al grupo que se activa.

Usamos como destino
$$
 C\,C\,[UB]\,B. \tag{A}
$$
Las dos $C$ son individuales. Los tres cortes interiores de $SL$ abierto se sirven tras la primera $C$, la segunda $C$ y el final de $[UB]$, respectivamente. Los aumentos son $0,0,u$. Los extremos avanzan en cero y $u$. Si este es el último paso no se requiere más.

## 3. Cuando se mantienen las dos obligaciones

Si $V$ llega inmediatamente después y ambos superiores exigen $Y$, usamos
$$
 C\,C\,[UB]\,[VB]. \tag{D}
$$
En el paso desde (A) los cortes interiores se conservan con avance cero y el extremo final aumenta en $v$. Mantenemos (D) mientras ambos exijan $Y$. Sus dos parejas ocupan los dos sitios y no hay mixtas disponibles en el grupo. Los cortes interiores en cualquiera de (A) y (D) son los mismos, tras $C$, $CC$ y $CC[UB]$.

En las demás situaciones salimos de (A) o (D) como sigue. Consideramos primero palabras contiguas de los dos sitios. En §5 se precisa cuándo se puede suponer esa contigüidad.

## 4. Salida y regreso a los sitios normales

**Si $U$ deja de exigir $Y$.** Tomamos su sitio normal. El primer par es $X$ o $[UC]$. Los dos cortes tras $C,CC$ alcanzan el final de ese par, con avances $\beta,\beta-\gamma$ o $u,u-\gamma$. Se distinguen tres casos para el segundo sitio.

- Si $V$ aún está ausente, usamos su sitio normal. El corte tras $CC[UB]$ alcanza el final del grupo con avance $\beta$.
- Si $V$ está presente sin exigir $Y$, usamos su sitio normal. El mismo corte alcanza el final del primer par de ese sitio. El avance es la masa del par menos $\gamma$, o sea $\beta$ o $v$.
- Si $V$ exige $Y$, usamos en su sitio $C\,[VB]$. El corte tras $CC[UB]$ alcanza exactamente el final de esa $C$. Mantenemos $C\,[VB]$ mientras $V$ exija $Y$, independientemente del estado posterior de $U$. En cuanto $V$ deja de exigirlo pasamos al sitio normal, pues la $C$ alcanza $X$ o $[VC]$ con avance $\beta$ o $v$.

**Si $U$ sigue exigiendo $Y$ pero $V$ no lo exige o sigue ausente.** Usamos una única fila intermedia de la tabla.
$$
\begin{array}{c|c}
 \text{estado de } V&\text{palabra}\\ \hline
 \text{ausente}&X\,[UB]\,C\\
 \text{presente y suelto}&X\,[UB]\,C\,V\\
 \text{emparejado con }C&B\,C\,[UB]\,[VC]
\end{array} \tag{P}
$$
La $X$ en las dos primeras líneas está cerrada exactamente cuando el reparto de los sitios de esa fila la pide. En otro caso se abre en $B\,C$. En la última línea los dos sitios están ocupados y las letras iniciales siempre se dejan individuales.

Al entrar desde (A) o (D), los cortes tras $C$ y $CC$ alcanzan el final de las dos primeras letras con avances $\beta,\beta-\gamma$. El corte tras $CC[UB]$ llega al final de $BC[UB]$ con avance $\beta-\gamma$.

Desde (P) se pasa en la fila siguiente a cualquier pareja de sitios normales. Esto admite que $V$ se inserte justo en ese paso. El posible corte tras $B$ y el de después de $BC$ llegan al final de $P_U$. Los aumentos son, respectivamente,
$$
 (\gamma,u,u+\gamma-\beta),\qquad(0,u-\gamma,u-\beta),
$$
en el orden de los tres posibles $P_U$. Tras $BC[UB]$ usamos el final del primer par del sitio siguiente, de masa $p$. El aumento es $p-\beta$, uno de $\gamma,v,v+\gamma-\beta$, incluido $\gamma$ cuando $V$ sigue ausente. Si hay un corte interior tras $BC[UB]C$ en (P), llega al final del grupo nuevo con aumento $v$. Todos los avances pertenecen a $[0,w]$. Los extremos, como en todos los pasos, avanzan en cero o en el peso entrante. No quedan condiciones posteriores al regreso a los sitios normales.

## 5. Cómo mantener juntos los dos sitios

Para que todas las comparaciones anteriores se realicen sobre bloques contiguos, hacemos la siguiente precisión sobre el orden de las posiciones. En cada lado recorremos desde el exterior hacia el centro. Los grupos de dos sitios usan el orden de sus primeros índices y dentro de cada uno conservamos el orden de aparición de sus superiores. Las posiciones de superiores sin sitio propio son individuales. Las intercalamos entre los grupos comparando su índice con el **primero** de cada grupo. Los auxiliares tienen índice infinito. Así, si un índice sin sitio cae cronológicamente entre los dos índices de un grupo de ese lado, se lo coloca inmediatamente más adentro que el grupo entero, respetando el orden con los demás individuales. No se pone nunca un individual entre los dos sitios de un grupo.

Esta elección no cambia el orden de las posiciones que sí tienen sitio. En un paso que inserta un individual, todos los grupos de ese lado en los que ya está presente un superior quedan más hacia el exterior. Todos los pendientes quedan más hacia el centro. Los grupos activos sin superior admiten ambos signos en sus sitios de $B,C$. Si se inserta el segundo superior de un grupo después de algún individual cronológicamente intermedio, dicho individual puede quedar más hacia el centro que la inserción. Esto es lícito porque las posiciones de estos individuales están vacías o son una sola letra suelta. Sus cortes se conservan con desplazamiento cero o $w$. Ningún otro grupo con superior presente se interpone, ya que el emparejamiento de sitios fue por índices consecutivos entre los de su lado.

Se conservan las posiciones relativas de todos los grupos respecto del núcleo y los signos de todos los paquetes pendientes. En particular, las palabras (A), (D) y (P) son contiguas siempre que se usen. En cada etapa contienen las mismas letras y pagan exactamente las mismas parejas por tipos que los sitios sustituidos. La condición de entrada no cambia porque todos los individuales todavía están ausentes en la primera fila. Esto completa la eliminación de la salvedad. $\square$
