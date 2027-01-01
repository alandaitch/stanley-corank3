# Revisión independiente de las tres clases con ternas arcoíris

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [ARCOIRIS_TRES](ARCOIRIS_TRES.md) y [criba_tres.py](criba_tres.py). Tomé la reducción de [ARCOIRIS_COLINEAL](ARCOIRIS_COLINEAL.md) como antecedente. La construcción y las cotas son a mano. La conclusión para las filas supervivientes usa una comprobación entera finita.

## 1. Las dos ventanas

En un tramo de longitud $l\ge2$ las $j$ copias simples y las $p$ dobles consumen $j+2p=l$ letras de peso $b$. Cada una puede recibir una de peso $a$. Se alcanza cualquier cantidad asignada hasta $l$. Un tramo doble del primer piso puede abrirse para comprobar la primera ventana. En $(a,a,b,b)$ los incrementos hasta los cortes indicados en la cara son $b,b-a,b,0$. En $(b,b,a,a)$ son $a,2a,a,0$. Alcanzan porque $2a\le b$. Con una sola $a$ basta $(c,b)$ para $(a,b,b)$ y $(b,c)$ para $(b,b,a)$. Las supresiones completas y las copias simples son directas.

Para la ventana desde el primer piso al segundo, la masa antes del primer $2b$ con $p\ge2$ es inicialmente $jc+2a$. Cubre todas las $a$ anteriores al último $2b$ porque $3j+4\ge l$. Para $l$ congruente con cero, uno o dos módulo tres, $3j+4-l$ vale respectivamente cuatro, cero o dos. Una supresión anterior al primer $2b$ reduce ambos lados por igual. Una posterior no reduce la masa disponible. Hasta esa posición todos los saltos miden a lo sumo $b$. Si $p=1$ ya están allí las letras pedidas antes de la única pareja. Los cortes posteriores a la parte grande son comunes por igualdad de masas y de sufijos. En el grupo de dos unidades el corte interno $b$ alcanza $2b$ aun dejando la pareja cerrada.

El total de parejas posibles es al menos $\lceil(m-3)/3\rceil$ porque se omite a lo sumo una unidad. Se puede abrir cualquier subconjunto. Todas las ventanas entre tramos se concatenan por igualdad de masas. En la terminación con $z\ge2$ cada posición $ia$ del segundo piso alcanza $ia+b$ en el primero. Después de $c$ cada corte del primero alcanza en la cara su posición más $b$. Las otras dos terminaciones se verifican directamente. La cuenta de parejas mixtas es $\min(d,m-2)+\min(z,2)=\min(d,m)$.

## 2. Tablero reducido

La cuenta de filas da $h+1=m-2$ filas y área $\binom m2-m$. La demanda descontada es $\binom m2-(B+1)-2P_0$. Así el margen es el de §3. La primera oferta en los dos primeros índices vale $h$ y para $i\ge2$ vale $m-2-i$. Si alguna ronda regular tiene $u_0-u_1=1$, antes se pagó $h$ al nivel uno. Las rondas contadas pagan además por lo menos la suma de los primeros $c_0$ impares. Esto justifica el segundo tope de $C$. En el [Lema 2 de D′](../../continuacion-2026-11-27/informe.md) la contribución restante al fallar no supera $\binom J2+p\le\binom{J+1}2$. La igualdad en (2) basta porque la demanda aún sería positiva.

Cada ronda que disminuyó el salto entre niveles uno y dos mientras dos sigue activo consumió al menos tres filas. De ahí el uso de (1). Para $i\ge3$ la primera oferta es una unidad menor que en [TABLERO_DOS](TABLERO_DOS.md). Si $b_0=1$ ya cubre $K-1-i$. Para $b_0\ge2$ la diferencia con la cota de incidencias es $(i+1)(b_0-1)+i\binom{b_0-1}2-1>0$. En consecuencia las condiciones de descenso estricto requeridas por D′ se conservan.

Las partes de tamaño dos del primer piso reponen exactamente $P_0$ pagos de nivel uno. La ventana sin intercalar usa los dos enteros consecutivos posibles porque los cortes del primer piso distan a lo sumo dos. Desde el segundo piso los cambios de D′ mantienen las letras intercaladas entre bloques. El paso de masa dos a uno solo borra una letra de $V$. El balance de serie y el agregado de la tercera clase son los de TABLERO_DOS y [PILA_ARCOIRIS](PILA_ARCOIRIS.md).

## 3. Comprobación finita

La criba recorre $3\le s\le23$ y comienza en $m=4s+2$ como mínimo, por $m\ge2K$. Recalcula las relajaciones $d_*,r_*$ del antecedente. La condición de capacidad descarta exactamente las filas en las que esa cota previa basta. El bucle de $B$ incluye ambos extremos indicados.

Verifiqué los dos límites inferiores de $\beta_1^0$. En los pares entre la máxima y sus exteriores, una secundaria larga agrega hasta $J$ pares sobre el límite de una corta. En los pares ordenados agrega hasta $K(K-1)-2=J(J+3)$. Se cuenta la máxima aparte. Los cuadrados de $|F|-1$ suman a lo sumo $m(m-1)$, por lo que Cauchy da el techo usado para $R_1^0$. Todos los redondeos en el programa son enteros y en la dirección necesaria.

Ejecuté de nuevo por la cola el programa con su límite de tiempo. Pasaron **1 041 051** filas y el margen mínimo fue cero. Esta comprobación incluye relajaciones numéricas. No enumera los matroides ni extiende el argumento a rectas mixtas de otros tipos.
