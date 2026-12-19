# Revisión independiente del arranque con parejas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [ARRANQUE_HUECOS](ARRANQUE_HUECOS.md) y su uso de [BANDAS_SALTOS](BANDAS_SALTOS.md), [PARED_LATERAL](PARED_LATERAL.md) y [CRUCE_HUECOS](CRUCE_HUECOS.md). La prueba es matemática. El resultado requiere la concentración indicada en centros de igual coste y el presupuesto libre $F\ge100n$.

## 1. Los intervalos de partida

Los perfiles retirados son $(0,0),(0,1),(1,1)$ y forman una cadena. El grupo elegido deja al menos $C$ centros en el núcleo. Si hace falta la primera columna de entradas dos y uno, una terna de los retirados la paga. Si solo se pide un uno, basta el presupuesto de unos. Se obtienen exactamente las posiciones iniciales prescritas y la altura necesaria en la pared de reinserción.

La condición $2t+s=C$ da una variación de $s$ a lo sumo $B/50$. En el prefijo de longitud $q$ elegido se cumple $q\ge\lfloor0.98B-4\rfloor$ y $q\le B-4$. Hay un centro más porque $C\ge2.5B$. El cambio absoluto de la media al agregarlo es a lo sumo $(B/50)/(q+1)<1$. Como falla la condición del prefijo siguiente, se obtiene $4\le\bar s-q<6$ sin necesitar monotonía de las medias.

Con $\varepsilon=\bar t-(q+1)/2-p$ se tiene $0\le\varepsilon<1$, $\delta=q\varepsilon$ entero y $C-2a=\bar s-q-1+2\varepsilon$. Por tanto hay de dos a cinco posiciones entre los intervalos. La cota sobre $p$ se obtiene usando $3B/4\le\bar t\le B$ y los extremos de $q$. Eliminar $a-\delta$ deja suma $q\bar t$. La reflexión da la suma $q(C-\bar t)$ en el otro intervalo.

Los saltos $t$ están en el primer intervalo porque su distancia a $\bar t$ es a lo sumo $B/100\le q/4$ y $\bar t=p+(q+1)/2+\varepsilon$. Los saltos $C-t$ están en el reflejado. Para $j$ términos mayores el exceso sobre $j$ veces la media es a lo sumo $\min(j,q-j)q/4$, mientras que para $q$ enteros distintos es al menos $j(q-j)/2$. Esto da la mayoración en ambos lados. Como cada tabla tiene exactamente $q$ posiciones finales, los prefijos no producen diferencias fuera de su intervalo. La tabla alta cubre todo el soporte de la baja en cada columna. Al sumarlas se conservan los perfiles y la primera columna no interfiere.

## 2. Las parejas

El entero par $c$ satisface $4\le p-c\le5$ y $c\ge B/4-5$. Quedan suficientes centros porque $q+c\le B-4+0.51B-2<C$. En cada pareja ambas sumas de columna de cada tabla auxiliar suman $c+1$. Su distancia a $(c+1)/2$ es a lo sumo $1/2+B/100\le c/4$. Las listas quedan mayorizadas por $1,\ldots,c$. El lema binario se aplica con filas nulas adicionales y con inversión de filas para $\rho$. En cada prefijo la suma de $\lambda$ aumenta en cero o uno por fila, por lo que la suma de $2-\lambda$ disminuye en cero o uno. Para $\rho$ el signo es el mismo después de invertir. Las únicas diferencias previas en el lado bajo están en las posiciones uno y a lo sumo dos. Allí $\lambda$ es nula en las primeras tres filas.

En el tramo central, el número de ceros de la columna $j$ es $t_j-p+r_j$, que por definición de $r_j$ vale $t_k-p+l_k=\alpha_k$. Vale también la igualdad intercambiada. El número común de unos es al menos $0.98B-c-1>0$. Esto evita un salto de cero a dos. En las posiciones internas la primera columna disminuye la diferencia previa uno en cero o uno y la segunda la repone. Las filas exteriores de contacto tienen entrada uno en ambas columnas. En cada borde la diferencia previa cero pasa a uno y luego a cero.

Al terminar, las diferencias nuevas valen uno exactamente en los dos intervalos de (1). En el lado bajo, $\lambda$ alcanza $c$ en la fila $p$. En el alto, $\rho$ empieza en $c$ en $m+2$. El medio suma $c$ por fila. El coste agregado es $c(p+m+1)=cC$. Esto verifica el estado completo de la expansión, incluidos los huecos $p$ y $m+1$.

## 3. Costes y familia

El primer relleno añade dos posiciones internas omitidas y a lo sumo cinco entre intervalos. El segundo relleno usa abajo suma a lo sumo diez, dos posiciones centrales y a lo sumo cinco altas. Con la primera columna el coste libre es a lo sumo $14n+13\le15n$. Por paridad y $n\ge C+4$ quedan al menos dos posiciones altas. En los cruces se tiene $K\ge C-1$ y $x\le C-10$. Así las nuevas posiciones superan $x$ con margen suficiente incluso para la separación requerida en el primer caso de CRUCE_HUECOS. La corrección terminal usa $s\le n/2$, pues $2s+t\le n$.

Las correcciones gastan a lo sumo $17n$ unos. Como $U\ge F/3$, la provisión cubre también el arranque. Si se agotaran las nuevas posiciones quedarían como máximo dos huecos, de coste a lo sumo $2n$, frente a por lo menos $68n$ de coste libre pendiente. En el relleno final la suma de distancias es a lo sumo $n$. Por tanto $2\sum a\ge F-33n\ge 2F/3$. No hay reserva final y cada par admite todo entero entre cero y $a$ para los doses. Así se respeta también el multiconjunto global.

En la familia de §5 cada dirección divide el espacio afín en $C$ ternas y los pares se reparten entre direcciones sin repetición. Las cien direcciones reservadas cuestan $100n$. Dividir una terna en tres pares usa una vez cada par y como máximo uno para cada centro. Las ternas de cada dirección son disjuntas entre sí. El rango es tres porque una recta de centros y un exterior lo generan. Las diferencias máximas de $t$ son a lo sumo $C/6000$ y $B\ge C/3$. El valor mínimo de $t$ excede $3B/4$, y $x=C-t\le C-10$ para $C$ suficientemente grande. Los perfiles distintos son incomparables. La asignación equilibrada de direcciones acota la multiplicidad por perfil. El ejemplo exhibe el régimen de coste libre lineal. No demuestra que sea necesaria la igualdad de costes para cualquier otro método.
